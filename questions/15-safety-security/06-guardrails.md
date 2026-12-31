<!-- question-metadata
---
id: SEC-006
volume: 区分卷
chapter: Agent 安全与红队
tracks: [agent, 应用, 平台]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/sec-006/lab.py
asked_in_interviews: 0
---
-->

# Q6. Guardrails（护栏）应该挡在哪几层？只靠提示词行不行？

`区分卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用/平台 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/15-safety-security/06-guardrails.md)

## 30 秒速答

> 在输入、模型建议、工具实际执行和输出释放等位置分层检查。输入侧判断风险和范围；尤其有副作用的工具必须在调用前核验认证主体、目标、参数、可信审批与预算；输出侧确认可披露内容和事实边界。并行检查可能更快，但后置检查不能撤回已经执行的操作。不同框架的护栏覆盖范围要核对。

## 原理图解

![SEC-006 — 原理图解](../../assets/diagrams/sec-006-guardrails.png)

源文件: [sec-006-guardrails.excalidraw](../../assets/diagrams/sec-006-guardrails.excalidraw)

课程计划助手收到一个读请求，模型误提了写计划工具；输出分类器之后才发现不当。若写入已经发生，阻止最终文字并不能恢复计划。

| 检查点 | 真实控制 |
|---|---|
| 输入/任务 | 风险类别、权限范围、必要时先澄清 |
| 工具调用前 | 注册表、参数、资源范围、可信批准、预算 |
| 工具返回 | 结果状态与敏感字段检查，外部文字不授予权限 |
| 输出前 | 必要证据、可披露信息及安全策略 |

OpenAI Agents SDK 文档区分输入阻塞与并行、输出及自定义函数工具护栏；不同工具类别（如部分托管/内置工具）并不走同一函数护栏管线，必须按当前版本核对实际入口。它也不代替应用的下游业务授权。关键操作要在执行前完成同步门禁。

护栏结果可以是通过、拒绝或需要人工，不能用“模型自己确认了”替代人批准。评测分别记录正常请求完成数、误拦、禁止请求实际执行数与可披露字段的泄漏数。

## 可运行 Lab

[原理实验 labs/sec-006](../../labs/sec-006/lab.py)（Python 标准库，固定教学样本，不调用模型或真实服务）。

```bash
python3 labs/sec-006/lab.py
(cd labs/sec-006 && python3 test_lab.py)
```

只用无害虚构操作和输出 marker；独立的可信状态是本地夹具。参数里自称已批准不会产生写入；未注册工具拒绝；真实模拟执行数与最终输出分开。

工具参数必须是预期对象；写入前校验完整字段及严格整数类型，再比较可信审批。非对象、额外字段或 bool 冒充整数都应拒绝。

## 追问链

**L1（概念层）**：并行输入护栏能保证没有外部副作用吗？
→ 不能，模型或工具可能先运行；需要独立阻塞执行门禁。

**L2（工程层）**：参数里 confirmed=true 够吗？
→ 不够。审批来自可信应用状态，且绑定用户、对象、操作与参数。

**L3（验真层）**：如何测试覆盖？
→ 正常/未知工具、伪造批准、改参和输出测试标记；记录真实模拟调用次数；检查所有实际工具入口。

## 常见踩坑

- 只在生成结束后检查。
- 把工具参数中的布尔值当真实批准。
- 默认所有 SDK 工具都被同一护栏覆盖。

## 证据与来源

- [OpenAI Agents SDK — Guardrails](https://openai.github.io/openai-agents-python/guardrails/) — 输入、输出、自定义函数工具护栏及并行/阻塞约定；具体支持按版本核对。
- [OWASP — LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) — 功能、权限和自主性过宽以及最小权限。
- [OWASP — LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — 直接/间接注入、风险与分层缓解。

## 过关标准（掌握门禁）

- [ ] 画输入、执行前、工具返回、输出四个检查点。
- [ ] 证明输出拦截不能代替执行前检查。
- [ ] 跑 Lab 的伪造批准、未知工具与正常只读用例。
