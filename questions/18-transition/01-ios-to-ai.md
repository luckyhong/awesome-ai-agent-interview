<!-- question-metadata
---
id: TRN-001
volume: 转型卷
chapter: 转型卷
tracks: [端侧, 应用]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
---
-->

# Q1. iOS / 客户端如何转向 AI 工程？

`转型卷` · `难度` ⭐⭐⭐ · `轨道` 端侧/应用 · `证据` 作者推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/18-transition/01-ios-to-ai.md)

## 30 秒速答

> 客户端经验可迁移到流式体验、状态管理、性能和交付，但 Agent 岗位还要掌握服务端执行、检索评测和权限边界。与其背术语，不如用一个端云小项目证明从输入到结果再到失败恢复的完整链路。

## 原理图解

做一个课程资料助手，资料自行构造，不用公司数据。第一版 Swift/Android 客户端显示检索引用和取消状态，Python 或熟悉的后端语言提供接口；第二版增加带身份的只读工具、超时重试、离线缓存标识。接口断开时不要把「未完成」显示成「完成」。

Apple Foundation Models 提供端侧及云端能力，但需检测设备、模型与服务可用性。不是所有任务都应转云，也不是所有移动开发者都会端侧推理。分三次验收：基础接口和数据持久化；端云状态机；固定评测和故障复现。完成时间按个人基础调整。

## 追问链

**L1（概念）**：如何讲已有优势？
→ 挑真实的状态或性能故障说明处理。

**L2（工程）**：断网怎么办？
→ 区分已缓存、执行中、无法确认和最终状态。

**L3（验真）**：如何证明转型？
→ 现场用合成资料复现一次失败与恢复，说明自己写的部分。

## 常见踩坑

- 只会调聊天 API
- 用公司资料做公开作品
- 把本地推理可用性当所有设备通用。

## 证据与来源

- [Apple Foundation Models](https://developer.apple.com/foundation-models-framework/)
- [Anthropic agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

上面的练习方法与案例为编辑建议，不代表招聘统计或个人真实生产经历。

## 过关标准（掌握门禁）

用 [后端地基](../../docs/SYSTEM-ENGINEERING.md) 与 [端侧](../20-role-tracks/03-on-device-llm.md) 补缺口；演示取消后迟到事件不会覆盖状态，提交一张数据流图与可运行测试。
