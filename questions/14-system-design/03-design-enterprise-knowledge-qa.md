<!-- question-metadata
---
id: SYS-003
volume: 区分卷
chapter: 开放性系统设计题
tracks: [agent, 应用, fde, 平台, 端侧]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：从零设计 Agent 11 位作者 / 11 场，场景里包括企业知识库"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q3. 设计一个企业内部知识库问答系统，你会怎么做？

`区分卷` · `难度` ⭐⭐⭐⭐ · `轨道` agent / 应用 / fde / 平台 / 端侧 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/14-system-design/03-design-enterprise-knowledge-qa.md)

国内高频 低 · 国内常见问法：企业知识库问答，链路怎么设计？

## 30 秒速答

> 从数据生命周期而不是模型开始：授权接入、解析切块、版本化索引、按用户权限检索、证据充分才回答、收集真实失败评估。企业 RAG 的关键是权限变化、文档更新和可核验证据。

## 原理图解

例：课程证书政策有旧版 v1、新版 v2，某部门资料只允许本部门读。入库建立 document_id、版本、租户、可见范围、chunk_id、原文位置和有效期；索引根据实际可检索版本构建。文件更新先暂存全量或增量索引并验证，再切换活跃版本；删除先阻断读取，后清理各存储，旧事件不能复活。

| 阶段 | 检查 |
|---|---|
| 接入 | 内容质量、所有权、版本和授权 |
| 检索 | 词法+向量候选；检索服务按可信 ACL 限定范围，返回前复核 |
| 排序 | Reranker 只能排序已允许候选 |
| 回答 | 必要证据覆盖、引用定位；冲突或缺失时澄清 |
| 反馈 | 人工标注检索相关性、回答正确性、权限与更新延迟 |

假设 10 万文档、平均 20 chunks、768 维 float32 向量：200 万 × 768 × 4 ≈ 6.144 GB 裸向量，不含 ANN 图、文本、元数据、副本及日志。每天 1% 文档更新，假设每份 20 块，约 2 万块重新嵌入。实测切块分布、维度、存储与更新峰值。

缓存答案必须结合租户、ACL 版本、文档版本、模型与提示配置；被撤销的用户即便缓存命中也不能读取。先保障隔离，再降低延迟。

![Q3. 设计一个企业内部知识库问答系统，你会怎么做？](../../assets/diagrams/sys-003-enterprise-rag.png)

[可编辑源文件](../../assets/diagrams/sys-003-enterprise-rag.excalidraw)

## 追问链

**L1 (概念层)**：为什么不能只在模型输出时检查权限？
→ 未经授权的候选可能已泄漏给模型、日志或第三方；在检索和读路径先限制。

**L2 (工程层)**：索引更新一半怎么办？
→ 继续读已发布版本或明确不可用；完成核验后切换，删除/撤权优先阻断。

**L3 (验真层)**：如何验证有效？
→ 固定查询、相关性标注、必要证据、删除和权限变更反例；分别报检索、回答、延迟和越权失败。

## 常见踩坑

- 两个索引混读新旧政策。
- 语义相近就返回其他租户缓存。
- 有引用就当政策正确。

## 证据与来源

- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — 特定语料的检索方案；不可直接推广收益。
- [Google SRE Workbook — Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) — 容量与约束的工程设计；本文为假设案例。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本不是本仓库真实面经。

## 过关标准（掌握门禁）

- [ ] 画数据写路径、查询路径和授权边界。
- [ ] 手算裸向量容量与增量更新。
- [ ] 设计撤权后缓存命中、旧版本冲突的回归。
