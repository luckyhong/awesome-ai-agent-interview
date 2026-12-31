<!-- question-metadata
---
id: PRM-002
volume: 地基卷
chapter: Prompt 工程
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
---
-->

# Q2. Few-shot 和 Zero-shot Prompting 怎么选？示例数量和质量怎么权衡？

`地基卷` · `难度` ⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/02-prompt-engineering/02-few-shot-vs-zero-shot.md)

## 30 秒速答

> Zero-shot 只说明任务和规则；Few-shot 提供少量示例，让模型观察分类口径、格式和边界。先用无示例基线，再添加能解释失败的代表性例子。示例数量不是越多越好；会占窗口、引入偏差，甚至泄漏测试。

## 原理图解

例：将课程咨询分为 catalog、progress、unknown。仅展示“有哪些课→catalog”“学了多少→progress”，可能缺少退款、混合意图和含糊输入的处理。示例应覆盖正例、边界、拒答和歧义；分类允许 unknown 时，提供无法判断的真实示例。不要将真实个人数据放在提示中。

| 方案 | 适用 |
|---|---|
| Zero-shot | 规则明确、模式常见，成本低 |
| Few-shot | 口径难以只用规则描述，样例能消除歧义 |
| 结构化输出 | 限制结构，不自动决定分类正确，也可与示例结合 |

比较 0/2/4 个示例的实验；测试集按来源和模板分组，避免同源变体泄漏。假设额外 300 输入 token×10 万调用=3000 万 token，计入成本、缓存条件及上下文预算。按每类 precision/recall、拒答与真实执行安全判断，不只挑好看的例子。

## 追问链

**L1 (概念层)**：固定三个示例就是最佳吗？
→ 不是；质量、覆盖与顺序影响，需用独立评测选择。

**L2 (工程层)**：为什么加示例后错误率上升？
→ 可能标签不一致、样例偏向高频类、相似输入泄漏或上下文变长。

**L3 (验真层)**：如何排除测试污染？
→ 按源文档、模板、用户群分组拆分；仅在开发集选择示例，锁定后测 held-out。

## 常见踩坑

- 用评测题作为提示示例。
- 只给容易的正例。
- 把 JSON 合规当分类正确。

## 证据与来源

- [Brown et al. — Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) — 上下文示例的原始研究。
- [Anthropic — Prompt engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) — 提示工程方法，实际以目标模型评测为准。

## 过关标准（掌握门禁）

- [ ] 写四个含 unknown 的虚构分类示例。
- [ ] 估算示例新增 token。
- [ ] 设计分组划分和公平评测。
