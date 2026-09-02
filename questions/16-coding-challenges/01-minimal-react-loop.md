# Q1. 手写一个最简版的 ReAct Agent Loop

`难度` ⭐⭐⭐ · `标签` #代码题 #ReAct #手写实现 · `更新` 2026-09-02 · `来源` 综合

## 30 秒速答

> 核心结构是一个带终止条件的循环：把当前消息历史喂给模型 → 检查返回是工具调用还是最终答案 → 是工具调用就执行并把结果追加进历史，继续循环；是最终答案就返回结果并结束。必须有最大步数保护防止死循环（参考 [03-agent-fundamentals/06](../03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md)）。下面是一个可读性优先、突出核心结构的 Python 实现（省略了真实的模型 API 调用细节，用注释标注关键位置）。

## 详细解析

```python
def run_agent_loop(user_input: str, tools: dict, max_steps: int = 10) -> str:
    """
    tools: {tool_name: callable}，每个 callable 接收 dict 参数、返回字符串结果
    """
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input},
    ]

    for step in range(max_steps):
        # 1. 把当前完整历史喂给模型，模型决定下一步：
        #    直接回答，还是请求调用某个工具
        response = call_llm(messages, tool_schemas=list(tools.keys()))

        if response.type == "final_answer":
            return response.content

        if response.type == "tool_call":
            tool_name = response.tool_name
            tool_args = response.tool_args

            # 2. 调用前做 Schema/合法性校验，而不是无脑执行
            #    （对应 03-agent-fundamentals/06 里的调用前校验）
            if tool_name not in tools:
                observation = f"错误：工具 '{tool_name}' 不存在"
            else:
                try:
                    observation = tools[tool_name](tool_args)
                except Exception as e:
                    observation = f"错误：工具执行失败 - {e}"

            # 3. 把本轮的工具调用请求和结果都写回历史，
            #    模型下一轮能看到完整的上下文
            messages.append({"role": "assistant", "tool_call": response.raw})
            messages.append({"role": "tool", "content": observation})

    # 4. 达到最大步数仍未结束：明确返回失败信息，不要静默截断
    return "任务未能在最大步数内完成，请检查任务复杂度或调整步数上限。"
```

**这段实现体现的几个关键设计点**：

1. **终止条件明确**：要么模型主动给出 final_answer 结束，要么达到 `max_steps` 强制终止——两条路径都有，不会无限循环下去（对应 [03-agent-fundamentals/02](../03-agent-fundamentals/02-agent-loop-state-machine.md)）
2. **调用前校验，不信任模型的输出天然合法**：`tool_name not in tools` 的检查发生在真正执行之前，即使模型"幻觉"出了一个不存在的工具名，也不会导致程序崩溃，而是把错误信息作为正常的 Observation 反馈给模型（对应 [03-agent-fundamentals/06](../03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md)）
3. **异常兜底**：工具执行本身可能抛异常（网络错误等），要捕获并转换成 Observation 而不是让整个 Agent Loop 崩溃
4. **状态即消息历史**：`messages` 列表就是这个 Agent 的完整状态，每一步都在累积——真实系统里这里需要引入压缩/裁剪逻辑防止无限增长（参考 [10-context-engineering/02](../10-context-engineering/02-context-window-management.md)），这个最简版本为了突出核心结构省略了

## 面试官可能追问

- 追问 1：这个实现怎么扩展支持"一次返回多个并行工具调用"？（答题方向：需要把 `response.tool_call`（单个）改造成 `response.tool_calls`（列表），对列表里每个调用分别做校验和执行（互相独立的可以用线程池/异步并发执行），执行完把所有结果依次追加进 messages 再进入下一轮，核心循环结构不变，只是把"处理一次工具调用"的逻辑改成"处理一批工具调用"）
- 追问 2：怎么加入重复调用检测防止局部死循环（不依赖步数上限这一道防线）？（答题方向：可以维护一个最近 N 次 `(tool_name, tool_args)` 的记录列表，每次新的工具调用请求先和这个列表比对，如果发现完全重复（或者用规范化后的参数比较排除掉无意义的细微差异），提前中断并给模型一个"你在重复同样的操作，请换一种思路"的强制提示，而不是等到耗尽 `max_steps` 才发现问题）

## 参考资料

- [ReAct 论文](https://arxiv.org/abs/2210.03629) — ReAct 循环的原始设计思路
