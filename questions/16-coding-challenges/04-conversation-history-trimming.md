<!-- question-metadata
---
id: COD-004
volume: 地基卷
chapter: 手写代码题
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/cod-004/lab.py
asked_in_interviews: 0
---
-->

# Q4. 手写对话历史的预算裁剪逻辑

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/16-coding-challenges/04-conversation-history-trimming.md)

## 30 秒速答

> 先从总上下文扣除输出预留、工具定义及协议开销，得到历史预算。系统约束和最新完整轮次优先；按轮倒序选取但不超过硬预算。若必留内容本身装不下，显式失败或走有定义的压缩策略。

## 原理图解

设历史以 system 开头，之后为 user/assistant 成对消息，允许末尾一个尚未回答的 user。系统内容 3 单位，最近一轮 4 单位，预算 6 时，两者不可同时保留，应报错；预算 7 才能容纳。练习使用可注入计数函数，默认字符长度仅用于算术测试。

生产的 tool call 与多个 tool result 必须作为原子组，图片、工具 schema 和聊天模板有额外计数规则。摘要是有损的新材料，不能替换权限或当前指令；保存必要原始信息及版本。

![手写对话历史的预算裁剪逻辑](../../assets/diagrams/cod-004-budget.png)

[可编辑源文件](../../assets/diagrams/cod-004-budget.excalidraw)

## 可运行 Lab

先独立实现，再和本地参考代码及测试对照。

[参考实现](../../labs/cod-004/lab.py)

```bash
python3 labs/cod-004/lab.py
(cd labs/cod-004 && python3 test_lab.py)
```

用字符数模拟预算，验证不可能预算拒绝及完整轮次；需另接真实 tokenizer。

## 追问链

**L1（概念）**：为何整轮？
→ 避免只剩孤立回答或无法解释的上下文。

**L2（工程）**：系统超预算怎么办？
→ 拒绝或明确改变产品策略，不悄悄删规则。

**L3（验真）**：怎么测边界？
→ 6 不够、7 刚好、最后待答 user 保留且总量不超。

## 常见踩坑

- 以「最近必留」为由超预算
- 字符数当真实计数
- 把工具结果单独留下。

## 证据与来源

- [LangChain trim_messages](https://reference.langchain.com/python/langchain-core/messages/utils/trim_messages)

## 过关标准（掌握门禁）

实现严格预算的裁剪器，对临界值、空历史、末尾 user、非法轮序和计数器做测试。说明如何扩展为带工具的历史而不破坏配对。
