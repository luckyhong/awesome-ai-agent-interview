<!-- question-metadata
---
id: PLT-002
volume: 分轨卷
chapter: 分轨卷
tracks: [平台]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
---
-->

# Q6. 推理优化：批处理、投机解码与前缀缓存怎么选？

`分轨卷` · `难度` ⭐⭐⭐⭐ · `轨道` 平台 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/20-role-tracks/06-inference-optimization.md)

## 30 秒速答

> 预填充处理输入，生成逐 token 进行；实际瓶颈取决于硬件和负载。连续批处理改善调度利用率，投机解码用草稿与验证减少目标模型步数，前缀缓存复用 KV。分别测首字、生成间隔、吞吐、显存与质量，不承诺固定倍数。

## 原理图解

批处理算例：两个请求分别 2 和 6 个输出 token，静态成批时 6 个调度步占 12 个槽，其中 8 个有用（假设固定两槽）。连续调度可在短任务完成后接新请求；真实吞吐还受预填充、KV、显存和公平性制约。

投机解码必须使用正确接受/拒绝采样或确定性校验；简单挑看起来相似的 token 不保分布。原论文报告特定设置下加速，不是通用指标。前缀缓存只节省对应已缓存输入部分的预填充；租户隔离和模型版本是必要缓存边界。改变前缀会降低可复用块，不能据此保证成本固定下降。

## 追问链

**L1（概念）**：TTFT 与生成间隔差别？
→ 前者含排队和预填充，后者反映逐步生成。

**L2（工程）**：投机解码何时不划算？
→ 低接受率或额外草稿成本压过收益，实测判断。

**L3（验真）**：如何比较三个优化？
→ 相同模型、负载分布和质量要求，分开开关并报告资源及尾延迟。

## 常见踩坑

- 批越大越好
- 把论文倍数当线上承诺
- 跨租户前缀共享未做隔离。

## 证据与来源

- [Speculative decoding paper](https://arxiv.org/abs/2211.17192)
- [vLLM Automatic Prefix Caching](https://docs.vllm.ai/en/stable/features/automatic_prefix_caching/)
- [vLLM security and prefix cache isolation](https://docs.vllm.ai/en/stable/usage/security/)
- [Efficient Memory Management for LLM Serving with PagedAttention](https://arxiv.org/abs/2309.06180)

## 过关标准（掌握门禁）

重算槽利用率 8/12；设计含长短输入输出混合、冷/热前缀与接受率的基准矩阵，明确没有 GPU 时仅是算例。
