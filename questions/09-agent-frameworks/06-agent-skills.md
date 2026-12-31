<!-- question-metadata
---
id: FRM-006
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：边界 47 位作者 / 59 场；Skill 怎么设计 45 位作者 / 52 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q6. Agent Skills 是什么？和 MCP、一段很长的系统提示有什么区别？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/09-agent-frameworks/06-agent-skills.md)

国内高频 高 · 国内常见问法：有了 MCP 为什么还要 Skill？Skill 怎么按需加载？

## 30 秒速答

> Skill 是按需加载的可复用工作方法，通常由 SKILL.md 与可选脚本、资料组成。MCP 是访问外部能力的接口，Function Calling 是模型提出调用的机制，Workflow 是控制流程的代码。Skill 能组合这些能力，但不能授予权限。

## 原理图解

课程报告 Skill 只需告诉 Agent 怎样收集证据、写报告、跑检查。依据 Agent Skills 开放格式，发现阶段读取名称和描述，命中后读取完整说明，需要时再读取附带资料。这样避免每个任务把所有规则塞进上下文。

| 对比 | 负责人 |
|---|---|
| Skill | 任务方法、模板和检查清单 |
| MCP | 外部工具、资源和模板接口 |
| Function Calling | 模型表达调用意图 |
| Workflow | 应用状态、分支和退出 |
| Subagent | 独立推理和上下文 |

描述决定可发现性，不等于可靠触发；要测试相邻任务、歧义与无匹配时处理。附带脚本是代码，必须审查来源、权限和副作用；Skill 内的文字不是信任升级渠道。不同产品对格式、工具支持和加载时机可能不同。

![Q6. Agent Skills 是什么？和 MCP、一段很长的系统提示有什么区别？](../../assets/diagrams/frm-006-skills.png)

[可编辑源文件](../../assets/diagrams/frm-006-skills.excalidraw)

## 追问链

**L1 (概念层)**：长系统提示和 Skill 有什么不同？
→ 前者常驻核心规则，后者按需提供某类方法；敏感授权规则不能只藏在可能不加载的 Skill 里。

**L2 (工程层)**：两个 Skill 都匹配怎么办？
→ 按任务目标和优先级选择，必要时澄清；记录激活理由，避免隐式执行脚本。

**L3 (验真层)**：如何评估 Skill？
→ 同一任务集比较未使用/使用的完成质量、触发精确性、token 成本、越权拒绝和脚本失败。

## 常见踩坑

- 认为 Skill 比系统规则具有更高权限。
- 只看描述命中，不测试不该触发时。
- 来源不明的脚本自动执行。

## 证据与来源

- [Agent Skills — Specification](https://agentskills.io/specification) — 开放目录格式与字段。
- [Agent Skills — Overview](https://agentskills.io/home) — 渐进式披露机制。
- [MCP Architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) — Host、Client、Server 分工。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本与本仓库真实面经回流分开。

## 过关标准（掌握门禁）

- [ ] 为课程报告设计一个无需秘密和写权限的 Skill。
- [ ] 画出发现、激活、按需引用三个阶段。
- [ ] 测试相近描述、零匹配、权限不足三种情况。
