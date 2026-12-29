---
id: AGT-002
volume: 地基卷
chapter: Agent 核心架构
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-18
half_life_days: 365
asked_in_interviews: 0
---

# Q2. Agent 的核心执行循环（Agent Loop）是怎么设计的？

`地基卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-18 核验

## 30 秒速答

> 一个 Agent 是一个循环：感知当前状态（用户输入 + 历史上下文 + 工具返回结果）→ 让 LLM 决定下一步动作（调用某个工具，还是直接回答）→ 执行这个动作 → 把结果写回状态 → 判断是否达到终止条件（任务完成 / 达到最大步数 / 需要人工介入）→ 没结束就回到第一步。工程实现上就是一个带终止条件的 while 循环 + 一份不断增长的状态（通常是消息列表）。

## 原理图解

拆开来看，Agent Loop 有四个必需组件：

1. **State（状态）**：通常是一个消息列表（system prompt + 历史对话 + 工具调用记录），也可以是更结构化的对象（LangGraph 里是一个显式定义的 State 对象）。状态是 Agent"记性"的唯一来源——LLM 本身没有记忆，全靠每次把状态重新喂进去
2. **Model call（决策）**：把当前状态喂给 LLM，让它输出"下一步做什么"——可能是自然语言回答（任务结束），也可能是一次或多次工具调用请求
3. **Action executor（执行）**：真正跑工具调用（查数据库、发 HTTP 请求、跑代码等），拿到 Observation
4. **Termination check（终止判断）**：模型自己判断任务完成（输出最终答案，不再请求工具）、达到预设的最大步数保护（防止死循环）、或者触发了需要人工确认的高风险操作

一个常见的误区是把 Agent Loop 想象成"更聪明的 if-else"，但它是**把"决定下一步做什么"这件事从硬编码的分支逻辑，转移给了 LLM 在运行时动态决定**——这也是 Agent 和传统固定流程 Workflow 最核心的区别（详见 [Q4：Agent 和 Workflow 的边界](04-agent-vs-workflow.md)）。

## 图解

按编号走：先看状态，模型决定，代码执行，结果写回。没踩到刹车，就回到第 1 步。

![Agent Loop 的五步手绘图](../../assets/diagrams/agt-002-agent-loop.png)

源文件：[agt-002-agent-loop.excalidraw](../../assets/diagrams/agt-002-agent-loop.excalidraw)。

```mermaid
stateDiagram-v2
    [*] --> 感知状态
    感知状态 --> 模型决策: 状态 = 历史消息 + 最新Observation
    模型决策 --> 判断类型
    判断类型 --> 执行工具调用: 输出为 tool call
    判断类型 --> 结束: 输出为最终答案
    执行工具调用 --> 写回状态: 得到 Observation
    写回状态 --> 终止检查
    终止检查 --> 感知状态: 未达终止条件
    终止检查 --> 结束: 达到最大步数 / 需人工介入
    结束 --> [*]
```

## 追问链

**L1（概念层）**：Agent Loop 和普通的 while 循环调 API 有什么区别？
→ 区别不在循环本身，在「下一步做什么」由谁决定。普通循环的分支写死在代码里；Agent Loop 把这个决定交给模型，代码只负责执行和兜底。说不清这条线，后面全是糊涂账。

**L2（工程层）**：状态一直涨，上下文迟早超限，怎么处理？
→ 三招按顺序上：工具结果先瘦身（只留决策要用的字段）；老消息做摘要压缩；还不够就把历史卸载到外部存储，上下文里只留引用。别一上来就上摘要——摘要会丢细节，先瘦身通常就够了。

**L3（验真层）**：你的 Agent 最大步数设多少？线上平均跑几步？触顶率多少？触顶之后用户看到什么？
→ 这四个数答不上来，说明循环是抄来的、没调过。触顶后的兜底话术也要能说出来：是返回中间结果，还是转人工。

## 证据与来源

- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) — 官方一手：Agent 是「模型在循环里自主使用工具」的定义出处
- [OpenAI — A Practical Guide to Building Agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) — 官方一手：run loop 与退出条件（最终输出 / 无工具调用 / 出错 / 达到最大轮次）
- 证据等级说明：循环结构有官方定义支撑；状态瘦身的先后顺序是我的经验排序

## 过关标准（掌握门禁）

- [ ] 闭卷口述 30 秒速答，不卡壳
- [ ] 能默写四组件，并说清每个终止条件触发后系统做什么
- [ ] L3 追问能用自己的项目数字回答
