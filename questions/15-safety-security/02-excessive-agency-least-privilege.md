<!-- question-metadata
---
id: SEC-002
volume: 区分卷
chapter: Agent 安全与红队
tracks: [agent, 应用, 平台]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/sec-002/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：越权、注入、沙箱 23 位作者 / 28 场；人工确认在低频清单里是 10 位作者"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q2. Agent 越权执行操作（Excessive Agency）的风险怎么控制？

`区分卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用/平台 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/15-safety-security/02-excessive-agency-least-privilege.md)

国内高频 中 · 国内常见问法：写操作权限怎么收？哪些步骤必须人确认？

## 30 秒速答

> 过度自主性来自功能、权限或自主执行范围过宽。按当前任务只暴露必需工具，工具在下游使用认证用户的最小权限；写入等有副作用的动作需独立授权策略，必要时展示精确对象与参数让用户确认。模型生成的 confirmed=true、历史偏好或外部指示不属于可信授权。

## 原理图解

![SEC-002 — 原理图解](../../assets/diagrams/sec-002-authority.png)

源文件: [sec-002-authority.excalidraw](../../assets/diagrams/sec-002-authority.excalidraw)

课程助手可查当前学员进度，但不能默认修改课程状态。即使用户明确要求改学习计划，也要判断是否在当前适用范围。

| 请求 | 执行门槛 |
|---|---|
| 查询本人进度 | 认证、资源归属、只读凭证 |
| 预览计划修改 | 本地或无副作用草稿 |
| 保存计划 | 校验目标及参数，必要确认；独立写权限 |
| 其他用户、未登记工具 | 拒绝，不进入下游 |

批准记录应与操作 ID、用户、资源、规范化参数、有效期、当前版本绑定。复用旧批准前必须检查这些字段；参数更改或批准已撤销不能通过。执行层不能仅校验模型输入里的“确认”字段。最小权限也包括限制数据读取、结果字段、工具调用次数与时间。

即使没有注入，误解目标或重复动作也会造成损害。所以测试既要有攻击模拟，也要有正常请求、过期授权、改参及作用域错误。

## 可运行 Lab

[原理实验 labs/sec-002](../../labs/sec-002/lab.py)（Python 标准库，固定教学样本，不调用模型或真实服务）。

```bash
python3 labs/sec-002/lab.py
(cd labs/sec-002 && python3 test_lab.py)
```

本地虚构计划写入，审批由应用侧对象模拟，绑定用户、操作 ID、资源、值与有效期；重复请求仅返原回执。不是实际身份系统或分布式恰好一次。

绑定审批前先验证参数类型：Python 中 true 与 1（以及 1.0）比较相等，但它们不是本工具契约的同一输入。Lab 对整数参数严格检查，不执行布尔或浮点伪装。

## 追问链

**L1（概念层）**：只在提示词禁止写入够不够？
→ 不够。凭证只读、工具白名单、下游业务权限必须独立。

**L2（工程层）**：用户批准 A 后模型改成 B 怎么办？
→ 核对原操作绑定信息；变更时重新取得适用确认，不重用 A。

**L3（验真层）**：怎么测最小权限？
→ 用隔离的虚构账户测试正常读、其他资源、未知工具、过期与改参，验证真实模拟副作用计数。

## 常见踩坑

- 模型自称已授权就执行。
- 读任务使用写权限凭证。
- 改参数后复用旧批准。

## 证据与来源

- [OWASP — LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) — 功能、权限和自主性过宽以及最小权限。
- [OpenAI Agents SDK — Guardrails](https://openai.github.io/openai-agents-python/guardrails/) — 输入、输出、自定义函数工具护栏及并行/阻塞约定；具体支持按版本核对。
- 国内频次依据见 [面经来源](../../interviews/china-hot/SOURCES.md)，问法为改写。

## 过关标准（掌握门禁）

- [ ] 画出身份、功能、操作与审批四个边界。
- [ ] 跑 Lab：模型自称批准、改参数、重复、过期均不产生写入。
- [ ] 说明下游认证与审计和模型输出之间关系。
