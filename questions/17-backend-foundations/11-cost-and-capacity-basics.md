<!-- question-metadata
---
id: BKE-011
volume: 地基卷
chapter: 后端地基
tracks: [agent, 应用]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-011/lab.py
asked_in_interviews: 0
---
-->

# Q11. 容量和成本怎么估算？一个 Agent 产品要多少机器、花多少钱？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 作者推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/17-backend-foundations/11-cost-and-capacity-basics.md)

## 30 秒速答

> 先把需求变成任务到达率、平均停留时长、模型调用数、输入输出 token、存储与带宽。稳态 Little 定律 L=λW 算平均在途；worker 槽位需实测服务时长和余量。费用分项，区分假设、测量与未知。

## 原理图解

假设日活 1 万、人均 5 任务，峰值系数 4、峰段稳态平均时长 90 秒。

| 指标 | 计算 |
|---|---|
| 日任务、平均 QPS | 50,000；50,000/86,400≈0.579 |
| 峰段速率 | 2.315/s（假设） |
| 平均在途 | 2.315×90≈208.3，含排队若 W 含等待 |
| Worker | 仅假设无等待、每台可承载 20 在跑槽、1.5 冗余，ceil(208.3/20×1.5)=16 |
| 日存储 | 每任务 2 MB → 100 GB，未计副本/保留 |
| Token | 输入 20k × $1/M + 输出 3k × $5/M = $0.035/任务；$1,750/日（示例） |

如果 90 秒包含 30 秒队列等待，执行 worker 平均占用应该用 60 秒，而不是 90 秒。单任务平均 3 次模型调用，峰段 RPM 约 2.315×60×3=417；输入 TPM 约 2.778M（20k 是整个任务输入总和）。如果供给低于到达率，不存在该稳定假设。容量估算不能用平均吞吐保证 P95，需要压测长度分布、突发、重试、故障与可扩展上限。

## 可运行 Lab

[本地实验](../../labs/bke-011/lab.py)

```bash
python3 labs/bke-011/lab.py
(cd labs/bke-011 && python3 test_lab.py)
```

原理估算器使用示例价格与假设槽位；新增排队/工作时长区分，不测真实性能。

## 追问链

**L1 (概念层)**：Little 定律能用 P95 替换 W 吗？
→ 不是该定律的含义；它使用稳定区间长期平均，P95 要另测。

**L2 (工程层)**：任务量扩大十倍就十倍机器？
→ 要重新看外部配额、队列、CPU/GPU、DB、带宽和预算，并实测每台槽位。

**L3 (验真层)**：如何向面试官呈现？
→ 列假设、公式、单位、结果和敏感性；价格不冒充实时报价，真实规模不编造。

## 常见踩坑

- 把平均在途当瞬时最高。
- 把排队时长全部当 worker 执行。
- 漏掉输出、失败和工具成本。

## 证据与来源

- [Google SRE Workbook — Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) — 容量与约束的工程设计；本文为假设案例。
- [Little (1961) — A Proof for the Queuing Formula](https://doi.org/10.1287/opre.9.3.383) — 平均数量与平均停留时间。

## 过关标准（掌握门禁）

- [ ] 复算 50k、2.315、208.3、16、1750。
- [ ] 改变等待 30 秒，解释 worker 估算变化。
- [ ] 计算三轮模型 RPM 及 token 总量。
