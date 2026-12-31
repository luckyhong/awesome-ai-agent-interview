<!-- question-metadata
---
id: COD-001
volume: 地基卷
chapter: 手写代码题
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/cod-001/lab.py
asked_in_interviews: 0
---
-->

# Q1. 手写最简 ReAct Agent Loop

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/16-coding-challenges/01-minimal-react-loop.md)

## 30 秒速答

> 模型提出动作，程序执行动作。用可注入的模型适配器和只读工具表实现循环；每次先保存工具请求，再回填观察。必须限制模型调用次数、明确退出失败，不能把达到上限当完成。生产环境还要处理权限、调用 ID、超时和有副作用的操作。

## 原理图解

先不看参考实现，写出签名 run_agent_loop(user_input, tools, call_llm, max_steps=6)。适配器返回 final_answer 或 tool_call，不与具体厂商消息格式耦合。例：问 2+3，桩模型请求 add(2,3)，工具返回 5，下一次模型读取观察并回答。未知工具、非对象参数都要进入错误分支；执行异常只回传安全错误，不暴露内部信息。

此处的消息是教学协议，不是 OpenAI 或 Anthropic 的线上格式；真实适配器需要将 assistant 请求与每个 tool result 按调用 ID 配对。模型返回最终字符串并不证明任务真实完成，写入任务要核对持久状态。

## 可运行 Lab

先独立实现，再和本地参考代码及测试对照。

[参考实现](../../labs/cod-001/lab.py)

```bash
python3 labs/cod-001/lab.py
(cd labs/cod-001 && python3 test_lab.py)
```

桩模型与只读工具，执行正常、未知工具和有界退出；不连模型。

## 追问链

**L1（概念）**：为何模型不直接执行？
→ 权限和副作用归宿主控制。

**L2（工程）**：工具超时后怎么办？
→ 先分类，只读可有界重试，写入状态不明先查回执。

**L3（验真）**：循环两步后仍请求工具？
→ 返回耗尽状态，验证调用次数不超过两次。

## 常见踩坑

- 把工具名来自模型误当权限
- 缺少调用前的 assistant 记录
- 把异常字符串直接送模型。

## 证据与来源

- [ReAct paper](https://arxiv.org/abs/2210.03629v1)
- [Anthropic tool-use contract](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling)

## 过关标准（掌握门禁）

独立实现正常、未知工具、错误参数和循环耗尽四条路径。加一个会异常的工具，确认观察不泄露异常内容。再解释为何此代码不适合直接执行付款。
