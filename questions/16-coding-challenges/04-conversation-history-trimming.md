# Q4. 手写对话历史的 token 裁剪逻辑

`难度` ⭐⭐⭐ · `标签` #代码题 #上下文管理 #手写实现 · `更新` 2026-09-02 · `来源` 综合

## 30 秒速答

> 核心要求：系统消息永远保留、从最新的消息往回保留直到接近 token 预算、且必须按完整的"一问一答"为单位裁剪（不能只保留用户问题却丢掉对应的助手回答，那样上下文逻辑会断裂）。实现上从后往前遍历消息，累加 token 数，超预算就停止，最后记得把顺序还原成正序。真实项目里的 token 计数要用对应模型的分词器，不能用字符数估算。

## 详细解析

```python
def trim_history(
    messages: list[dict],
    max_tokens: int,
    count_tokens,
    keep_recent_pairs: int = 1,
) -> list[dict]:
    """
    messages: [{"role": "system"|"user"|"assistant", "content": str}, ...]，正序
    max_tokens: 历史部分的 token 预算
    count_tokens: 传入文本返回 token 数的函数（应使用对应模型的分词器）
    keep_recent_pairs: 无论预算如何，至少保留最近 N 轮对话
    """
    # 1. 系统消息永远保留，不参与裁剪——它是最重要的指令来源
    system_msgs = [m for m in messages if m["role"] == "system"]
    chat_msgs = [m for m in messages if m["role"] != "system"]

    system_tokens = sum(count_tokens(m["content"]) for m in system_msgs)
    budget = max_tokens - system_tokens
    if budget <= 0:
        # 系统消息本身就超预算，说明配置有问题，直接返回并让上层感知
        return system_msgs

    # 2. 把对话拆成 (user, assistant) 配对，保证裁剪时不会拆散一问一答
    pairs, i = [], 0
    while i < len(chat_msgs):
        if (
            i + 1 < len(chat_msgs)
            and chat_msgs[i]["role"] == "user"
            and chat_msgs[i + 1]["role"] == "assistant"
        ):
            pairs.append([chat_msgs[i], chat_msgs[i + 1]])
            i += 2
        else:
            # 落单的消息（如最新一条还没有回复的用户提问）单独成组
            pairs.append([chat_msgs[i]])
            i += 1

    # 3. 从最新往回累加，超预算就停——最近的对话对当前回复最重要
    kept, used = [], 0
    for idx, pair in enumerate(reversed(pairs)):
        pair_tokens = sum(count_tokens(m["content"]) for m in pair)

        # 即使超预算，也要保底保留最近 N 轮，否则模型会完全失去上下文
        if used + pair_tokens > budget and idx >= keep_recent_pairs:
            break

        kept.append(pair)
        used += pair_tokens

    # 4. 还原正序：kept 是从新到旧收集的，需要翻转回来
    kept.reverse()
    trimmed = [m for pair in kept for m in pair]

    return system_msgs + trimmed
```

**这段实现体现的几个关键设计点**：

1. **系统消息独立处理、永不裁剪**：它承载着最重要的指令约束，被裁掉会导致模型行为完全失控（详见 [10-context-engineering/05](../10-context-engineering/05-instruction-drift.md)）
2. **按一问一答配对裁剪**：这是最容易写错的地方——如果简单地按消息条数从后往前砍，很可能砍出"只有助手回答、没有对应用户提问"的残缺上下文，模型会困惑于这个回答在回应什么
3. **保底保留最近 N 轮**：极端情况下（比如最近一轮的内容特别长，单轮就超预算），如果严格按预算裁剪可能一轮都留不下，模型完全失去上下文。保底机制让它至少能看到最近的对话，宁可略微超预算也好过完全没有上下文
4. **先收集再翻转**：从新到旧遍历是为了优先保留最新内容，但最终返回给模型的必须是正序（对话有时间顺序，乱序会让模型理解错误）
5. **token 计数交给外部函数**：不同模型的分词器不同，把计数逻辑作为参数传入而不是硬编码，既解耦也方便测试（测试时可以传一个简单的模拟函数）

## 面试官可能追问

- 追问 1：为什么不能用字符数除以某个系数来估算 token 数？（答题方向：中英文的字符-token 比例差异很大，且和具体分词器强相关（详见 [01-llm-fundamentals/04](../01-llm-fundamentals/04-tokenization-bpe.md)）——同样 100 个字符，纯英文可能是 25 个 token，中文可能是 60-100 个，代码和特殊符号又是另一个比例。用固定系数估算，在中英混合场景下误差可能大到导致实际请求超限报错，必须用对应模型的真实分词器计数）
- 追问 2：怎么在这个基础上加入摘要压缩？（答题方向：在第 3 步 break 的位置，把被裁掉的那些较早的 pairs 收集起来，调用一次 LLM 生成摘要，作为一条特殊的消息（比如 role 为 system 或者带明确标记的 user 消息）插入到保留的历史之前——这样既控制了长度又保留了早期信息的要点，就是 [04-agent-memory/04](../04-agent-memory/04-multi-turn-history-management.md) 里说的"摘要 + 窗口"混合方案；注意摘要本身也要计入 token 预算，且生成摘要的额外调用有成本和延迟，通常做成异步或者按阈值触发而不是每轮都做）

## 参考资料

- [LangChain - Trim Messages](https://python.langchain.com/docs/how_to/trim_messages/) — 生产级消息裁剪工具的实现参考
