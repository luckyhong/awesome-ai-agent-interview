---
id: AGT-002
volume: 地基卷
chapter: Agent 核心架构
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：43 位作者 / 55 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---

# Q2. Agent 的核心执行循环（Agent Loop）是怎么设计的？

`地基卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

国内高频 高 · 国内常见问法：你怎么理解 Harness？Harness、Agent Loop、Runtime 各管什么？

## 30 秒速答

> 一个 Agent 是一个循环：感知当前状态（用户输入 + 历史上下文 + 工具返回结果）→ 让 LLM 决定下一步动作（调用某个工具，还是直接回答）→ 执行这个动作 → 把结果写回状态 → 判断是否达到终止条件（任务完成 / 达到最大步数 / 需要人工介入）→ 没结束就回到第一步。工程实现上就是一个带终止条件的 while 循环 + 一份不断增长的状态（通常是消息列表）。国内面试里常把外面这层工程叫 Harness：循环负责转，Harness 负责给模型工具、权限、上下文和刹车，Runtime 负责进程活着、状态存盘、挂了能续上。

## 原理图解

先看图，再按五步往下读。不要另记一套「四个组件」。

![Agent Loop 的五步手绘图](../../assets/diagrams/agt-002-agent-loop.png)

源文件：[agt-002-agent-loop.excalidraw](../../assets/diagrams/agt-002-agent-loop.excalidraw)。

按编号走：先看状态，模型决定，代码执行，结果写回。没踩到刹车，就回到第 1 步。

1. **看状态**：通常是一个消息列表（system prompt，也就是放在对话最前面的固定指令，加上历史对话和工具调用记录），也可以是更结构化的对象（LangGraph 里是一个显式定义的 State 对象）。状态是 Agent 记性的唯一来源。模型本身不记得上一轮，全靠每次把状态重新喂进去。
2. **模型决定**：把当前状态喂给模型，让它输出下一步做什么。可能是自然语言回答，也可能是一次或多次工具调用请求。
3. **代码执行**：真正跑工具的是你的代码，不是模型。查数据库、发 HTTP、跑代码，拿到 Observation，也就是这次工具返回的结果。
4. **写回结果**：把 Observation 写回状态，准备下一圈。
5. **刹车**：模型给出最终答案、步数到上限、或者下一步是高风险操作要人确认，就停。没停，回到第 1 步。

一个常见的误区是把 Agent Loop 想象成「更聪明的 if-else」。循环本身不稀奇。稀奇的是「下一步做什么」从写死的分支，改成了模型在运行时决定。这也是 Agent 和 Workflow 的分界，见 [Q4](04-agent-vs-workflow.md)。

国内面经常把三个词放在一起问。可以这样拆：

| 词 | 管什么 | 不管什么 |
|---|---|---|
| Agent Loop | 看状态、让模型决定、执行、写回、判断停不停 | 不负责进程重启后从哪一步接着跑 |
| Harness | 套在模型外面的工程：工具清单、权限、上下文怎么裁、失败怎么回、步数上限 | 不是又一个模型 |
| Runtime | 任务活多久、状态存在哪、人工确认时怎么暂停、服务挂了怎么恢复 | 不替模型做业务判断 |

只画一个 while 循环，面试官下一句通常是：工具谁执行、高风险操作谁拦住、跑到一半进程没了怎么办。这三句分别落在 Harness 和 Runtime 上。代码 Agent 怎么把这层做成沙箱和验证循环，见 [SYS-002](../14-system-design/02-design-coding-agent.md)。

能跑的最小循环在 [手写 ReAct Loop](../16-coding-challenges/01-minimal-react-loop.md)，代码是 [labs/cod-001/lab.py](../../labs/cod-001/lab.py)。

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

**L3（验真层）**：你的 Agent 最大步数设多少？线上平均跑几步？触顶率多少？触顶之后用户看到什么？新版本发布时，正在跑的循环怎么办？
→ 这几个数答不上来，说明循环是抄来的、没调过。触顶后的兜底话术也要能说出来：是返回中间结果，还是转人工。发布时还在跑的任务，要能说出是等它跑完、按旧版本跑完，还是从存盘点用新版本续上。

## 常见踩坑

- 把循环说成模型自己在执行工具。真正执行的是代码。
- 只设步数上限，不处理重复调用。模型会在同一步里打转。
- 触顶之后没有兜底，用户只看到任务无声停掉。
- 把 Harness 说成另一个模型。它是套在模型外面的工程约束。
- 只讲循环五步，讲不出状态存在哪、挂了怎么续。

## 证据与来源

- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) — 官方一手：Agent 是「模型在循环里自主使用工具」的定义出处
- [OpenAI — A Practical Guide to Building Agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) — 官方一手：run loop 与退出条件（最终输出 / 无工具调用 / 出错 / 达到最大轮次）
- 证据等级说明：循环结构有官方定义支撑；状态瘦身的先后顺序是我的经验排序

## 过关标准（掌握门禁）

- [ ] 闭卷口述 30 秒速答，不卡壳
- [ ] 能按图默写五步，并说清每个终止条件触发后系统做什么
- [ ] 能分开讲 Agent Loop、Harness、Runtime 各管什么
- [ ] L3 追问能用自己的项目数字回答
