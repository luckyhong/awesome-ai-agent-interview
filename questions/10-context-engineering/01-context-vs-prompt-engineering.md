<!-- question-metadata
---
id: CTX-001
volume: 区分卷
chapter: 上下文工程 Context Engineering
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
---
-->

# Q1. Context Engineering 是什么？和 Prompt Engineering 有什么区别？

`区分卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/10-context-engineering/01-context-vs-prompt-engineering.md)

## 30 秒速答

> Prompt Engineering 主要改指令、示例与输出约定；Context Engineering 关注每次模型调用实际获得的全部信息，包括指令、历史、证据、工具与状态，以及它们在任务生命周期中的选择和更新。两者重叠，不是替代关系。关键不是拼更长的 Prompt，而是让下一步所需信息完整、可信、在预算内。

## 原理图解

一位学员让助手解释证书未发放的原因。此前的提示词写得再好，如果当前上下文只有旧政策，没有当前考试记录，模型仍不能可靠回答。

| 信息 | 应用怎么管理 |
|---|---|
| 稳定指令、权限边界 | 版本化、从可信配置装载 |
| 当前请求与计划 | 保存目标、剩余预算、待确认操作 |
| 外部证据 | 按需检索，按来源/版本/权限筛选 |
| 工具返回 | 保留调用 ID、关键字段及原始结果引用 |
| 历史与偏好 | 按任务范围读取，必要时压缩 |

上下文是每次请求的信息集合，不等于长期记忆或业务数据库。较长窗口不保证每条内容都被同样利用。任务状态与工具权限应由应用代码维护，不能靠模型从对话自行推断。

设计一条可观测的构建路径：确定任务和可信约束 → 选相关证据 → 估算 token → 构造角色与结构 → 调用模型 → 记录实际输入的版本及证据 ID。这样答错时可以找出是指令、证据、状态还是生成出了问题。

## 追问链

**L1（概念层）**：改 Prompt 和改上下文谁更有效？
→ 先定位失败：指令含糊改 Prompt；缺证据、历史冲突或预算溢出改装载策略。

**L2（工程层）**：如何保持每一步的状态可恢复？
→ 把待处理请求与真实回执单独保存，模型只读必要字段。

**L3（验真层）**：如何验收上下文改动？
→ 固定任务集与模型，对比成功率、证据覆盖、约束保持和实际 token。

## 常见踩坑

- 把 Context Engineering 当提示词改名。
- 只看窗口容量，不查证据。
- 让模型从文本推断权限。

## 证据与来源

- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — 上下文组织、按需获取和压缩的工程建议。

## 过关标准（掌握门禁）

- [ ] 画出一次模型调用的输入来源。
- [ ] 说明旧政策如何影响证书回答。
- [ ] 设计指令与证据的单变量对照。
