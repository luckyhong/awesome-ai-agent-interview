<!-- question-metadata
---
id: FTN-003
volume: 分轨卷
chapter: 微调与对齐
tracks: [agent, 应用, 平台]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ftn-003/lab.py
asked_in_interviews: 0
---
-->

# Q3. LoRA 是什么原理？为什么能大幅降低微调成本？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 / 平台 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/13-fine-tuning-alignment/03-lora.md)

## 30 秒速答

> LoRA 冻结基座 W，在目标线性层学习低秩增量 ΔW=BA（常带 α/r 缩放）。若输入 d_in、输出 d_out、秩 r，只训练 r(d_in+d_out) 参数而非 d_in×d_out。训练显存通常降低，但仍要保留基座和激活，不代表整个速度或成本按参数比下降。

## 原理图解

W 维度为 4096×4096，r=8：全量 16,777,216 个参数，A=8×4096，B=4096×8，合计 65,536，参数数约 1/256。只统计该矩阵，不能直接推广全模型。前向 y=(W+sBA)x；s 依配置。常见初始化使初始增量为零，同时允许训练后增长。

优点：只优化适配器，较少梯度和优化器状态；可按任务保存不同适配器并切换。缺点：表达能力受目标模块/秩、数据和超参约束；不可保证质量等于全量。推理可在兼容精度/框架下把增量合并回 W，也可保留适配器；量化合并可能产生误差，未合并时仍有额外计算。

实验按矩阵尺寸和 rank 计算、用小向量验证两种前向一致，不能把小矩阵正确当实际训练效果。

![Q3. LoRA 是什么原理？为什么能大幅降低微调成本？](../../assets/diagrams/ftn-003-lora.png)

[可编辑源文件](../../assets/diagrams/ftn-003-lora.excalidraw)

## 可运行 Lab

[本地实验](../../labs/ftn-003/lab.py)

```bash
python3 labs/ftn-003/lab.py
(cd labs/ftn-003 && python3 test_lab.py)
```

标准库真实矩阵计算和参数计数；不训练大模型。

## 追问链

**L1 (概念层)**：为什么低秩可以工作？
→ 假设任务有效更新可在较低维空间表达；原论文实验支持部分任务，并非普适定理。

**L2 (工程层)**：r 怎么选？
→ 目标模块、数据规模、算力和保留测试共同决定；对比多个 r 并记录通用能力。

**L3 (验真层)**：怎样验收适配器？
→ 核对基座和 adapter 版本，比较合并/未合并数值、目标与通用能力、延迟、内存和回滚。

## 常见踩坑

- 只看参数数，误报整机训练显存。
- 说任何 LoRA 合并都无误差。
- 以为冻结基座保证附加适配器不遗忘。

## 证据与来源

- [Hu et al. — LoRA](https://arxiv.org/abs/2106.09685) — 低秩增量及论文实验。
- [Hugging Face PEFT — LoRA](https://huggingface.co/docs/peft/main/en/conceptual_guides/lora) — 适配器与合并实践。

## 过关标准（掌握门禁）

- [ ] 手算 65536 与 1/256。
- [ ] 解释 A/B 的矩阵维度。
- [ ] 运行业务无关的小矩阵合并实验。
