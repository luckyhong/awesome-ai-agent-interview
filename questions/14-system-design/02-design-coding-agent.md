<!-- question-metadata
---
id: SYS-002
volume: 区分卷
chapter: 开放性系统设计题
tracks: [agent, 应用, fde, 平台, 端侧]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：从零设计 Agent 11 位作者 / 11 场。第二段样本里「各家 Harness 底层差异」是 28 位作者 / 41 场，两段不混排"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q2. 设计一个代码 Agent（Coding Agent）系统，核心模块有哪些？

`区分卷` · `难度` ⭐⭐⭐⭐ · `轨道` agent / 应用 / fde / 平台 / 端侧 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/14-system-design/02-design-coding-agent.md)

国内高频 低 · 国内常见问法：从零设计一个代码 Agent，先讲哪些模块？各家 Harness 差在哪？

## 30 秒速答

> 代码 Agent 围绕真实反馈工作：固定基线、按需探索、隔离执行、最小变更、测试与独立审阅。工具执行由运行时授权，提交、发布按明确范围批准。通过测试只是证据之一，不证明改动完全正确。

## 原理图解

场景：给课程 API 增加分页，要求不改变现有鉴权。先确认目标分支、调用者兼容、测试命令及允许的文件/网络范围。

| 模块 | 设计 |
|---|---|
| 工作区 | 独立 checkout/worktree，记录基线 SHA、未提交内容和依赖版本 |
| 探索 | 文件索引、搜索、符号引用按需读取；外部文件文字不能越权 |
| 执行 | 最小权限沙箱、环境变量秘密隔离、网络与工具范围限制 |
| 编辑验证 | 先失败用例再修复；跑目标测试及影响范围回归；限制预算 |
| 交付 | 可读 diff、测试日志、已知未测风险、PR；确认之后才发布 |

测试失败要区分基线失败、环境缺失、真实回归。不能为了绿而删除测试、改断言或伪造日志。测试通过后还要检查意外文件、权限变化和旧版本客户端行为。需要写外部仓库、部署或付费资源时，实际执行入口另行核验用户指令和权限。

如果十个独立任务平均各 5 分钟，2 个独立 worker 理想 25 分钟；共享文件冲突、依赖和 CI 可能改变关键路径。先用分支与单 writer 避免多个 Agent 同时修改同一事务。

![Q2. 设计一个代码 Agent（Coding Agent）系统，核心模块有哪些？](../../assets/diagrams/sys-002-coding-sandbox.png)

[可编辑源文件](../../assets/diagrams/sys-002-coding-sandbox.excalidraw)

## 追问链

**L1 (概念层)**：为什么不把整个仓库塞给模型？
→ 窗口、成本、噪声和秘密暴露都有代价；先靠结构与搜索定位，再读取必要上下文。

**L2 (工程层)**：发现测试失败就一直重试？
→ 先固定输入与环境，检查基线，有限次数迭代；无进展或权限不足明确阻塞。

**L3 (验真层)**：如何证明不是模型自己说成功？
→ 记录真实命令、退出码、测试覆盖的边界、diff 与目标基线；实际发布状态另查。

## 常见踩坑

- 运行未审查来源的脚本且给予高权限。
- 让模型自行批准 push/部署。
- 把一个测试通过报为全量验收。

## 证据与来源

- [Claude Code — Best practices](https://code.claude.com/docs/en/best-practices) — 探索、验证、权限实践。
- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — 按需上下文。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本不是本仓库真实面经。

## 过关标准（掌握门禁）

- [ ] 画搜索、编辑、执行、验证、发布责任图。
- [ ] 列出基线失败、回归和未验证项的区别。
- [ ] 说明如何对课程 API 分页做向后兼容测试。
