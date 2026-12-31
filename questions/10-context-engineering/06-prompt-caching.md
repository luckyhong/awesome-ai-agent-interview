<!-- question-metadata
---
id: CTX-006
volume: 区分卷
chapter: 上下文工程 Context Engineering
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ctx-006/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：30 位作者 / 33 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q6. Prompt Caching（提示词缓存）什么时候真能省钱？

`区分卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/10-context-engineering/06-prompt-caching.md)

国内高频 中 · 国内常见问法：Token 成本怎么控？缓存命中率为什么不一样？

## 30 秒速答

> 提示词缓存通常复用符合服务商条件的相同输入前缀计算，不是复用语义相似答案。稳定指令和工具放在可缓存前缀，变动内容放后面；不同模型、设置、缓存期限和最小长度会影响命中。收益取决于写入、命中读取、未命中与输出费用，要用实际用量算账。

## 原理图解

![CTX-006 — 原理图解](../../assets/diagrams/ctx-006-cache-hit.png)

源文件: [ctx-006-cache-hit.excalidraw](../../assets/diagrams/ctx-006-cache-hit.excalidraw)

价格会随服务变动，先做一组无单位教学假设：普通输入 1，首次写缓存 1.25，命中读缓存 0.10。固定 1,000 token 前缀重复 4 次：

- 不缓存：4,000 单位。
- 写一次读三次：1,250 + 3×100 = 1,550 单位（节省 61.25%）。
- 只用一次：1,250 对 1,000，反而贵 25%。

以上只计算前缀，忽略后缀与输出，且假设完全命中和缓存期限内。真实接口也可能没有单独写入费或按不同方式收费。服务商的前缀匹配、缓存断点、最小长度及保留期不同，不要把例子当价格表。当前文档见来源。

查看请求的实际 cached input、普通输入和输出 token，按版本/租户/时间窗口统计。不要为了复用前缀而混合用户数据或冻结应更新的政策；权限和数据正确性优先。前缀变化可能使其后不再命中，但已有更短可复用前缀仍可能命中，具体取决于服务实现。

## 可运行 Lab

[原理实验 labs/ctx-006](../../labs/ctx-006/lab.py)（Python 标准库，固定教学样本，不调用模型或真实服务）。

```bash
python3 labs/ctx-006/lab.py
(cd labs/ctx-006 && python3 test_lab.py)
```

相对价格与计数单位均是教学假设；固定前缀、漂移、单次以及超期都运行，另测相同文本但不同作用域。没有模拟具体供应商部分命中。

## 追问链

**L1（概念层）**：语义缓存和 Prompt Caching 有什么区别？
→ 前者可能复用历史答案；后者复用输入前缀的计算，仍生成新的输出。

**L2（工程层）**：前缀变化为何还可能有部分命中？
→ 若服务保留匹配的较短边界，则此前部分可复用。

**L3（验真层）**：怎么量真实节省？
→ 按供应商实测用量、请求次数、输出和账单分解；报告命中 token 占比而非只报命中请求数。

## 常见踩坑

- 把相对价格当现行报价。
- 把缓存命中看成答案已正确。
- 为了复用而混用用户数据。

## 证据与来源

- [OpenAI — Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) — 输入前缀、可缓存条件与计量方式。
- [Anthropic — Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — 缓存断点、不同存续时间与相对费用；实际定价以文档为准。
- 国内频次依据见 [面经来源](../../interviews/china-hot/SOURCES.md)，问法为改写。

## 过关标准（掌握门禁）

- [ ] 手算一用和四用的模拟账。
- [ ] 解释相同前缀跨作用域为什么仍不可复用应用级数据。
- [ ] 跑 Lab 并区分请求命中与命中输入占比。
