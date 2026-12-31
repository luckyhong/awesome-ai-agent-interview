<!-- question-metadata
---
id: COD-004
volume: 地基卷
chapter: 手写代码题
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
lab: labs/cod-004/lab.py
asked_in_interviews: 0
---
-->

# Q4. 手写对话历史的 token 裁剪逻辑

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-18 核验

## 30 秒速答

> 我的思路一句话：系统消息永远留着，剩下的按「一问一答」打包，从最新一轮往回装，装到预算用完为止，最后翻回正序。打包是关键——只留问题丢了回答，或者只留回答丢了问题，模型看到的上下文都是断的。token 数必须用目标模型的分词器数，拿字符数估迟早超限报错。

## 原理图解

裁剪这件事，本质是在预算里做取舍：越新的对话对当前回复越重要，所以从新往旧装，装不下的旧轮次整轮丢。顺序上我分四步：摘系统消息、打包、倒序装、翻正序。

<details>
<summary>参考实现，先自己写再展开</summary>

```python
def trim_history(messages, max_tokens, count_tokens, keep_recent_pairs=1):
    """messages: [{"role": "system"|"user"|"assistant", "content": str}, ...]，正序
    max_tokens: 历史部分的 token 预算（含系统消息）
    count_tokens: 文本 -> token 数，应使用目标模型的分词器
    keep_recent_pairs: 无论预算如何，至少保留最近 N 轮"""
    if max_tokens < 0 or keep_recent_pairs < 0:
        raise ValueError("max_tokens 和 keep_recent_pairs 不能为负")
    for m in messages:
        if not isinstance(m.get("content"), str):
            raise TypeError("本实现只处理 content 为字符串的消息；"
                            "多模态内容块要按类型分别计数")

    # 1. 系统消息永远保留，不参与裁剪
    system_msgs = [m for m in messages if m["role"] == "system"]
    chat_msgs = [m for m in messages if m["role"] != "system"]
    budget = max_tokens - sum(count_tokens(m["content"]) for m in system_msgs)

    # 2. 按 (user, assistant) 打包，裁剪不拆散一问一答
    pairs, i = [], 0
    while i < len(chat_msgs):
        if (i + 1 < len(chat_msgs)
                and chat_msgs[i]["role"] == "user"
                and chat_msgs[i + 1]["role"] == "assistant"):
            pairs.append([chat_msgs[i], chat_msgs[i + 1]])
            i += 2
        else:
            # 落单的单独成组：比如最新一条还没回复的用户提问
            pairs.append([chat_msgs[i]])
            i += 1

    # 3. 从最新往回装，超预算就停。保底的最近 N 轮例外：
    #    宁可略超预算，也不能让模型一点上下文都没有。
    #    系统消息本身就超预算时 budget 为负，靠的也是这条保底。
    kept, used = [], 0
    for idx, pair in enumerate(reversed(pairs)):
        pair_tokens = sum(count_tokens(m["content"]) for m in pair)
        if used + pair_tokens > budget and idx >= keep_recent_pairs:
            break
        kept.append(pair)
        used += pair_tokens

    # 4. 翻回正序：对话有时间顺序，乱序喂给模型它会理解错
    kept.reverse()
    return system_msgs + [m for pair in kept for m in pair]
```

</details>

我写的时候盯住五件事：

1. **系统消息不裁**：它装的是指令和约束，裁掉模型行为直接失控（指令漂移见 [10-context-engineering/05](../10-context-engineering/05-instruction-drift.md)）。它占的 token 先从预算里扣，剩下的才轮到对话。
2. **按轮打包，不按条砍**：这是最容易写错的地方。按条数从后砍，很容易砍出「只有回答、没有问题」的残局，模型不知道这回答在回应什么。
3. **保底最近 N 轮**：最新一轮特别长、单轮就超预算时，严格按预算裁会一轮不剩。我的取舍是略超预算也要留——超一点顶多请求贵一点，没上下文是直接答非所问。
4. **装的时候倒序、交的时候正序**：倒序是为了优先保新的，翻回来是因为模型按时间顺序读对话。
5. **计数函数从外面传**：每个模型的分词器不一样，硬编码计数等于绑死一家。传进来之后测试也好写，塞个 `len` 就能跑逻辑。

还有一个我故意写明的限制：`content` 不是字符串（图片、工具结果这类内容块）我直接抛 `TypeError`。默默 `str()` 一下计数，数字全是错的，还不如当场暴露。

## 可运行 Lab

`labs/cod-004/lab.py` 零依赖，本地直接跑。旁边的 `test_lab.py` 是自检。不连付费 API。

## 追问链

**L1（概念层）**：为什么不能用字符数除以一个系数估 token？
→ 中英文比例差太远，同样 100 个字符，纯英文大约 25 个 token，中文能到 60–100 个，代码和符号又是另一个比例（分词原理见 [01-llm-fundamentals/04](../01-llm-fundamentals/04-tokenization-bpe.md)）。系数估算在中英混合时误差大到能让请求直接超限。估算只配做粗筛，真正卡预算必须用对应分词器数，消息的角色标记还有额外开销，也要算进去。

**L2（工程层）**：复杂度？怎么加摘要压缩？
→ 一趟扫描加一趟计数，O(消息数)，计数本身的成本看分词器。摘要是在第 3 步 `break` 的位置动手：被裁掉的旧轮次收集起来，调一次模型压成一段摘要，作为一条带明确标记的消息插在保留历史之前，摘要本身也计入预算（「摘要+窗口」见 [04-agent-memory/04](../04-agent-memory/04-multi-turn-history-management.md)）。代价是多一次调用的钱和延迟，所以通常按阈值触发或异步做，不每轮都压。还有个取舍我会提：中间某一轮特别大装不下时，我是直接停、后面的旧轮次全丢；跳过它继续装更旧的小轮次能多保一点信息，但上下文会出现时间空洞，我选连续性。

**L3（限时与边界验真）**：面试官当场加边界——空历史怎么办？预算比系统消息还小呢？历史里混着 tool 消息呢？最新一条用户消息本身就超长呢？
→ 空历史返回空列表，不崩。预算比系统消息还小，`budget` 为负，我靠保底逻辑至少留最近一轮，同时这说明配置本身有问题，上层应该告警而不是指望裁剪兜底。tool 消息是真坑：带 `tool_calls` 的 assistant 消息和它后面的 tool 结果必须成组保留，拆开 API 直接报错，我的打包逻辑要扩展成「assistant+其 tool 结果」一组，落单的 tool 结果丢掉。最新一条超长，我不会截断它——截断用户正在问的问题比超预算更糟；真超模型上限就该在入口拒绝并提示用户拆分。限时手写我先写打包和倒序装两个核心，保底和校验随后补，这两处正是面试官盯着看的地方。

## 常见踩坑

- 用字符数乘一个系数估 token。中英混合时，这个估算能直接把请求撑爆。
- 从一轮对话中间切开，或者把 tool 结果和对应的 assistant 消息拆开。
- 最新一条用户消息超长时，从中间截断。正在问的问题被截掉，比超预算更糟。
- 裁完之后顺序反了。模型看到的历史必须还是从旧到新。

## 证据与来源

- [LangChain — trim_messages](https://reference.langchain.com/python/langchain-core/messages/utils/trim_messages) — 官方参考文档：保留系统消息、从最新往回裁、保证以 human 消息开头等生产级语义
- 证据等级说明：裁剪语义与官方工具对齐；保底轮数、超预算取舍是我自己的判断。token 计数要用目标模型分词器这一点，官方工具同样要求传入对应模型的计数器

## 过关标准（掌握门禁）

- [ ] 闭卷口述 30 秒速答，不卡壳
- [ ] 限时 20 分钟手写裁剪：系统消息保留、按轮打包、倒序装、翻正序，四件齐全
- [ ] 亲手验三件事：预算只够一轮时留的是最新轮、系统消息超预算时保底生效、结果顺序是正序
- [ ] L3 四个边界（空历史、预算过小、tool 消息成组、最新消息超长）能逐个说清处理
