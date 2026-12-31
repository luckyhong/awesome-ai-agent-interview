<!-- question-metadata
---
id: MAS-004
volume: 分轨卷
chapter: 多智能体协作系统
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mas-004/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：多 Agent 50 位作者 / 63 场，常接着问怎么通信"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q4. 多智能体之间怎么通信？消息传递和共享状态有什么区别？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/06-multi-agent-systems/04-agent-communication.md)

国内高频 高 · 国内常见问法：多个 Agent 之间怎么分配任务、怎么共享信息？

## 30 秒速答

> 消息传递显式交接，便于隔离和跨服务扩展；共享状态适合在同一工作流协调步骤，但需要清晰的字段所有者和冲突规则。常用组合是消息传任务、持久状态记进度、产物按 ID 引用。

## 原理图解

假设两个专员都读到版本 3 的报告，并各自修改。直接写回最后一个结果会丢另一个更新。用不同字段的补丁或带版本的比较更新（CAS）；冲突返回给主管重新合并，而不是静默覆盖。

| 方式 | 最小契约 |
|---|---|
| 消息 | task_id、目标、输入引用、结果 Schema、截止时间 |
| 状态 | 版本、字段所有者、合并规则、检查点 |
| 产物 | ID、版本、来源、完整性校验、访问范围 |

消息可能重复、延迟或乱序；共享状态也可能发生竞态。明确消息持久化与确认、任务完成条件、冲突处理，不能只传当前聊天历史。跨服务任务使用受权引用而非把整个客户档案塞给对方。LangGraph 的状态检查点与跨线程 Store 是不同抽象。

## 可运行 Lab

[本地原理实验](../../labs/mas-004/lab.py)

```bash
python3 labs/mas-004/lab.py
(cd labs/mas-004 && python3 test_lab.py)
```

标准库模拟带版本的状态更新与任务结果去重，无真实消息队列或数据库。

## 追问链

**L1 (概念层)**：共享状态是不是自动一致？
→ 不是。并发写入需要版本控制或确定性 reducer；存储持久化不保证业务合并正确。

**L2 (工程层)**：收到重复完成事件怎么办？
→ 按任务和产物版本去重；同 ID 内容不同则冲突，不能默认为同一结果。

**L3 (验真层)**：跨服务如何定位乱序？
→ 记录父任务、消息 ID、产物版本、时间与状态转换；重放重复及迟到事件确认最终状态不回退。

## 常见踩坑

- 把全部对话复制给每个专员。
- 假设消息只会到一次。
- 允许过期版本覆盖新状态。

## 证据与来源

- [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) — 检查点、线程与跨线程存储的区分。
- [A2A v1.0.1 — Core concepts](https://a2a-protocol.org/v1.0.1/topics/key-concepts/) — 固定版本的 Agent Card、消息、任务和产物。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本与本仓库真实面经回流分开。

## 过关标准（掌握门禁）

- [ ] 设计任务信封与产物引用。
- [ ] 解释 CAS 与消息去重各解决什么。
- [ ] 运行版本冲突、重复消息和隔离反例。
