<!-- question-metadata
---
id: RAG-006
volume: 地基卷
chapter: 检索增强生成 RAG
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/rag-006/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：29 位作者 / 30 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q6. RAG 系统效果不好，你会怎么排查定位问题？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/07-rag/06-rag-troubleshooting.md)

国内高频 中 · 国内常见问法：检索出来的内容相关性很差，你怎么排查？

## 30 秒速答

> 先固定失败问题和实际运行记录，判断资料是否存在、已解析、权限允许、进入候选、排序靠前、真正送入上下文、最后是否被忠实使用。手工把经过确认的完整证据放入相同生成设置是有用的对照，但一次答对不能证明生成阶段永远正常；缺证据与生成错误可能同时存在。

## 原理图解

![RAG-006 — 原理图解](../../assets/diagrams/rag-006-bisect.png)

源文件: [rag-006-bisect.excalidraw](../../assets/diagrams/rag-006-bisect.excalidraw).

先留一条真实失败轨迹，包含问题、当前有效文档与权限、所有候选 ID、重排顺序、最终上下文和回答。脱敏以后，把可复现问题放进回归集。

| 对照 | 可能暴露的问题 |
|---|---|
| 正确源文档本来不存在 | 数据覆盖或用户问题不可回答 |
| 有文档但解析后缺一列/一句 | 文档解析、表格或切块 |
| 证据不在候选 | 过滤、索引、Embedding、查询表达 |
| 证据进入候选却未进上下文 | 重排、K、去重、预算 |
| 正确证据完整但回答错 | 生成或提示、引用、评估器 |
| 用正确证据能答对，但真实上下文答错 | 检索或上下文拼装影响；还需验证生成在噪声下是否稳健 |

不要把 oracle（人工确认的理想证据）当作线上检索。对同一问题多次运行，区分拒答正确、证据缺失、不忠实回答。若使用 HyDE 生成假想文本来改写检索，假想文本不是答案证据。

修复顺序由失败数据决定：先修复明显缺失，再做局部单变量对照，最后端到端回归。

## 可运行 Lab

[原理实验 labs/rag-006](../../labs/rag-006/lab.py)（Python 标准库，不调用模型或真实服务）。

```bash
python3 labs/rag-006/lab.py
(cd labs/rag-006 && python3 test_lab.py)
```

固定检索和规则生成器。分别模拟实际材料缺失、正确材料生成失败、两者同时发生以及正常路径；oracle 只用于诊断。不是 LLM 准确率测量。

## 追问链

**L1（概念层）**：塞正确文档答对就能判定检索错误？
→ 只能缩小范围，还要检查实际上下文和生成鲁棒性。

**L2（工程层）**：两份文档冲突怎么定位？
→ 用版本与生效规则确定有效证据；检查实际送入内容，避免换模型掩盖数据治理问题。

**L3（验真层）**：怎样证明修复？
→ 同一保留测试集做检索指标、证据覆盖与回答忠实度；列出剩余无法回答的条件和弃答。

## 常见踩坑

- 只能二选一归因检索或生成。
- 用过期资料当 oracle。
- 将假想检索文档当来源。

## 证据与来源

- [Anthropic — Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) — 为块补文档上下文、结合 BM25 与重排的公开实验；数字只适用于该实验。
- [OpenAI — Retrieval guide](https://developers.openai.com/api/docs/guides/retrieval) — 检索、索引和属性过滤的接口参考。
- [HyDE (Gao et al., 2022)](https://arxiv.org/abs/2212.10496) — 假想文档帮助检索的原始方法，不是证据。
- 国内频次与样本口径见 [面经来源](../../interviews/china-hot/SOURCES.md)，常见问法为改写。

## 过关标准（掌握门禁）

- [ ] 画出分层排查流程。
- [ ] 用 Lab 对照缺证据、生成失败和两者同时发生。
- [ ] 设计一次带拒答检查的端到端回归。
