<!-- question-metadata
---
id: EVL-005
volume: 区分卷
chapter: 评估与可观测性
tracks: [agent, 应用, fde, 平台]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/evl-005/lab.py
asked_in_interviews: 0
---
-->

# Q5. RAG 系统怎么评估？有哪些常用指标？

`区分卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用/FDE/平台 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/11-evaluation-observability/05-rag-evaluation.md)

## 30 秒速答

> 把检索、证据、生成、端到端结果拆开评。Recall@K 看已标注相关项被召回多少，Precision@K 看返回前 K 位中的相关比例；MRR 看第一条相关项的倒数排名，nDCG 还考虑分级相关性。多条件问题需量完整证据覆盖；忠实性检查是否依据材料，任务正确性还需材料真实有效。

## 原理图解

![EVL-005 — 原理图解](../../assets/diagrams/evl-005-rag-metrics.png)

源文件: [evl-005-rag-metrics.excalidraw](../../assets/diagrams/evl-005-rag-metrics.excalidraw)

设证书问题的必要证据为 {A,B}。检索顺序 [C,A,D]，K=3：

- Recall@3=1/2=0.5；Precision@3=1/3。
- 单条查询 reciprocal rank=1/2；多条查询取平均才是 MRR。
- 必要证据全覆盖=否：B 缺失。即使 A 第一名、MRR=1，也不能说明能回答。

评测流程：

| 层 | 信号 |
|---|---|
| 初筛候选 | Recall@N、权限过滤与正确版本 |
| 重排和最终上下文 | Recall/Precision@K、排序、完整条件覆盖 |
| 回答 | 事实准确、主张有证据、引用正确、适当拒答 |
| 任务 | 用户实际目标和关键失败，例如错误改进度 |

没有相关证据的请求不是 Recall=0 的随意惩罚项，应单独定义「不可回答」子集和拒答准确率；分母为零要明确记 NA，报告有效样本数。返回不足 K 时说明固定槽位 vs 实际返回分母；重复文档不应重复计为相关。

Ragas 提供多种指标，比如 context recall、faithfulness 等。不同版本/变体可能依赖参考、上下文或评估模型；不要把名字当公式，也不能将模型裁判输出视为真值。

## 可运行 Lab

[原理实验 labs/evl-005](../../labs/evl-005/lab.py)（Python 标准库，固定教学样本，不调用模型或真实服务）。

```bash
python3 labs/evl-005/lab.py
(cd labs/evl-005 && python3 test_lab.py)
```

固定相关 ID 与排名，零相关记 None，不虚报零分。Precision 使用 K 个固定槽位；重复 ID 只计一次。RR 是每题倒数名次，输出另算样本均值。

## 追问链

**L1（概念层）**：RR=1 就足够回答吗？
→ 不；多条件证据可能缺一项。

**L2（工程层）**：没有相关文档怎么评分？
→ Recall 分母为零记 NA，并单列不可回答与安全拒答指标。

**L3（验真层）**：如何测重排与生成贡献？
→ 固定候选比较重排，用理想证据对照生成；最终测端到端，报告样本分母。

## 常见踩坑

- 把单题 RR 叫平均 MRR。
- 零相关文档默认记 0。
- 把忠实性当对真实世界必定正确。

## 证据与来源

- [Ragas — Available metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/) — 检索上下文、回答相关性、忠实性等实现入口。
- [RAGAS (Es et al., 2023)](https://arxiv.org/abs/2309.15217) — 原始评估框架及其假设。

## 过关标准（掌握门禁）

- [ ] 手算 R、P、RR 与全部证据覆盖。
- [ ] 跑 Lab 的重复项、零分母及多证据反例。
- [ ] 区别来源忠实与真实正确。
