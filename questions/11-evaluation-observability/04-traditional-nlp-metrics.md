<!-- question-metadata
---
id: EVL-004
volume: 区分卷
chapter: 评估与可观测性
tracks: [agent, 应用, fde, 平台]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
---
-->

# Q4. BLEU、ROUGE、Perplexity 这些传统 NLP 评测指标是什么？现在还有用吗？

`区分卷` · `难度` ⭐⭐ · `轨道` Agent/应用/FDE/平台 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/11-evaluation-observability/04-traditional-nlp-metrics.md)

## 30 秒速答

> BLEU 用修正 n-gram 精确率和短句惩罚比较译文与参考；ROUGE 是摘要领域的一族重合指标，常见 ROUGE-N 可测参考 n-gram 覆盖，也可报精确率与 F1。Perplexity 衡量模型给实际 token 序列分配的概率。三者适合限定口径的回归信号，不能代替开放问答的事实、证据和真实任务结果。

## 原理图解

参考答案「证书需考试」，候选「证书不需考试」共享不少表面词，但含义相反。字面指标不是语义真值。

设分词后参考为 [完成, 课程, 考试]，候选 [完成, 课程]。一元词重合 2，修正精确率 2/2=1，ROUGE-1 recall 2/3。BLEU-1 还需短句惩罚 BP=exp(1−3/2)≈0.607；真实 BLEU 通常组合多个 n-gram，语料级统计，短句需注明平滑与实现口径。

困惑度 PPL = exp(−平均 log p(token))，假设是自回归模型、相同分词与上下文计分设置。例如两个条件概率均 0.5，PPL=2；这不代表内容真实。不同 tokenizer、文本切分和上下文策略下不能直接横比。

优先按任务类型选指标：翻译/摘要可保留重合信号；结构化任务用字段或规则；需要引用的问答评证据忠实度；Agent 还要查实际结果和关键禁止行为。

## 追问链

**L1（概念层）**：BLEU 和 ROUGE 分母差在哪？
→ 修正精确率按候选 n-gram，ROUGE-N recall 按参考；ROUGE 也可报 P/F1。

**L2（工程层）**：为什么 BLEU=0 未必答错？
→ 高阶 n-gram 不重合可能是表达不同或短句，需注明平滑和任务。

**L3（验真层）**：怎么报告 PPL？
→ 固定 tokenizer、语料、计分窗口和 mask；不能拿低 PPL 冒充任务正确。

## 常见踩坑

- 用 ROUGE 高分证明事实正确。
- 跨 tokenizer 直接比 PPL。
- 不注明 BLEU 分词与平滑。

## 证据与来源

- [BLEU (Papineni et al., 2002)](https://aclanthology.org/P02-1040/) — 修正 n-gram 精确率、短句惩罚与语料级度量。
- [ROUGE (Lin, 2004)](https://aclanthology.org/W04-1013/) — 摘要重合度量的原始论文。
- [Transformers — Perplexity](https://huggingface.co/docs/transformers/perplexity) — 自回归困惑度与有限窗口计算。

## 过关标准（掌握门禁）

- [ ] 手算精确率、召回率、BLEU-1 与 PPL。
- [ ] 给出字面高分但含义相反的例子。
- [ ] 给三种任务选择指标并解释理由。
