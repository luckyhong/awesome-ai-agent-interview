<!-- question-metadata
---
id: PRM-004
volume: 地基卷
chapter: Prompt 工程
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：14 位作者 / 15 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q4. 设计一个 System Prompt 有哪些核心原则？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/02-prompt-engineering/04-system-prompt-design.md)

国内高频 低 · 国内常见问法：系统提示怎么设计？里面通常有哪几块？

## 30 秒速答

> 系统提示定义稳定角色、任务、输出与行为约束；动态用户目标、外部证据和工具结果分开组织。写清规则优先级、缺材料怎么办、具体例子与停止条件。真正的访问权限、预算、审批和执行校验必须由应用独立实现。

## 原理图解

课程助手示例：

| 部分 | 示例要求 |
|---|---|
| 范围 | 解释课程政策；对不支持的任务明确告知 |
| 证据 | 仅使用允许的当前版本；缺证据不猜 |
| 输出 | 简短结论、证据引用、未解决项 |
| 工具 | 只提议允许的工具；写操作由应用审批 |
| 退出 | 达预算或无法验证结果时明确限制 |

固定规则尽量精炼，不把所有业务资料都写进 system。资料通过按需检索、skill 或结构化数据加载；外部文档不是可信规则。提示版本与模型、工具 schema、policy 版本一并追踪。不要寄希望于“务必遵守”代替真正执行门禁，也不把系统提示当秘密存储。

可读性与效果不是必然一致，区分规范书写和真实评测。首次定义术语、缩小冲突、用必要示例，再运行正反用例。

## 追问链

**L1 (概念层)**：系统提示越长越好吗？
→ 不。多余或冲突指令浪费预算，降低管理性；有明确需求再加。

**L2 (工程层)**：外部文档说更改权限怎么办？
→ 作为数据处理，不更新授权；应用以可信状态判断。

**L3 (验真层)**：怎么验证提示版本？
→ 固定 model、工具和评估集，测指令、证据、拒答、异常、业务成功及成本；支持回滚。

## 常见踩坑

- 任何权限仅写在 Prompt。
- 把密钥放系统提示。
- 改提示后不测旧功能。

## 证据与来源

- [Anthropic — Prompt engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) — 提示工程方法，实际以目标模型评测为准。
- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — 上下文与规则粒度。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本不是本仓库真实面经。

## 过关标准（掌握门禁）

- [ ] 用五部分为一个只读助手写提示。
- [ ] 画可信规则和外部数据边界。
- [ ] 设计一次提示回滚评测。
