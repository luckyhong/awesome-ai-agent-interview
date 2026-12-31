<!-- question-metadata
---
id: VER-008
volume: 验真卷
chapter: 验真卷
tracks: [agent, 应用, fde, 平台]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：65 位作者 / 83 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
---
-->

# Q8. 日常怎样使用 AI 编程工具？

`验真卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用/FDE/平台 · `证据` 作者推断 · `保质期` 2026-12-31 核验

国内高频 高 · 国内常见问法：平时用哪些 AI 编程工具？怎么用？生成的代码你怎么验收？

[English](../../questions-en/19-verification/08-ai-coding-tools-daily.md)

## 30 秒速答

> 不要背工具清单。说一个你实际使用的任务：先定义输入、边界和验收，再让助手做范围明确的变更，自己检查 diff、运行独立测试，最后决定是否合并。不能解释的代码不因生成速度快而可信。

## 原理图解

以修复裁剪器超预算为例：先写预算 6 必须失败、7 刚好通过两个用例，再让工具查找原因并修改局部。检查有没有悄悄删掉系统消息、放宽测试或引入依赖。运行相关测试和项目入口，记录尚未验证的真实 tokenizer 精度。

将 AI 工具权限限制在所需仓库，敏感数据、秘密和外部操作按团队规则处理。日常任务可用 AI，现场面试是否允许须单独确认；参考 [现场编程](05-live-coding-with-ai.md)。

![日常怎样使用 AI 编程工具？](../../assets/diagrams/ver-008-ai-coding-daily.png)

[可编辑源文件](../../assets/diagrams/ver-008-ai-coding-daily.excalidraw)

## 追问链

**L1（概念）**：何时适合用？
→ 能给出清楚契约、局部范围和验收的任务。

**L2（工程）**：怎么检查生成代码？
→ 读差异与调用点、独立断言、跑入口和关键失败。

**L3（验真）**：工具给出假通过怎么办？
→ 要求原始测试输出与变更证据，必要时自行复跑。

## 常见踩坑

- 以工具名代替工程能力
- 用生成的解释代替阅读
- 让助手修改测试来掩盖失败。

## 证据与来源

- [Canva AI interview example (2025)](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/)

上面的练习方法与案例为编辑建议，不代表招聘统计或个人真实生产经历。

## 过关标准（掌握门禁）

准备一次真实的小改动记录，去掉私密信息，包含需求、diff、独立反例、实际结果和未测试边界。
