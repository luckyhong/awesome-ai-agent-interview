<!-- question-metadata
---
id: COD-005
volume: 地基卷
chapter: 手写代码题
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
lab: labs/cod-005/lab.py
asked_in_interviews: 0
---
-->

# Q5. 手写一个带指数退避重试的 LLM API 调用封装

`地基卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-18 核验

## 30 秒速答

> 我的思路一句话：先分清错误值不值得重试——限流、超时、5xx 这类瞬时的退避后重试，参数错、认证失败这类确定的立刻抛。退避间隔指数增长加随机抖动，服务端给了 `Retry-After` 就听它的，重试次数有硬上限。分类错了，后面退避写得再漂亮都是白烧钱。

## 原理图解

我把封装拆成两半：一半判断「这个错误该不该重试」，一半管「等多久再试」。判断错了的代价很具体：参数错重试三次，三次必然失败，白等十几秒还占配额；限流不重试，用户直接看到报错。

<details>
<summary>参考实现，先自己写再展开</summary>

```python
import random
import time
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime


class RetryableError(Exception):
    """瞬时错误，值得重试（限流、超时、5xx）"""
    def __init__(self, message, retry_after=None):
        super().__init__(message)
        self.retry_after = retry_after  # 服务端明确告知的等待秒数


class NonRetryableError(Exception):
    """确定性错误，重试无意义（参数错、认证失败、额度耗尽）"""


# 同样是 429，额度/账单类重试多少次都不会好，必须按 error code 区分
QUOTA_CODES = {"credit_balance_exhausted", "insufficient_quota",
               "organization_spend_limit_exceeded",
               "project_spend_limit_exceeded",
               "api_key_spend_limit_exceeded"}


def _parse_retry_after(headers):
    """Retry-After 可能是秒数，也可能是 HTTP 日期；头名大小写不敏感。"""
    raw = next((v for k, v in (headers or {}).items()
                if k.lower() == "retry-after"), None)
    if raw is None:
        return None
    try:
        return max(0.0, float(raw))
    except (TypeError, ValueError):
        pass
    try:
        when = parsedate_to_datetime(raw)
        if when.tzinfo is None:
            when = when.replace(tzinfo=timezone.utc)
        return max(0.0, (when - datetime.now(timezone.utc)).total_seconds())
    except (TypeError, ValueError):
        return None  # 解析不了就当没给，走自己的退避


def classify_http_error(status_code, headers=None, error_code=None):
    """把 HTTP 状态码映射成可重试/不可重试，是重试策略的核心判断。"""
    if error_code in QUOTA_CODES:
        return NonRetryableError(f"额度或账单问题（{error_code}），重试无意义")
    # 409 在 OpenAI SDK 里默认可重试，但官方说明是「资源被别人改过了」：
    # 先读当前状态，再决定要不要重放，别盲着重试写操作。
    if status_code in (408, 409, 425, 429) or status_code >= 500:
        return RetryableError(f"瞬时错误：{status_code}",
                              retry_after=_parse_retry_after(headers))
    return NonRetryableError(f"请求本身有问题：{status_code}，重试无意义")


def call_llm_with_retry(call_fn, max_retries=3, base_delay=1.0,
                        max_delay=30.0, sleep_fn=time.sleep):
    """call_fn: 无参函数，执行实际调用，失败时抛上面两类异常之一。
    sleep_fn 可注入，测试时塞假的，不用真等。"""
    if max_retries < 0 or base_delay < 0 or max_delay < 0:
        raise ValueError("重试次数和延迟不能为负")

    last_error = None
    for attempt in range(max_retries + 1):  # 首次调用 + max_retries 次重试
        try:
            return call_fn()
        except NonRetryableError:
            raise  # 确定性错误立刻抛，不浪费时间和配额
        except RetryableError as e:
            last_error = e
            if attempt == max_retries:
                break
            if e.retry_after is not None:
                # 服务端说了等多久就等多久，不拿 max_delay 去截它——
                # 截短了提前重试，只会再吃一个 429。
                delay = max(0.0, e.retry_after)
            else:
                # 指数退避 1s、2s、4s……封顶后加抖动：
                # 实际等封顶值的一半到全部之间，打散并发重试的时刻
                capped = min(base_delay * (2 ** attempt), max_delay)
                delay = capped * (0.5 + random.random() * 0.5)
            sleep_fn(delay)

    raise RetryableError(
        f"重试 {max_retries} 次后仍然失败，最后一次错误：{last_error}"
    ) from last_error
```

</details>

我盯住五件事：

1. **分类先于退避**：无差别重试是最贵的写法。尤其 429 要看 error code——限流等一等就好，额度耗尽等到天亮也没用，两者状态码一模一样。
2. **`Retry-After` 听服务端的，且不截断**：它给的是下限，提前重试只会再被限一次。我的 `max_delay` 只管自己算的退避，管不着服务端的要求；真嫌它给得太久，正确做法是放弃这次请求走降级，不是偷偷少等。
3. **抖动不是装饰**：同一时刻被限流的一批请求，不加抖动会在同一时刻一起重试，把刚缓过来的服务再打趴下。我用的是等「一半到全部」之间，保底等一半，不至于退避了个寂寞。
4. **`Retry-After` 有两种格式**：秒数和 HTTP 日期，头名还大小写不敏感。只按秒数解析，遇到日期格式直接抛 `ValueError`，重试封装自己先崩了——这种坑我踩过，所以解析单独抽了函数，解析不了就退回自己的退避。
5. **次数用尽要带上最后一次错误**：上层拿到异常得判断是降级、告警还是告诉用户，只给一句「失败了」不够。`sleep_fn` 可注入也是同理：不注入，单测就得真等十几秒，没人会写这种测试。

真实调用里 key 从 `os.environ` 读，不写进代码；这层封装只管重试，不管鉴权。

## 可运行 Lab

`labs/cod-005/lab.py` 零依赖，本地直接跑。旁边的 `test_lab.py` 是自检。不连付费 API。

## 追问链

**L1（概念层）**：为什么退避要指数增长，固定间隔不行吗？
→ 固定间隔的问题是：服务过载时你每秒敲一次门，敲门本身就在加重过载。指数增长是主动把压力降下来，给服务端恢复的时间，间隔封顶则保证最坏等待可控。固定间隔只适合「对方明确说好每 N 秒轮询一次」的场景。

**L2（工程层）**：LLM 调用重试和普通接口有什么不同？多层都重试会怎样？
→ 三个不同。单次调用贵，失败的调用可能已经烧了 token 和好几秒，无谓重试的代价大得多，所以分类更要准。流式响应中途断了不能简单重跑，已经吐给用户的内容会重复或接不上，要么从断点续，要么明确告诉用户重来。有副作用的调用（已经触发工具执行）重试可能重复执行，得靠幂等键在更上层兜。多层重试会放大：上层重试 3 次、每层下层再重试 3 次，一次故障变成 9 次以上请求，服务越过载你打得越狠。约定只在一层重试——通常是最贴近实际调用的那层，SDK 自带的重试也要关掉或算进总账（错误处理全景见 [05-tool-use-function-calling/04](../05-tool-use-function-calling/04-error-retry-fallback.md)）。

**L3（限时与边界验真）**：面试官当场加边界——`Retry-After` 给了 3600 秒怎么办？一百个并发请求同时被限流呢？调用本身没有超时、一直挂着呢？
→ 给 3600 秒我不会真等一小时：重试要有总时间预算，预算内等不起就放弃走降级，把「一小时后恢复」如实告诉上层。并发齐限流靠抖动打散只是第一步，真扛量还要在客户端做并发上限和令牌桶，别等服务端用 429 教你。调用挂死是超时问题不是重试问题：每次调用先设超时，超时算瞬时错误进重试；没有超时的重试封装，一次挂死就能把整个请求拖到天荒地老。限时手写我先写分类和退避主干，`Retry-After` 解析最后补——但我会先把「它有两种格式」说出口，免得写完被问住。

## 常见踩坑

- 参数错误、额度用尽也重试。这类失败再试一次，结果一样。
- `Retry-After` 给了很长的等待，仍然死等。重试要有总时间预算，等不起就降级。
- 调用本身没有超时。一次挂死，重试逻辑根本轮不到。
- 上层和下层都重试。一次故障会被乘起来。

## 证据与来源

- [AWS Architecture Blog — Exponential Backoff and Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — 官方一手：封顶指数退避与抖动的经典论述，含 100 个客户端竞争的模拟结果
- [OpenAI — Error codes](https://developers.openai.com/api/docs/guides/error-codes) — 官方一手：429 的不同成因（限流 vs 额度/账单）、`Retry-After` 的处理指引、5xx 重试建议
- 证据等级说明：退避与抖动、错误分类为官方一手；总时间预算、只在一层重试是我自己的工程取舍

## 过关标准（掌握门禁）

- [ ] 闭卷口述 30 秒速答，不卡壳
- [ ] 限时 20 分钟手写封装：错误分类、指数退避、抖动、`Retry-After`、次数上限，五件齐全
- [ ] 注入假 `sleep_fn` 验三件事：确定性错误只调一次、限流按 `Retry-After` 等、次数用尽异常带最后一次错误
- [ ] L3 三个边界（超长 Retry-After、并发齐限流、调用挂死）能逐个说清处理
