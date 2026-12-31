<!-- question-metadata
---
id: MEM-003
volume: 地基卷
chapter: Agent 记忆机制
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mem-003/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：记忆设计 48 位作者 / 56 场，常接着问遗忘和过期"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q3. 记忆会一直累积增长，怎么做遗忘/压缩？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/04-agent-memory/03-memory-forgetting-compression.md)

国内高频 高 · 国内常见问法：记忆怎么遗忘、怎么过期？

## 30 秒速答

> 先分清过期、去重、冲突修订、用户删除与上下文压缩。它们解决不同问题。按来源、作用域和有效期决定哪些记录可读；重复内容可合并但保留出处，用户的新明确事实按规则更新旧记录。摘要是有损压缩，不能把不可丢的约束和待操作状态一起删掉。

## 原理图解

![MEM-003 — 原理图解](../../assets/diagrams/mem-003-lifecycle.png)

源文件: [mem-003-lifecycle.excalidraw](../../assets/diagrams/mem-003-lifecycle.excalidraw).

用户上周说「本周每天只学 20 分钟」，周一又说「以后每晚学 40 分钟」。需要分别处理临时安排与长期偏好，不能按最后一句无条件覆盖所有历史。

| 手段 | 应用 |
|---|---|
| TTL（有效期） | 临时约束到期后不再参与未来召回 |
| 去重、摘要 | 减少重复，但保留可回查出处 |
| 覆盖和冲突 | 新确认事实取代同范围的旧值，冲突不明时澄清 |
| 删除或撤销 | 先阻断读取，再按策略清理索引、缓存与存储 |

Generative Agents 的检索设计结合了近期性、重要性和相关性。这些是检索排序信号，不等同于个人信息删除权限。不能只因为某条记忆很少用就自动删掉用户的长期明确约束。

**区分逻辑不可见与物理清理。** 删除后应立即不参与检索，还要处理迟到更新、派生摘要、缓存与副本清理。真实合规保留规则由产品约定；本题不假设所有存储均能即时物理删除。

## 可运行 Lab

[原理实验 labs/mem-003](../../labs/mem-003/lab.py)（Python 标准库，不调用模型或真实服务）。

```bash
python3 labs/mem-003/lab.py
(cd labs/mem-003 && python3 test_lab.py)
```

模拟版本和有效期，固定时间输入。临时安排过期后不再可读；删除后的旧版本更新被拒绝；另一个用户不受影响。并不实现真实分布式清理。

## 追问链

**L1（概念层）**：重要度低就能删吗？
→ 不能一概而论。明确约束、过期临时安排与历史闲聊有不同保留规则。

**L2（工程层）**：如何防删掉的记忆重新出现？
→ 版本化删除标记、拒绝迟到写入，撤销派生索引和缓存，读取前检查状态。

**L3（验真层）**：压缩怎样验收？
→ 用固定保留信息与旧信息反例测试，记录召回覆盖、过期误用率、删除泄漏和 token 成本。

## 常见踩坑

- 把摘要视为无损备份。
- 把最新一句无条件覆盖不同范围的信息。
- 只删向量，不清理缓存与派生摘要。

## 证据与来源

- [Generative Agents (Park et al., 2023)](https://arxiv.org/abs/2304.03442) — 记忆检索、反思与规划的研究设计；非个人数据删除规范。
- [LangGraph — Memory overview](https://docs.langchain.com/oss/python/concepts/memory) — 线程状态、跨线程记忆以及写入/检索的公开工程模式。
- 国内频次与样本口径见 [面经来源](../../interviews/china-hot/SOURCES.md)，常见问法为改写。

## 过关标准（掌握门禁）

- [ ] 区分 TTL、冲突修订、删除和摘要。
- [ ] 跑 Lab 的临时过期、迟到复活和范围隔离。
- [ ] 设计包含重要约束的压缩回归。
