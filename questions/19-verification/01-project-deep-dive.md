<!-- question-metadata
---
id: VER-001
volume: 验真卷
chapter: 验真
tracks: [agent, 应用, fde, 平台, 端侧]
difficulty: 4
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：54 位作者记下了项目深挖。这是面试结构，不是 29 道题排名里的一题"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q1. 如何应对项目深挖追问？

`验真卷` · `难度` ⭐⭐⭐⭐ · `轨道` 全轨 · `证据` 作者推断 · `保质期` 2026-12-31 核验

国内高频 高 · 国内常见问法：把项目从输入到结果走一遍。上线了吗？现场能跑吗？

[English](../../questions-en/19-verification/01-project-deep-dive.md)

## 30 秒速答

> 从一次真实请求走完整条链路：输入、身份、路由、检索、工具、状态、输出与评测。每到一个边界说明谁负责、失败如何处理、为何做该取舍。项目没上线就说没上线，演示不冒充生产数据。

## 原理图解

准备一张架构图和两条 trace：正常路径与失败路径。例如内部制度助手，先鉴权，再检索带版本和 ACL 的资料，模型按证据回答；资料缺失时弃答；提交工单需审批并记录回执。指出哪一步是真服务、哪一步是模拟。

面试官可以从任何边界换条件：请求量翻倍、文档撤回、模型不可用、工具执行后断线。回答时先重新确定约束，再改一个局部并给出验证办法，而不是一口气重画所有组件。

## 追问链

**L1（概念）**：为什么用 Agent？
→ 说明不确定步骤的必要性；明确路径用 workflow。

**L2（工程）**：怎样测效果？
→ 给出数据集、基线、分母和关键失败。

**L3（验真）**：现在禁用模型会怎样？
→ 走已定义回退或明确失败，演示而不是描述。

## 常见踩坑

- 先报技术栈后解释用户问题
- 把截图当流程证据
- 硬说已上线。

## 证据与来源

- [OPM structured interviews](https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/)
- [Anthropic Building effective agents](https://www.anthropic.com/research/building-effective-agents)

上面的练习方法与案例为编辑建议，不代表招聘统计或个人真实生产经历。

## 过关标准（掌握门禁）

用五分钟画图，五分钟跑正常和失败请求，再让同伴换一个约束。能够指出代码与 trace 对应点才过关。
