<!-- question-metadata
---
id: TRN-003
volume: 转型卷
chapter: 转型卷
tracks: [agent, 平台]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
---
-->

# Q3. 后端如何转向 Agent / 平台工程？

`转型卷` · `难度` ⭐⭐⭐ · `轨道` Agent/平台 · `证据` 作者推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/18-transition/03-backend-to-agent.md)

## 30 秒速答

> 后端的事务、队列、幂等和监控直接有用；新增的难点是模型决策非确定、资料不可靠以及效果要按数据测。把 Agent 放在可控的执行层上，不把模型输出当作可信业务命令。

## 原理图解

用订单查询与模拟售后工单做作品。先用固定工作流处理明确路由，再加模型判断模糊请求；所有查询以当前用户身份过滤，工单写入绑定授权与幂等键。将模型、检索与工具分别计时，记录预算与重试。

比较两个版本：同一测试集，固定题目与权限，报告成功数、拒绝数、成本与失败归因。Java、Go、Python 都可实现，框架并非能力证明；只在复杂分支和恢复需求出现后增加框架。

## 追问链

**L1（概念）**：原有微服务经验哪块最有效？
→ 可恢复写入和权限隔离。

**L2（工程）**：模型不稳定如何上线？
→ 用分组评测、回退和限额，先小范围验证。

**L3（验真）**：怎么证明重试安全？
→ 模拟提交后断线，重放只产生一个回执。

## 常见踩坑

- 把模型推理当确定性业务规则
- 只测 HTTP 200
- 用框架封装掩盖副作用。

## 证据与来源

- [Anthropic Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- [Spring AI reference](https://docs.spring.io/spring-ai/reference/)

上面的练习方法与案例为编辑建议，不代表招聘统计或个人真实生产经历。

## 过关标准（掌握门禁）

先运行 [持久任务 Lab](../../labs/bke-012/lab.py)，再以自己的语言实现一项等价恢复测试；比较固定路由与模型路由的效果。
