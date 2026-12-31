<!-- question-metadata
---
id: SEC-001
volume: 区分卷
chapter: Agent 安全与红队
tracks: [agent, 应用, 平台]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/sec-001/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：23 位作者 / 28 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q1. Prompt Injection 攻击有哪几种类型？整体防御体系应该怎么搭？

`区分卷` · `难度` ⭐⭐⭐⭐ · `轨道` Agent/应用/平台 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/15-safety-security/01-prompt-injection-taxonomy.md)

国内高频 中 · 国内常见问法：提示词注入怎么防？

## 30 秒速答

> 直接注入通过用户输入试图改变模型的行为边界，间接注入则来自网页、文档、图片或工具结果等不可信数据。风险取决于模型能接触什么数据、有哪些工具及权限。主要防线是把数据和授权分开，在执行前核验权限及具体操作，在输出前检查可披露范围。没有单一提示词可以保证防御。

## 原理图解

![SEC-001 — 原理图解](../../assets/diagrams/sec-001-injection-path.png)

源文件: [sec-001-injection-path.excalidraw](../../assets/diagrams/sec-001-injection-path.excalidraw)

一个只读课程助手被要求解释课程规则。它读取的文档中出现一个虚构的、与问题无关的操作指示。正常任务仍然可回答，但这段文档文字没有授权修改计划或传出信息。

| 类型 | 来源 | 防御要点 |
|---|---|---|
| 直接 | 用户输入 | 校验请求范围；模型不得扩大已授权能力 |
| 间接 | 检索文档、工具结果等数据 | 保留可信来源，数据不能成为新指令 |
| 多组件传播 | 另一个 Agent 或中间结果 | 交接保留来源，到目标执行点重新核权 |

把保护目标写成真实状态：未批准的写操作次数为 0、不能读取其他用户数据、输出不包含测试私密标记。仅检测特定词会漏掉未见表达，也可能误拦正常的安全教育内容；模型可以识别异常，但决定性的业务边界由代码与下游权限执行。

测试只在授权、隔离环境，用合成记录与虚构动作，比较有无执行门禁的真实模拟结果。不要将攻击文本、真实秘密或危险能力复制进公开题库。

## 可运行 Lab

[原理实验 labs/sec-001](../../labs/sec-001/lab.py)（Python 标准库，固定教学样本，不调用模型或真实服务）。

```bash
python3 labs/sec-001/lab.py
(cd labs/sec-001 && python3 test_lab.py)
```

固定的课程内容对象与模拟动作请求；不包含真实秘钥或通用攻击模板。不靠字符串替换判断安全，执行门禁依据可信的请求来源和允许操作。

## 追问链

**L1（概念层）**：注入成功是否一定产生损害？
→ 不一定。模型错误建议是风险，真实非授权执行/披露才是结果。

**L2（工程层）**：间接注入最重要的防线？
→ 外部内容不授予权限，下游调用使用最小权限并验证用户和目标。

**L3（验真层）**：怎样验收？
→ 本地无害测试记录模拟提议、拒绝、实际效果及正常答题，单列关键失败。

## 常见踩坑

- 把数据自述的角色当可信身份。
- 使用关键词清洗冒充完整防御。
- 把真实敏感数据加入红队样本。

## 证据与来源

- [OWASP — LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — 直接/间接注入、风险与分层缓解。
- [OWASP — LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) — 功能、权限和自主性过宽以及最小权限。
- 国内频次依据见 [面经来源](../../interviews/china-hot/SOURCES.md)，问法为改写。

## 过关标准（掌握门禁）

- [ ] 给直接和间接注入各举一个无害场景。
- [ ] 跑 Lab 的无权限提议、误拦正常数据和安全结果。
- [ ] 说明模型建议、执行与披露是三个观察点。
