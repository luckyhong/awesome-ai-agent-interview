<!-- question-metadata
---
id: TRN-006
volume: 转型卷
chapter: 转型路径
tracks: [agent, 应用]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
---
-->

# Q6. 数据 / 算法应用如何转向 Agent 工程？

`转型卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 作者推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/18-transition/06-data-to-agent.md)

## 30 秒速答

> 数据、标注、检索和模型实验经验很有价值，但一个离线指标优秀的模型不等于一个可靠 Agent。补齐 API、状态、权限、部署和回退，把评测结论接入可运行的任务链路。

## 原理图解

选一个自己理解的知识库，拆成训练/调参、验证与保留集，按文档或来源分组防止近重复泄漏。记录索引版本、检索召回与端到端回答质量，用错误切片决定是否改切块或模型。

服务实现保留文档出处与租户 ACL，允许资料不存在时弃答。对索引更新、撤回文档、模型超时分别测一次，从离线 notebook 走到用户可调用的接口。合成数据的指标不声称代表真实用户。

## 追问链

**L1（概念）**：数据经验如何迁移？
→ 版本、标签、数据质量和错误分析。

**L2（工程）**：为什么分组切分？
→ 近重复会泄漏测试答案。

**L3（验真）**：如何证明部署有效？
→ 现场测试索引撤回，旧版本资料不再被返回。

## 常见踩坑

- 把离线排名当用户成功
- 在测试集挑参数
- 只写 notebook 不管接口和权限。

## 证据与来源

- [Anthropic agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

上面的练习方法与案例为编辑建议，不代表招聘统计或个人真实生产经历。

## 过关标准（掌握门禁）

完成 [知识与记忆](../../docs/KNOWLEDGE-MEMORY.md) 与 [索引更新](../12-vector-db-embedding/05-index-incremental-update.md)；交付一个带保留集、删除测试和复现命令的服务。
