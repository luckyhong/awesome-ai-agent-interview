<!-- question-metadata
---
id: LLM-004
volume: 地基卷
chapter: LLM 基础必备
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/llm-004/lab.py
asked_in_interviews: 0
---
-->

# Q4. Tokenization（分词）是怎么做的？为什么同样的内容中文消耗的 token 比英文多？

`地基卷` · `难度` ⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/01-llm-fundamentals/04-tokenization-bpe.md)

## 30 秒速答

> 分词器把文字编码为 token ID。BPE 从基础符号出发反复合并高频相邻对，推理按已训练的合并规则切分。中文与英文的 token 效率取决于词表、语料、模型与具体内容，不能说中文一定更贵。用目标模型分词器计量实际输入。

## 原理图解

玩具语料 [abab, abab]，基础符号 a,b。相邻 ab 出现四次，ba 两次；第一次把 ab 合成符号 AB，每词变 [AB,AB]，再把 (AB,AB) 合并后每词是一个 token。规则学习发生在 tokenizer 训练阶段；推理不根据当前句子重新统计频率。

Byte-level BPE 以字节为基础，常见文本能无损编码；某些 tokenizer 有归一化、预分词、特殊 token 等额外规则。相同字符数不等于 token 数，emoji、代码、数字、中英混排差异很大。中文字符的 UTF-8 字节数也不等于 token 数。用完整消息封装与目标 tokenizer 测长度；还要区分 API 使用量（含工具描述、系统提示等）和裸字符串计数。

实际比较选意义相当的多组中英文短文、代码、表格，记录 tokenizer 版本、token/字符、token/样本；不挑单一例子。

## 可运行 Lab

[本地实验](../../labs/llm-004/lab.py)

```bash
python3 labs/llm-004/lab.py
(cd labs/llm-004 && python3 test_lab.py)
```

标准库 byte-level BPE 教学实现，使用确定性合并顺序和 UTF-8 重建；不是任何真实模型词表。

## 追问链

**L1 (概念层)**：BPE 是按空格切词吗？
→ 不是。预分词可能使用空格；BPE 本身学习符号合并。

**L2 (工程层)**：怎么估算上下文预算？
→ 编码真实输入（包括工具 schema 和封装），留输出和误差空间；最终以 API usage 核算。

**L3 (验真层)**：如何验证中文效率？
→ 固定模型 tokenizer，做多组语义可比样本；报告分布与例外，不用玩具规则证明结论。

## 常见踩坑

- UTF-8 字节数等同 token 数。
- 人为英文按词中文按字证明中文必贵。
- 只算用户问题不算其他输入。

## 证据与来源

- [Sennrich et al. — Subword Units](https://arxiv.org/abs/1508.07909) — BPE 子词算法。
- [Hugging Face — Tokenization algorithms](https://huggingface.co/docs/transformers/en/tokenizer_summary) — 不同算法和预分词。

## 过关标准（掌握门禁）

- [ ] 手算两次 BPE 合并。
- [ ] 运行无损 byte-BPE 小实验。
- [ ] 用目标 tokenizer 比较一组中英、代码和 emoji（如可用）。
