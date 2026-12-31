<!-- question-metadata
---
id: VER-003
volume: 验真卷
chapter: 验真
tracks: [agent, 应用, fde, 平台]
difficulty: 4
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
lab: labs/ver-003/lab.py
asked_in_interviews: 0
---
-->

# Q3. 指标验真：分母、基线、标注怎么备？

`验真卷` · `难度` ⭐⭐⭐⭐ · `轨道` Agent/应用/FDE/平台 · `证据` 作者推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/19-verification/03-metrics-verification.md)

## 30 秒速答

> 指标首先是可重算的定义，而非漂亮数字。说明单位、分母、抽样、判分、基线及失败样本；有随机性就对同一任务重复并按组统计。总体平均不能覆盖高风险错误。

## 原理图解

合成例：旧版 16/20 成功，新版 18/20，80%→90%，增加 10 个百分点。若新版只跑 18 条并排除两条失败，18/18 不能与 16/20 比。两版须同题、同成功定义，保留逐条配对变化：哪些从失败变成功、哪些退化。

20 条样本不足以证明线上稳定；二项置信区间要求合适的抽样/独立性假设，相关任务或重复试验不能当独立用户。模型裁判与人工标注分歧应单独记录；安全失败不得平均掉。

![指标验真：分母、基线、标注怎么备？](../../assets/diagrams/ver-003-metrics.png)

[可编辑源文件](../../assets/diagrams/ver-003-metrics.excalidraw)

## 可运行 Lab

执行同题配对计数，20 题从 16 到 18 但有一条关键退化；删除一条题会拒绝比较。

[参考实现](../../labs/ver-003/lab.py)

```bash
python3 labs/ver-003/lab.py
(cd labs/ver-003 && python3 test_lab.py)
```

## 追问链

**L1（概念）**：百分点与相对提升区别？
→ 80→90 是 +10pp，相对 +12.5%。

**L2（工程）**：如何比较随机 Agent？
→ 同题多次、固定版本、区分 pass@k/pass^k 和任务级分组。

**L3（验真）**：安全失败如何算？
→ 单列关键失败并作为发布门槛。

## 常见踩坑

- 分母变化不说明
- 只报一次最好结果
- 拿评测集反复调参当保留集。

## 证据与来源

- [Anthropic agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- [NIST confidence intervals](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)

上面的练习方法与案例为编辑建议，不代表招聘统计或个人真实生产经历。

## 过关标准（掌握门禁）

给一份逐条 CSV 或 JSONL 重算两个指标。至少包含一个旧对新错、一条关键失败，写明不确定性。参照 [Prompt 评估 Lab](../../labs/prm-006/lab.py)。
