<!-- question-metadata
---
id: VDB-005
volume: 地基卷
chapter: 向量数据库与 Embedding
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/vdb-005/lab.py
asked_in_interviews: 0
---
-->

# Q5. 知识库文档更新了，向量索引怎么做增量更新？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/12-vector-db-embedding/05-index-incremental-update.md)

国内常见问法：知识库更新时怎么不停服？（有面经提到，没有单独的作者数，所以不标档）

## 30 秒速答

> 给每个块保留文档 ID、版本、位置、编码器配置及权限。更新时先准备完整新版本，验证后再让查询原子地切换到新活跃版本，最后清理旧块；删除要立即阻断读取，并清理索引与相关缓存。禁止新旧版本混用；不同编码空间应分别迁移。

## 原理图解

![VDB-005 — 原理图解](../../assets/diagrams/vdb-005-version-switch.png)

源文件: [vdb-005-version-switch.excalidraw](../../assets/diagrams/vdb-005-version-switch.excalidraw).

原文政策 v1 允许 30 天退款，v2 改成 7 天。先删 v1 再准备 v2 会出现空窗；先写 v2 但不限定活跃版本会同时召回两条冲突政策。

推荐一个版本化发布流程：

1. 收到带单调版本号的变更；去重，拒绝乱序旧事件。
2. 以文档 ID 和版本生成稳定 chunk ID，在暂存区准备完整块、向量及 ACL。
3. 检查块数、来源完整性及检索样本，通过后切换读此文档的版本指针。
4. 新的查询只读取活跃版本；在途请求有明确快照范围。清理旧块与相关缓存。
5. 删除先屏蔽读取（tombstone/删除标记），迟到事件不得复活；按保留策略真正删除物理副本。

文档增量与 chunk 级复用可以组合，但复用向量的键除了文本哈希，还要包括编码器、前缀及上下文构造配置；同样文本的权限和版本仍需独立更新。跨库原子切换要靠应用发布事务、读过滤或服务端支持的机制，不能简单把“两次 API 都成功”称作原子更新。

## 可运行 Lab

[原理实验 labs/vdb-005](../../labs/vdb-005/lab.py)（Python 标准库，不调用模型或真实服务）。

```bash
python3 labs/vdb-005/lab.py
(cd labs/vdb-005 && python3 test_lab.py)
```

内存版本表模拟发布指针，不是真实数据库并发或向量检索。v2 未完整时读 v1；完整后切到 v2；旧发布被拒绝，删除后迟到的旧版本不会复活。

## 追问链

**L1（概念层）**：只新增向量为什么危险？
→ 旧政策仍会进候选；同一查询的活跃版本必须明确。

**L2（工程层）**：任务 v3 比 v2 先完成，怎么避免回退？
→ 发布时比较单调版本和预期指针；旧事件不能覆盖新指针，删除标记也不能被重放复活。

**L3（验真层）**：怎么测不停服？
→ 注入暂存失败、切换前后查询、重复/乱序事件和删除后的缓存读取。记录旧版本泄漏、空窗与生效延迟。

## 常见踩坑

- 先删旧索引再漫长回填。
- 切换后仍查全部版本。
- 删除后由延迟事件复活数据。

## 证据与来源

- [Qdrant — points](https://qdrant.tech/documentation/manage-data/points/) — 点写入、版本条件、按 ID 或过滤删除。
- [Qdrant — collections](https://qdrant.tech/documentation/manage-data/collections/) — 集合和别名机制；文中版本指针是应用侧教学设计。
- [pgvector — documentation](https://github.com/pgvector/pgvector) — 精确检索、HNSW/IVFFlat、过滤与索引设置。

## 过关标准（掌握门禁）

- [ ] 给 v1/v2 画出暂存、切换和回收时间线。
- [ ] 跑出失败暂存、乱序和删除反例。
- [ ] 说清真实跨库迁移还需要验证什么。
