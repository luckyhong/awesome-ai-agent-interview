<!-- question-metadata
---
id: AGT-008
volume: 地基卷
chapter: Agent 核心架构
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/agt-008/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：26 位作者 / 29 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
---
-->

# Q7. 意图识别和路由怎么做？分到预设之外怎么办？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/03-agent-fundamentals/08-intent-recognition-and-routing.md)

国内高频 中 · 国内常见问法：意图怎么分？一句里有两个意图怎么办？分到预设之外怎么办？

## 30 秒速答

> 意图识别回答用户要做什么，路由把它交给合适的处理链。规则能处理的先用规则，复杂说法用分类器；输出限定在已有意图和不确定类别。遇到多意图要拆分或澄清，未知请求不能硬塞给最相似的处理链。路由只决定去哪里，不授权执行。

## 原理图解

![AGT-008 — 原理图解](../../assets/diagrams/agt-008-intent-routing.png)

源文件: [agt-008-intent-routing.excalidraw](../../assets/diagrams/agt-008-intent-routing.excalidraw).

退款客服可以先区分「查物流」「申请退款」「其他」。不同意图各有处理链，退款仍要核验订单及用户确认。规则的优势是成本低、好查错，不是永远可靠。

| 输入 | 期望标签 |
|---|---|
| 我要退款 | refund |
| 快递到哪了 | shipping |
| 退款之后快递到哪了 | clarify / split |
| 不要退款，我想看看课程目录 | other / clarify |
| 你们老板是谁 | human / other |

最后两种方向说明：关键词命中不等于有效意图，否定、转折、引用别人说的话都可能误触发。固定规则无法覆盖所有表达，测试里要保留反例。

分类器应输出明确定义的标签、可能的多标签或 abstain（拒绝分类），业务代码再确定 Handler。别把模型自报的置信度当作真实概率；阈值要用标注集校准。评测时分别报告已知类别的混淆矩阵、未知请求被错误自动化的比例、澄清率和多意图覆盖，不只报总体准确率。

见 [AGT-004](04-agent-vs-workflow.md)：分类后按照预置路径处理是 Workflow；开放式选择下一次行动才引入 Agent。

## 可运行 Lab

[原理实验 labs/agt-008](../../labs/agt-008/lab.py)（Python 标准库，不调用模型或真实服务）。

```bash
python3 labs/agt-008/lab.py
(cd labs/agt-008 && python3 test_lab.py)
```

本实验使用中文关键词（不含 LLM）。先预测「退款之后快递到哪了」和「不要退款，我想看看课程目录」：前者进入 clarify，后者的旧规则会误判 refund；保留这个负例来暴露规则边界。改进版对该否定句选择 clarify，仍不是通用语义分类器。两种版都只返回处理链，不触发退款。

## 追问链

**L1（概念层）**：一定要大模型分类吗？
→ 不。清晰入口用规则，复杂表达再用分类模型。

**L2（工程层）**：误分类如何恢复？
→ 先确认而不是直接做副作用；允许下一轮纠正标签。记录原输入、预测、用户更正及是否已执行。

**L3（验真层）**：95% 准确率说明什么？
→ 先问分母、类别分布和未知比例。把误路由的高风险请求与普通类别错误单独报告。

## 常见踩坑

- 把关键词命中当成真实意图。
- 把路由输出直接当退款授权。
- 只报单一总准确率。

## 证据与来源

- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents) — 区分固定编排与动态决策、强调可靠反馈和清晰停止条件。
- 国内频次与样本口径见 [面经来源](../../interviews/china-hot/SOURCES.md)，常见问法为改写。

## 过关标准（掌握门禁）

- [ ] 给带否定、多意图、未知的请求标注期望路由。
- [ ] 跑出 Lab 中关键词误判，并解释为什么不应写入真实业务。
- [ ] 设计带未知类和多标签的测评集。
