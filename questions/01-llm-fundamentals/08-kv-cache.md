<!-- question-metadata
---
id: LLM-008
volume: 地基卷
chapter: LLM 基础必备
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-29
half_life_days: 365
lab: labs/llm-008/lab.py
asked_in_interviews: 0
---
-->

# Q8. KV Cache 是什么？为什么能加速自回归生成？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-29 核验

## 30 秒速答

> 自回归生成时，模型每生成一个新 token，都要基于"之前所有 token"重新计算一次注意力，如果每次都从头重新计算前面所有 token 的 Key 和 Value 向量，会产生大量重复计算。KV Cache 的做法是把已经计算过的 Key、Value 向量缓存下来，生成新 token 时只需要计算这个新 token 自己的 Key/Value，直接复用缓存里已经算好的历史部分，避免了重复计算，自回归生成的速度快一大截。代价是**需要额外的显存来存储这份缓存**，且缓存会随着生成序列变长而线性增长，是长序列推理场景下显存占用的主要来源之一。

## 原理图解

先看缓存省的是什么：历史的 Key 和 Value 不用重算。这一步对历史做注意力，仍然随长度变贵。

![KV Cache 省的是重算，代价是显存](../../assets/diagrams/llm-008-kv-cache.png)

源文件：[llm-008-kv-cache.excalidraw](../../assets/diagrams/llm-008-kv-cache.excalidraw)。

**没有 KV Cache 会怎样**：自回归生成第 n 个 token 时，模型需要用第 n 个位置的 Query 向量，去和序列中第 1 到第 n 个位置的所有 Key 向量做注意力计算，再对所有 Value 向量加权求和。如果不做任何缓存，每生成一个新 token，都要把从第 1 个 token 到当前位置的所有 Key、Value **重新计算一遍**——但实际上，前面 n-1 个 token 的 Key、Value 计算结果和上一步生成时完全一样（这些 token 的内容没有变化），重新计算是完全冗余的。

**KV Cache 的做法**：把每一步计算出的 Key、Value 向量缓存下来，生成下一个 token 时，只需要计算**新增的这一个 token**的 Key、Value，然后直接从缓存里读取之前所有 token 已经算好的 Key、Value 拼接起来。省掉的是历史 K/V 的重算。这一步的注意力本身还是要拿新 Query 去对全部历史 Key 做，序列越长这一下越贵——别把「不用重算历史 K/V」说成「这一步变成只处理一个 token」。它大幅减少了自回归生成里的冗余计算，是几乎所有生产级 LLM 推理服务的标准优化手段。

**KV Cache 带来的显存代价**：缓存本身需要占用显存，且**占用量随生成序列长度线性增长**——序列越长，需要缓存的历史 Key/Value 越多。对于需要支持长上下文、多并发请求的推理服务，KV Cache 占用的显存甚至可能超过模型参数本身占用的显存，成为限制"能同时处理多少请求""能处理多长上下文"的关键瓶颈。这也是为什么围绕 KV Cache 的显存优化（量化 KV Cache、跨注意力头共享 KV、分页式显存管理如 PagedAttention 等技术）是大模型推理工程里一个专门的重要研究方向。

**和 Context Engineering 的关联**：这也从推理层面解释了为什么"上下文越长，推理成本越高"不只是一个抽象的说法——上下文里的每一个 token 都会占用对应的 KV Cache 显存，参考 [10-context-engineering](../10-context-engineering/) 分类里讨论的上下文压缩、按需检索等手段，从应用层面减少不必要的上下文长度，直接对应着推理层面更少的 KV Cache 占用和更快的响应速度，两者是同一个问题在不同层面的体现。

## 可运行 Lab

`labs/llm-008/lab.py` 零依赖直接跑，是个 KV Cache 显存估算器。

**先预测再跑**：32 层、32 个 KV 头、头维度 128、fp16，8K 上下文时单个请求的 KV Cache 占多少显存？1GB、4GB 还是 16GB？

跑出来是 **4GiB/请求**（512KB/token）。留 60GiB 给 KV Cache，并发只能开 15。把 KV 头砍到 8 个（GQA），每请求降到 1GiB、并发翻到 60——新模型普遍上 GQA，图的就是这个。上下文翻倍到 16K，GQA 并发腰斩回 30；KV 量化到 int8，又能翻回 120。长上下文和并发抢的是同一块显存，这笔账面试时要能当场算。

## 追问链

**L1（概念层）**：KV Cache 省的到底是哪部分计算？
→ 历史 token 的 K、V。生成第 n 个 token 时，前 n-1 个 token 的 K、V 和上一步算出来的一模一样，重算纯属浪费。缓存之后每步只算新 token 自己的 Q、K、V，再和缓存里的历史 K、V 做注意力。注意 Q 不缓存——每步的 Query 都是新的。

**L2（工程层）**：PagedAttention 解决什么问题？前缀缓存又是怎么回事？
→ 传统实现给每个请求预留一整块连续显存，按最大长度算，实际用不满，碎片和浪费严重。PagedAttention 借操作系统的分页思路，把 KV Cache 切成固定大小的块按需分配，浪费只剩最后一块。前缀缓存是另一招：多个请求共享相同的开头（比如同一份系统提示词），这部分 KV 只存一份、大家共用。两个都是显存利用率的账，不是模型效果的账。

**L3（验真层）**：你部署的服务 KV Cache 占多少显存？并发能开多大？怎么算出来的？
→ 答法要点：说得出估算公式的输入——层数、KV 头数、头维度、序列长度、精度字节数，乘出来每 token 多少 KB，再乘并发和上下文长度。报得出这个账，说明你真部署过；只会说「KV Cache 很占显存」，是背的。

## 常见踩坑

- 把 KV Cache 说成「把整段历史重新算一遍」。它缓存的是已经算过的 Key 和 Value，新 token 只算自己那一份。
- 以为缓存不占显存。序列越长、并发越高，这份缓存线性涨，长上下文时常常比权重更先顶满。
- 只说「开了缓存更快」，报不出层数、头数、序列长度乘出来的每 token 占用。

## 证据与来源

- [Efficient Memory Management for Large Language Model Serving with PagedAttention（Kwon et al., 2023）](https://arxiv.org/abs/2309.06180) — 官方一手：vLLM 论文，PagedAttention 与 KV Cache 显存浪费的实测数据都在这里
- 证据等级说明：PagedAttention 机制为官方一手；前缀缓存的适用判断是我的工程经验，属作者推断

## 过关标准（掌握门禁）

- [ ] 闭卷讲清 KV Cache 省掉的是哪一段重复计算
- [ ] 能说出缓存随序列长度线性增长，并会估一笔显存账
- [ ] L3 追问能用自己的部署数字回答；没部署过就直说
