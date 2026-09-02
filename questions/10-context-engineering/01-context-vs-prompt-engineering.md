# Q1. Context Engineering 是什么？和 Prompt Engineering 有什么区别？

`难度` ⭐⭐⭐ · `标签` #ContextEngineering #Prompt · `更新` 2026-09-02 · `来源` 国外（Anthropic）

## 30 秒速答

> Prompt Engineering 关注"怎么写好一次性的指令/示例"，优化的是静态的一段文字。Context Engineering 关注的范围更大——**在 Agent 多轮运行的整个生命周期里，怎么管理喂给模型的全部信息**：系统 Prompt、历史对话、工具调用记录、检索结果、记忆片段，这些内容什么时候该放进上下文、什么时候该压缩/移除、以什么格式组织，是一个动态的、随任务推进不断变化的工程问题，不是写一次就完事的静态文本优化。

## 详细解析

**为什么需要一个新概念**：单轮问答场景下，Prompt Engineering（怎么措辞、给不给示例、要不要 CoT 引导）基本能覆盖优化需求。但 Agent 场景下，上下文是**随着执行步数不断累积**的——每一轮工具调用的 Observation 都会加入历史，几十步之后，上下文可能已经膨胀到几万 token，其中大部分是过时或不再相关的中间结果。这时候问题不再是"这句话怎么写得更好"，而是"这么多信息里，哪些该留在上下文里、哪些该压缩掉、哪些该完全丢弃"——这是一个动态的**信息管理**问题，Context Engineering 这个概念就是用来描述这类问题和对应的工程手段。

**Context Engineering 覆盖的具体问题**：

1. **上下文组成**：系统 Prompt、few-shot 示例、对话历史、工具定义、检索到的外部知识、长期记忆片段，这些不同来源的信息怎么组织排布，互相之间的优先级怎么定
2. **上下文压缩**：历史步数多了之后怎么摘要/裁剪，既要控制 token 消耗和延迟，又不能丢掉后续步骤真正需要的关键信息（详见 [02-context-window-management.md](02-context-window-management.md)）
3. **按需检索 vs 提前塞入**：是把可能用到的信息都提前塞进上下文，还是让模型按需通过工具调用去检索需要的信息（这两种范式各有取舍，详见 [03-just-in-time-context.md](03-just-in-time-context.md)）
4. **上下文污染防御**：外部检索结果、工具返回内容里可能混入恶意指令（Prompt Injection），怎么在上下文层面做隔离和防御（详见 [04-context-level-injection-defense.md](04-context-level-injection-defense.md)）

**一句话总结两者关系**：Prompt Engineering 是 Context Engineering 的一个子集/特殊情况——单轮、静态场景下 Context Engineering 退化成 Prompt Engineering；Agent 多轮、上下文动态演进的场景下，需要 Context Engineering 更系统性的动态管理思路。

## 面试官可能追问

- 追问 1：能不能举一个"Prompt 写得很好，但 Context Engineering 没做好导致 Agent 表现差"的例子？（答题方向：比如系统 Prompt 措辞非常精准，但 Agent 跑了 30 步之后，早期的关键约束条件被淹没在大量中间工具调用记录里，模型的"注意力"被稀释，后期步骤开始违反最初设定的约束——这不是 Prompt 写得不好，是上下文没有被合理管理和突出重点）
- 追问 2：Context Engineering 有没有通用的最佳实践，还是完全 case by case？（答题方向：有一些通用原则（关键信息要靠近上下文末尾/开头以获得更高的注意力权重、及时压缩不再需要的历史细节、结构化组织优于把所有信息拍平成一段文字），但具体的压缩策略、检索时机确实需要结合任务特点调整，没有一套放之四海皆准的固定配方）

## 参考资料

- [Anthropic - Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — Context Engineering 概念的系统性阐述
