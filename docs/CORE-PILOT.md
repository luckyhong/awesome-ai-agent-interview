# 五道核心样板：从理解到验证

适合会基本编程、刚开始接触 Agent 的读者。先不要急着全量刷题；用五道题建立一条可以完整解释的主线。完整岗位路径仍见 [学习路线](../README.md#学习路线) 和 [转型分流](LEARNING-PATHS.md)。

> 这是学习和教学样板，不是完整职业训练，不承诺通过面试。所有实验使用固定模型桩或人工构造样本；无需账户、API Key 或付费模型。

## 学习顺序

| 顺序 | 学习任务 | 自己需要留下的结果 |
|---|---|---|
| 1 | [AGT-007：什么是 Agent](../questions/03-agent-fundamentals/07-what-is-an-agent.md) | 区分模型、Workflow 与 Agent；解释一个只读 Agent |
| 2 | [AGT-002：Agent Loop](../questions/03-agent-fundamentals/02-agent-loop-state-machine.md) | 画出执行前检查、暂停确认、拒绝和结束的分支 |
| 3 | [TOL-001：Function Calling](../questions/05-tool-use-function-calling/01-function-calling-mechanism.md) | 理解调用 ID、数据结构、权限与写入去重 |
| 4 | [RAG-001：RAG 完整链路](../questions/07-rag/01-rag-pipeline-overview.md) | 区分检索命中和证据充分；跑出无关问题误召回的反例 |
| 5 | [EVL-001：Agent 评估](../questions/11-evaluation-observability/01-how-to-evaluate-agents.md) | 设计结果、过程与效率指标；解释空样本和关键失败门禁 |

## 练习方式

先闭卷给出初步答案，画出流程，记录不懂的术语；再阅读解析、运行实验、修改一条输入或失败条件，最后在不看原答案的情况下复述。不要把运行参考代码等同于独立实现。

最短的实验路径（Python 3.11+，标准库即可）：

```bash
python3 labs/agt-002/lab.py
python3 labs/tol-001/lab.py
python3 labs/rag-001/lab.py
python3 labs/evl-001/lab.py
```

## 综合小测：课程答疑助手

纸面设计即可，无需另外建仓库。输入：「我上次学到哪？能帮我补记一下学习进度吗？」系统可查课程资料、查当前用户进度，并有一个需要授权的模拟写工具。资料没有考试资格的解释。

闭卷画出用户、模型、工具、状态和评测之间的关系；然后对照下表给出测试。不要伪造实际用户、线上数据或真实调用。

| 测试 | 可观察的通过条件 |
|---|---|
| 只咨询已知资料 | 回答带来源，不执行写操作 |
| 用户资格信息缺失 | 明确证据不足，不猜 |
| 查到别人的进度 | 执行层拒绝访问 |
| 需要写进度但用户未确认 | 暂停，实际写次数为 0 |
| 人拒绝或确认后参数改变 | 原请求不能获得新的写入权限 |
| 工具成功但回传超时 | 状态可核对，不能直接重复写 |
| 达到步数或时间预算 | 明确返回未完成/部分结果，不报虚假成功 |

对照 [质量门禁](QUALITY-GATE.md)。这份纸面小测不是 CI 测试或真实面试记录。需要实际实战时，再独立实现、运行并记录可复现结果。

下一步：[Agent 核心架构与工具调用](CORE-MECHANISMS.md)。

[English](CORE-PILOT.en.md)
