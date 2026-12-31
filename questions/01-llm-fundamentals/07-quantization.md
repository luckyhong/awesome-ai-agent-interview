<!-- question-metadata
---
id: LLM-007
volume: 地基卷
chapter: LLM 基础必备
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/llm-007/lab.py
asked_in_interviews: 0
---
-->

# Q7. 模型量化是什么？为什么 INT8/INT4 量化能加速推理、降低显存占用？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/01-llm-fundamentals/07-quantization.md)

## 30 秒速答

> 量化用更少位表示权重、激活或 KV Cache，降低存储/访存，但有量化误差。是否加速取决于硬件、内核、模型与负载；不是所有低比特都更快。权重的理论字节数不等于整个推理显存。

## 原理图解

简单对称整数示例：数值 [-1,-0.3,0.2,1]，用有符号四位的对称子范围 [-7,7]。取 scale=max|x|/7=1/7，q=round(x/scale) 并夹紧，再乘 scale 还原。-0.3 → -2/7≈-0.286；0.2 → 1/7≈0.143。真实方法可能使用分组 scale、零点、非均匀码本或离群值处理。

7B 参数 FP16 理论权重 14 GB（十进制）；INT8 7 GB、4-bit 3.5 GB，不含 scale/zero point、填充、激活、KV、临时缓冲、框架与设备系统。权重量化也不等于 KV 量化；混合精度方法可能在计算时反量化。训练后量化与量化感知训练是不同技术。

选择端侧模型时用目标芯片实际测峰值内存、TTFT、生成 token/s、能耗与任务准确性。比特少不等于小模型更聪明。

## 可运行 Lab

[本地实验](../../labs/llm-007/lab.py)

```bash
python3 labs/llm-007/lab.py
(cd labs/llm-007 && python3 test_lab.py)
```

标准库对称量化与反量化，未实现生产 INT4 内核或真实模型评测。

## 追问链

**L1 (概念层)**：INT4 比 FP16 缩小四倍，推理也四倍快？
→ 不保证。数据搬运、反量化、内核支持和计算瓶颈决定实际速度。

**L2 (工程层)**：为什么需要分组和离群值处理？
→ 大范围共享 scale 会挤压小幅权重；不同组/混合精度可降低误差，需额外元数据。

**L3 (验真层)**：怎样评估？
→ 固定模型、输入长度和硬件，分别测预填充、解码、内存、业务准确性及关键失败。

## 常见踩坑

- 把裸权重大小当全进程显存。
- 随意把权重量化推广给 KV。
- 只看 tokens/s 不看质量。

## 证据与来源

- [Dettmers et al. — LLM.int8()](https://arxiv.org/abs/2208.07339) — 离群值与混合精度。
- [Frantar et al. — GPTQ](https://arxiv.org/abs/2210.17323) — 训练后量化。

## 过关标准（掌握门禁）

- [ ] 手算四位示例还原误差。
- [ ] 计算 7B 的三种裸权重大小。
- [ ] 运行数值实验并提出实际设备测量计划。
