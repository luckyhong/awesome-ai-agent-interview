<!-- question-metadata
---
id: FTN-001
volume: 分轨卷
chapter: 微调与对齐
tracks: [agent, 应用, 平台]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ftn-001/lab.py
asked_in_interviews: 0
---
-->

# Q1. 什么时候该考虑微调，而不是靠 Prompt Engineering 或 RAG？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 / 平台 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/13-fine-tuning-alignment/01-when-to-fine-tune.md)

## 30 秒速答

> 先定位失败。缺当前知识或出处优先检索和数据版本；格式、风格和分类行为先改指令、示例和结构化接口；高频任务持续不达标且有可靠训练数据和评估，才考虑微调。微调不能自动保证事实、权限或引用。

## 原理图解

课程规则经常变化，选择 RAG；分类标签长期稳定但质量不足，先改规则、schema 和 few-shot，再比较适配器。若小模型微调后保持质量，可降低成本；不是所有微调都能替代大模型。

假设比较合格基线与适配后系统：一次训练和验证成本 2000 元，每成功任务节省 0.02 元，要 10 万个成功任务才回本，未含维护、部署和数据治理。若正确率或关键失败变差，即使便宜也不能上线。RAG 与微调可组合：微调行为仍需受权检索事实。

截至 2026-12-31，OpenAI 自助微调 API/控制台已于 12 月 15 日关闭，已有模型可在基座下线前推理；实际训练应查看目标提供商或可授权部署的开源模型，不把旧 API 教程当可用入口。

![Q1. 什么时候该考虑微调，而不是靠 Prompt Engineering 或 RAG？](../../assets/diagrams/ftn-001-when-to-finetune.png)

[可编辑源文件](../../assets/diagrams/ftn-001-when-to-finetune.excalidraw)

## 可运行 Lab

[本地实验](../../labs/ftn-001/lab.py)

```bash
python3 labs/ftn-001/lab.py
(cd labs/ftn-001 && python3 test_lab.py)
```

固定策略选择与成本计算夹具，无模型、无微调，不能证明实际收益。

## 追问链

**L1 (概念层)**：有 RAG 还可以微调？
→ 可以。分别解决动态证据与稳定任务行为，但需联合评测。

**L2 (工程层)**：多少训练样本够？
→ 没有普适数量；看标注质量、多样性、任务难度、学习曲线及保留测试，不靠样本数保证。

**L3 (验真层)**：如何决定投资？
→ 基线、候选同任务比较质量、成本、延迟、数据治理和通用能力；计算实际每成功任务节省。

## 常见踩坑

- 用微调硬记不断更新的政策。
- 训练数据含秘密或没有权利使用。
- 把退役 API 当可运行入口。

## 证据与来源

- [OpenAI — Deprecations](https://developers.openai.com/api/docs/deprecations) — 自助微调已退役的时效信息。
- [OpenAI — SFT](https://developers.openai.com/api/docs/guides/supervised-fine-tuning) — 旧流程说明及现行使用限制。

## 过关标准（掌握门禁）

- [ ] 给缺知识、缺格式、缺行为分别选路径。
- [ ] 手算 10 万任务回本与局限。
- [ ] 列出数据、评估、权限和回滚要求。
