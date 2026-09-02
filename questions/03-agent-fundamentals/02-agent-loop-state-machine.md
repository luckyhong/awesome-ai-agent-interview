# Q2. Agent 的核心执行循环（Agent Loop）是怎么设计的？

`难度` ⭐⭐ · `标签` #Agent架构 #状态机 · `更新` 2026-09-02 · `来源` 综合

## 30 秒速答

> 一个 Agent 本质上是一个循环：感知当前状态（用户输入 + 历史上下文 + 工具返回结果）→ 让 LLM 决定下一步动作（调用某个工具，还是直接回答）→ 执行这个动作 → 把结果写回状态 → 判断是否达到终止条件（任务完成 / 达到最大步数 / 需要人工介入）→ 没结束就回到第一步。工程实现上就是一个带终止条件的 while 循环 + 一份不断增长的状态（通常是消息列表）。

## 详细解析

拆开来看，Agent Loop 有四个必需组件：

1. **State（状态）**：通常是一个消息列表（system prompt + 历史对话 + 工具调用记录），也可以是更结构化的对象（LangGraph 里是一个显式定义的 State 对象）。状态是 Agent"记性"的唯一来源——LLM 本身没有记忆，全靠每次把状态重新喂进去
2. **Model call（决策）**：把当前状态喂给 LLM，让它输出"下一步做什么"——可能是自然语言回答（任务结束），也可能是一次或多次工具调用请求
3. **Action executor（执行）**：真正跑工具调用（查数据库、发 HTTP 请求、跑代码等），拿到 Observation
4. **Termination check（终止判断）**：模型自己判断任务完成（输出最终答案，不再请求工具）、达到预设的最大步数保护（防止死循环）、或者触发了需要人工确认的高风险操作

一个常见的误区是把 Agent Loop 想象成"更聪明的 if-else"，但它本质上是**把"决定下一步做什么"这件事从硬编码的分支逻辑，转移给了 LLM 在运行时动态决定**——这也是 Agent 和传统固定流程 Workflow 最核心的区别（详见 [Q4：Agent 和 Workflow 的边界](04-agent-vs-workflow.md)）。

## 图解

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

## 面试官可能追问

- 追问 1：怎么防止 Agent 陷入死循环？（答题方向：硬性最大步数上限、检测重复的工具调用+参数组合、引入"进度评估"让模型自己判断是否在原地打转，详见 [06-avoiding-loops-and-hallucinated-tools.md](06-avoiding-loops-and-hallucinated-tools.md)）
- 追问 2：状态一直增长，上下文会不会超限？怎么处理？（答题方向：这是 Context Engineering 的核心问题之一，见 [10-context-engineering](../10-context-engineering/) 分类，常见手段有摘要压缩、滑动窗口、把历史工具结果换成引用而非全量塞回）

## 参考资料

- [Anthropic - Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) — 对 Agent Loop 和何时该用/不该用 Agent 的经典阐述
