<!-- question-metadata
---
id: DEV-002
volume: 分轨卷
chapter: 分轨卷
tracks: [端侧]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
---
-->

# Q4. 端侧隐私：怎样验证数据不出设备？

`分轨卷` · `难度` ⭐⭐⭐⭐ · `轨道` 端侧 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/20-role-tracks/04-on-device-privacy.md)

## 30 秒速答

> 把「不出设备」落实为可审计的数据流：原文、索引、生成结果、日志、崩溃报告、备份和第三方 SDK 分别追踪。端侧和隐私增强云处理不是同义词；云端必须单独满足授权、最小化、保留和删除要求。

## 原理图解

例：本地笔记摘要默认端上，用合成唯一标识做网络、日志、崩溃、备份验证。模型不可用时显示受限状态，不因异常偷偷上云。若用户选择云端，先说明发送哪些片段、处理方与保留约束；脱敏减少风险但不保证不可识别。

Apple Private Cloud Compute 描述特定的远程计算与验证设计，不代表所有第三方云模型都具备相同保障。记录系统能力检测及路径；通过网络抓包和应用日志检查已测路径，但不能宣称证明所有 SDK/系统路径均无泄漏。合规按实际地区与业务另核验。

## 追问链

**L1（概念）**：端侧模型是否足够隐私？
→ 不够，还要检查日志、备份和工具。

**L2（工程）**：用户关云端会怎样？
→ 所有转云分支拒绝，包括失败回退。

**L3（验真）**：怎么验？
→ 合成标记测网络/日志/备份、断网、模型不可用和删除路径。

## 常见踩坑

- 把 PCC 称为不出设备
- 声称脱敏后无风险
- 测试真实隐私数据。

## 证据与来源

- [Apple Private Cloud Compute](https://security.apple.com/blog/private-cloud-compute)
- [Apple Foundation Models](https://developer.apple.com/foundation-models-framework/)

## 过关标准（掌握门禁）

画数据流表（来源、处理地点、保留、访问主体），给出五个合成数据检查及预期。禁止云端时确认无远程请求。
