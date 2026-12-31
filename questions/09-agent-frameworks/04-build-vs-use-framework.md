<!-- question-metadata
---
id: FRM-004
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
lab: labs/frm-004/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：LangGraph、LangChain 用不用，40 位作者 / 55 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q4. 什么情况下应该自己写 Agent Loop，而不是直接用现成框架？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/09-agent-frameworks/04-build-vs-use-framework.md)

国内高频 高 · 国内常见问法：为什么不用现成框架，要自己写？

## 30 秒速答

> 如果任务简单、工具少、控制流清楚，自己写 Loop 更容易理解和测试；当遇到复杂状态图、持续恢复、人审、并行和可观测性时，框架可能减少重复工程。最小实现也必须有终止、校验、权限和失败状态。

## 原理图解

最小 Loop 的责任：模型给意图，应用校验 schema 和权限，调用工具，关联结果，更新状态，再判断退出。无论谁提供 Loop，“最多 N 次”都不能保证业务完成；达到预算要明确失败或部分完成。

| 需要 | 手写时必须承担 |
|---|---|
| 重试 | 故障分类、总截止、幂等 |
| 上下文 | 预算、独立权限状态、压缩边界 |
| 恢复 | 检查点、外部状态核对 |
| 观测 | 任务 ID、状态、证据、脱敏 |
| 退出 | 总步数/时间/成本和明确终态 |

使用框架时也要检查这些条件是否实际配置。把业务工具与模型适配分离，先建立回归集，再在必要时替换编排实现。不要自己重新实现成熟认证协议，自己写的是业务控制流。

## 可运行 Lab

[本地原理实验](../../labs/frm-004/lab.py)

```bash
python3 labs/frm-004/lab.py
(cd labs/frm-004 && python3 test_lab.py)
```

标准库脚本模拟不同模型事件与退出，不调用模型；对照步数、错误状态及真实工具调用次数。

## 追问链

**L1 (概念层)**：有 Loop 就是 Agent？
→ 不是。固定代码流程也有循环；区别在于模型是否参与决策与下一步选择。

**L2 (工程层)**：模型反复调用同一工具怎么办？
→ 预算加进度检测，结果缓存只适用于安全重复的查询；不能靠提示无限重试。

**L3 (验真层)**：怎样确认框架替换没退化？
→ 同一固定输入、工具桩、失败注入和真实结果校验；对比成功、成本、拒绝与恢复。

## 常见踩坑

- 手写版本没有权限或超时。
- 把框架安装成功视为工程完成。
- 用自动重试掩盖未知写入结果。

## 证据与来源

- [Anthropic — Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — 编排模式与优先采用简单方案；下文数字为教学假设。
- [LangGraph — Overview](https://docs.langchain.com/oss/python/langgraph/overview) — 图运行时与显式控制流。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本与本仓库真实面经回流分开。

## 过关标准（掌握门禁）

- [ ] 写出最小 Loop 的状态转换。
- [ ] 测试终止、直接完成、未知动作和工具失败。
- [ ] 解释何时迁移到有状态运行时。
