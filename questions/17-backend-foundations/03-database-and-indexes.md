<!-- question-metadata
---
id: BKE-003
volume: 地基卷
chapter: 后端地基
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-003/lab.py
asked_in_interviews: 0
---
-->

# Q3. 数据库与索引：B+ 树、事务、隔离级别，在 Agent 系统里落在哪？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/17-backend-foundations/03-database-and-indexes.md)

## 30 秒速答

> 数据库保存可信业务状态、操作回执与事件。B 树家族索引帮助有序查找与范围查询，成本是写入和空间。事务把相关写入放在原子边界；隔离级别决定并发可见性。索引和事务不能自动保护跨服务操作，必须设计幂等和对账。

## 原理图解

示例 tasks(tenant_id, id, status, updated_at) 与 events(task_id, seq, payload)。常查某租户最近任务，可考虑复合索引 (tenant_id, updated_at)；查具体任务用唯一键。设计前用 EXPLAIN 与真实过滤分布，避免索引越多越好。

| 机制 | 例子 |
|---|---|
| 事务 | 创建 task 与待发布事件，同一提交 |
| 唯一约束 | (tenant, operation, key) 防重复 |
| 条件更新 | WHERE status='queued' AND version=n，检查影响行数 |
| 隔离 | PostgreSQL 默认 Read Committed；InnoDB 默认 Repeatable Read（以配置为准） |

B+ 树叶子顺序利于扫描；MySQL InnoDB 聚簇索引包含行，二级索引可需回表，其他引擎实现不同。Read Committed 下两次语句可能看到不同已提交记录；更高隔离也可能产生冲突/序列化失败，需要有限重试。不能把 SQL 事务包住远端 HTTP 就宣称全局原子。

## 可运行 Lab

[本地实验](../../labs/bke-003/lab.py)

```bash
python3 labs/bke-003/lab.py
(cd labs/bke-003 && python3 test_lab.py)
```

SQLite 本地事务与唯一约束测试；不是 PostgreSQL/MySQL 隔离级别验证。

## 追问链

**L1 (概念层)**：向量数据库能代替关系库吗？
→ 取决于功能与契约，向量相似度不等于事务、ACL 和状态权威。

**L2 (工程层)**：两个 worker 同时抢任务怎么办？
→ 原子条件更新、租约和单调 fencing token；旧 worker 完成需被拒绝。

**L3 (验真层)**：如何验证？
→ 实际数据库创建唯一约束、并发连接竞争、回滚与重启；检查重复记录和执行计划。

## 常见踩坑

- 不带 tenant 条件扫数据。
- 用读后写替代原子更新。
- 把本地事务当远端副作用回滚。

## 证据与来源

- [PostgreSQL — Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) — 隔离行为。
- [MySQL — Clustered and Secondary Indexes](https://dev.mysql.com/doc/refman/8.0/en/innodb-index-types.html) — InnoDB 索引组织。
- [SQLite — Transactions](https://sqlite.org/lang_transaction.html) — 本地实验事务语义。

## 过关标准（掌握门禁）

- [ ] 写复合索引及任务状态条件更新。
- [ ] 运行本地 SQLite 实验，解释隔离不能泛化。
- [ ] 画数据库事务与外部调用边界。
