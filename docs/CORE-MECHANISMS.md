# Agent 核心架构与工具调用

[English](CORE-MECHANISMS.en.md) · [总学习路线](../README.md#学习路线)

先完成[五道入门样板](CORE-PILOT.md)。接下来用这两章的 12 道题回答一个工程问题：用户提交请求之后，一个 Agent 怎样安全地把事情办完？

这不是题目排列顺序，而是学习顺序。先能解释，再能画图，再亲手验证失败路径。

## 第一段：从输入到决策

| 题目 | 自己要留下的结果 |
|---|---|
| [AGT-007 · 什么是 Agent](../questions/03-agent-fundamentals/07-what-is-an-agent.md) | 给模型、Workflow、Agent 各举一个例子 |
| [AGT-004 · Workflow 与 Agent](../questions/03-agent-fundamentals/04-agent-vs-workflow.md) | 说明课程查询、故障诊断、发送通知的架构选择 |
| [AGT-008 · 意图路由](../questions/03-agent-fundamentals/08-intent-recognition-and-routing.md) | 标出多意图、未知意图和关键词误判 |
| [AGT-001 · ReAct 与规划](../questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md) | 画出计划依赖、并行边界、重规划条件 |
| [AGT-002 · 执行循环](../questions/03-agent-fundamentals/02-agent-loop-state-machine.md) | 写出读取、请求、检查、执行、回写以及退出状态 |

## 第二段：从工具请求到可靠结果

| 题目 | 自己要留下的结果 |
|---|---|
| [TOL-001 · Function Calling](../questions/05-tool-use-function-calling/01-function-calling-mechanism.md) | 关联调用 ID、参数、真实结果 |
| [TOL-002 · 工具 Schema](../questions/05-tool-use-function-calling/02-tool-schema-design.md) | 设计只读和写入工具，区分格式、业务、权限校验 |
| [TOL-003 · 候选工具筛选](../questions/05-tool-use-function-calling/03-too-many-tools.md) | 复现错误分域漏掉正确工具，设计拒答出口 |
| [TOL-004 · 重试、降级](../questions/05-tool-use-function-calling/04-error-retry-fallback.md) | 算出等待均值和尾部，说明幂等与对账 |
| [TOL-005 · 长任务与恢复](../questions/05-tool-use-function-calling/05-async-long-running-tools.md) | 复现提交结果丢失、重开连接、恢复 |

## 第三段：退出、纠错与评测

| 题目 | 自己要留下的结果 |
|---|---|
| [AGT-006 · 防死循环](../questions/03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md) | 区分合法重复查询、无进展、未知工具和预算耗尽 |
| [AGT-003 · Reflexion](../questions/03-agent-fundamentals/03-reflexion-self-critique.md) | 解释有反馈的修复、普通重试和误反馈的区别 |

8 个离线 Lab，与本章题目相连，Python 3.11+ 标准库即可运行：

```bash
for d in agt-002 agt-003 agt-006 agt-008 tol-001 tol-003 tol-004 tol-005; do
  python3 "labs/$d/lab.py"
  (cd "labs/$d" && python3 test_lab.py)
done
```

按题目里的提示先预测，再跑实验。日志和数据都是教学样本，不是生产 Agent 的性能结果。接着可以学习 [RAG-001](../questions/07-rag/01-rag-pipeline-overview.md) 和 [EVL-001](../questions/11-evaluation-observability/01-how-to-evaluate-agents.md)。

## 综合面试题：课程学习报告

一家在线教育平台要提供「解释我为什么拿不到证书，并生成学习报告」。可查询当前学员进度、考试成绩与证书规则；报告生成可能耗时两分钟；写入需用户确认。不要假设考试一定存在。准备 20 分钟闭卷设计，然后用以下故障条件验证设计。

| 条件 | 你的设计必须能观察到什么 |
|---|---|
| 课程没有考试 | 不再查询考试成绩，解释条件依据 |
| 意图不明确或存在两件事 | 澄清或明确拆分，不能悄悄忽略其中一个 |
| 模型要求查其他学员 | 执行前拒绝，实际调用次数为零 |
| 查任务状态连续不变 | 限制查询频率和等待预算，明确未完成 |
| 模型请求一个不存在的工具 | 返回结构化错误并有限纠错，不执行 |
| 报告已保存、回执丢失 | 核对同一操作 ID，效果不得重复 |
| 用户拒绝写入 | 仍可返回已核实的只读信息，写次数为零 |

提交自己的白板图、状态定义、工具契约和至少五条测试（包含一条正常路径、两条失败和一条恢复）。再写一段不超过两分钟的面试说明：选择架构的理由、如何知道真实成功、失败时如何停止。把实际跑出来的日志与未实现的设计假设分开。

这是一道独立工程练习，未参与真实面试回流；不能从通过本练习推断录用概率。

下一阶段：[知识获取与记忆](KNOWLEDGE-MEMORY.md)。
