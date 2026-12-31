<!-- question-metadata
---
id: DEV-001
volume: 分轨卷
chapter: 分轨卷
tracks: [端侧]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/dev-001/lab.py
asked_in_interviews: 0
---
-->

# Q3. 端侧大模型：内存、速度与电量怎么算？

`分轨卷` · `难度` ⭐⭐⭐⭐ · `轨道` 端侧 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/20-role-tracks/03-on-device-llm.md)

## 30 秒速答

> 先算权重，再算 KV Cache、激活及运行时，最后在目标设备测峰值内存、首字、生成速度和热状态。端云路由按隐私、设备能力和质量要求选，而不是看到小参数就认定可部署。

## 原理图解

3B 参数 × 4 bit ÷ 8 = 1.5 GB 原始权重（十进制），不含量化比例、元数据或临时缓冲。若 24 层、8 KV heads、head_dim=128、2048 token、FP16，KV≈2×24×8×128×2048×2=201,326,592 bytes≈192 MiB，单序列且无额外分配。

单序列 dense decode 若每 token 从内存读取约 1.5 GB 权重，50 GB/s 理想带宽给出约 33 token/s 的数量级估算，不是实测上限（缓存、稀疏、批处理和内核改变流量）。Apple 2025 技术报告描述特定模型的量化与 KV 共享；不能推广到所有设备。实际须压测短/长上下文、冷/热启动和持续生成。

![端侧大模型：内存、速度与电量怎么算？](../../assets/diagrams/dev-001-memory.png)

[可编辑源文件](../../assets/diagrams/dev-001-memory.excalidraw)

## 可运行 Lab

实际整数运算验证裸权重与 KV 字节数；不调用模型，不测设备速度。

[参考实现](../../labs/dev-001/lab.py)

```bash
python3 labs/dev-001/lab.py
(cd labs/dev-001 && python3 test_lab.py)
```

## 追问链

**L1（概念）**：上下文翻倍时 KV 如何？
→ 在同配置下近似翻倍，除非压缩或窗口限制。

**L2（工程）**：量化为何不一定更快？
→ 解量化与内核支持影响实际表现。

**L3（验真）**：设备不足怎么办？
→ 缩短输入/输出或禁用，转云前满足隐私授权和质量条件。

## 常见踩坑

- 把设备总 RAM 当可用预算
- GB/MiB 混用
- 理论速度写成手机实测。

## 证据与来源

- [Apple 2025 foundation model report](https://machinelearning.apple.com/research/apple-foundation-models-2025-updates)
- [Apple Foundation Models](https://developer.apple.com/foundation-models-framework/)
- [Apple model availability](https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models)

## 过关标准（掌握门禁）

自行重算 4096 token 的 KV（384 MiB），设计带目标设备、模型版本、热状态、质量样本与离线降级的测量表。没有设备就明确只做计算。
