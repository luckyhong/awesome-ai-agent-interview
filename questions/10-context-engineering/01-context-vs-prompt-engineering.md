<!-- question-metadata
---
id: CTX-001
volume: 区分卷
chapter: 上下文工程 Context Engineering
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
asked_in_interviews: 0
---
-->

# Q1. Context Engineering 是什么？和 Prompt Engineering 有什么区别？

`区分卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-18 核验

## 30 秒速答

> Prompt Engineering 关注"怎么写好一次性的指令/示例"，优化的是静态的一段文字。Context Engineering 关注的范围更大——**在 Agent 多轮运行的整个生命周期里，怎么管理喂给模型的全部信息**：系统 Prompt、历史对话、工具调用记录、检索结果、记忆片段，这些内容什么时候该放进上下文、什么时候该压缩/移除、以什么格式组织，是一个动态的、随任务推进不断变化的工程问题，不是写一次就完事的静态文本优化。

## 原理图解

**为什么需要一个新概念**：单轮问答场景下，Prompt Engineering（怎么措辞、给不给示例、要不要 CoT 引导）基本能覆盖优化需求。但 Agent 场景下，上下文是**随着执行步数不断累积**的——每一轮工具调用的 Observation 都会加入历史，几十步之后，上下文可能已经膨胀到几万 token，其中大部分是过时或不再相关的中间结果。这时候问题不再是"这句话怎么写得更好"，而是"这么多信息里，哪些该留在上下文里、哪些该压缩掉、哪些该完全丢弃"——这是一个动态的**信息管理**问题，Context Engineering 这个概念就是用来描述这类问题和对应的工程手段。

**Context Engineering 覆盖的具体问题**：

1. **上下文组成**：系统 Prompt、few-shot 示例、对话历史、工具定义、检索到的外部知识、长期记忆片段，这些不同来源的信息怎么组织排布，互相之间的优先级怎么定
2. **上下文压缩**：历史步数多了之后怎么摘要/裁剪，既要控制 token 消耗和延迟，又不能丢掉后续步骤真正需要的关键信息（详见 [02-context-window-management.md](02-context-window-management.md)）
3. **按需检索 vs 提前塞入**：是把可能用到的信息都提前塞进上下文，还是让模型按需通过工具调用去检索需要的信息（这两种范式各有取舍，详见 [03-just-in-time-context.md](03-just-in-time-context.md)）
4. **上下文污染防御**：外部检索结果、工具返回内容里可能混入恶意指令（Prompt Injection），怎么在上下文层面做隔离和防御（详见 [04-context-level-injection-defense.md](04-context-level-injection-defense.md)）

**一句话总结两者关系**：Prompt Engineering 是 Context Engineering 的一个子集/特殊情况——单轮、静态场景下 Context Engineering 退化成 Prompt Engineering；Agent 多轮、上下文动态演进的场景下，需要 Context Engineering 更系统性的动态管理思路。

**2026 年的现状**：这个概念已经从新词变成共识，Anthropic 给的定义我直接用：上下文工程是在推理时策展和维护最优的 token 集合。背后的硬约束叫 context rot——上下文越长，模型准确召回信息的能力越差，不是窗口不够大，是注意力被摊薄了。所以目标不是塞满窗口，是「最小的高信号 token 集合」。面试里能把这句说清，比背十个技巧管用。

## 追问链

**L1（概念层）**：举个 prompt 写得好、上下文工程没做好，Agent 照样翻车的例子。
→ 系统 prompt 措辞没问题，但 Agent 跑了 30 步，早期约束被中间工具结果淹没，后期开始违反最初的规则。不是话没写好，是上下文没人管。

**L2（工程层）**：上下文工程有没有通用打法？
→ 有四类动作：写（状态外化到文件/记忆）、选（按需检索）、压（压缩历史）、隔（子 Agent 隔离上下文）。具体阈值和时机按任务测，没有一招鲜的配方——谁跟你说有，先问他的评测集。

**L3（验真层）**：你的 Agent 平均跑多少步？上下文涨到多少 token 时开始出问题？你怎么测出来的？
→ 备好：平均步数、上下文 token 分布、质量开始下滑的拐点和测量方法。只会讲概念、报不出自己系统的 token 账，这一题就停在及格线。

## 常见踩坑

- 系统提示写得很好，就认为长任务不会翻车。跑了几十步之后，早期约束会被中间结果淹没。
- 把上下文工程收成一句「把 prompt 写清楚」。
- 讲得出四类动作，报不出自己系统的步数和 token 拐点。

## 证据与来源

- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — 官方一手：概念定义、context rot、注意力预算都出自这篇
- 证据等级说明：定义与机制为官方一手；四类动作的归纳是我对官方实践的整理，标推断

## 过关标准（掌握门禁）

- [ ] 闭卷讲清提示词工程和上下文工程各管哪一段
- [ ] 能举一个 prompt 没问题、上下文没人管而翻车的例子
- [ ] L3 追问能报出平均步数和质量开始下滑的 token 位置
