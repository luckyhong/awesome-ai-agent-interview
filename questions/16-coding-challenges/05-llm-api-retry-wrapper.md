# Q5. 手写一个带指数退避重试的 LLM API 调用封装

`难度` ⭐⭐ · `标签` #代码题 #重试 #工程实践 · `更新` 2026-09-02 · `来源` 综合

## 30 秒速答

> 关键点：**区分错误类型**（限流、超时这类瞬时错误值得重试；参数错误、认证失败这类确定性错误重试没有意义，应该立刻抛出）、**指数退避**（每次重试的间隔递增，避免在服务已经过载时继续加压）、**加入随机抖动 jitter**（防止大量并发请求在同一时刻集中重试，造成新的流量尖峰）、**尊重服务端的 Retry-After**（如果响应里明确告知了应该等多久，优先按它来）、以及**明确的最大重试次数上限**。

## 详细解析

```python
import random
import time


class RetryableError(Exception):
    """瞬时错误，值得重试（限流、超时、5xx）"""
    def __init__(self, message: str, retry_after: float | None = None):
        super().__init__(message)
        self.retry_after = retry_after  # 服务端明确告知的等待时间


class NonRetryableError(Exception):
    """确定性错误，重试无意义（参数错误、认证失败、内容被拦截）"""


def call_llm_with_retry(
    call_fn,
    max_retries: int = 3,
    base_delay: float = 1.0,
    max_delay: float = 30.0,
):
    """
    call_fn: 无参函数，执行实际的 API 调用；失败时应抛出上面两类异常之一
    """
    last_error = None

    for attempt in range(max_retries + 1):  # 首次调用 + max_retries 次重试
        try:
            return call_fn()

        except NonRetryableError:
            # 确定性错误：重试还是会失败，立刻抛出，不浪费时间和配额
            raise

        except RetryableError as e:
            last_error = e
            if attempt == max_retries:
                break  # 重试次数用尽，跳出后统一抛出

            if e.retry_after is not None:
                # 服务端明确说了等多久，优先听它的
                delay = min(e.retry_after, max_delay)
            else:
                # 指数退避：1s, 2s, 4s, ... 并设上限
                delay = min(base_delay * (2 ** attempt), max_delay)
                # 加入抖动，避免大量并发请求同时重试造成流量尖峰
                delay = delay * (0.5 + random.random() * 0.5)

            time.sleep(delay)

    raise RetryableError(
        f"重试 {max_retries} 次后仍然失败，最后一次错误：{last_error}"
    )


def classify_http_error(status_code: int, headers: dict) -> Exception:
    """把 HTTP 状态码映射成可重试/不可重试两类，是重试策略的核心判断"""
    if status_code == 429:  # 限流
        retry_after = headers.get("Retry-After")
        return RetryableError(
            "请求频率超限",
            retry_after=float(retry_after) if retry_after else None,
        )
    if status_code >= 500:  # 服务端错误，通常是瞬时的
        return RetryableError(f"服务端错误：{status_code}")
    if status_code in (400, 401, 403, 422):  # 参数/认证/权限问题
        return NonRetryableError(f"请求本身有问题：{status_code}，重试无意义")
    return NonRetryableError(f"未预期的状态码：{status_code}")
```

**这段实现体现的几个关键设计点**：

1. **错误分类是重试策略的核心**：无差别地对所有失败重试，遇到参数错误时会白白浪费三次调用的时间和配额（且每次都必然失败）。用异常类型把"值得重试"和"重试无意义"分开，是整个封装最重要的设计
2. **优先尊重 `Retry-After`**：服务端明确告知了应该等多久时，按它来比自己算的退避时间更准确，也更"守规矩"（无视 Retry-After 继续密集重试可能导致被进一步限流甚至封禁）
3. **抖动（jitter）不是可选项**：如果没有随机抖动，同一时刻被限流的一批请求会在完全相同的时刻集中重试，形成周期性的流量尖峰，可能让服务端持续过载——这是分布式系统里的经典问题（Thundering Herd）
4. **退避有上限**：纯指数增长几次之后延迟会变得不可接受（1s→2s→4s→8s→16s→32s...），设 `max_delay` 上限保证最坏情况下的等待时间可控
5. **重试次数用尽后抛出明确错误**：包含最后一次的失败原因，便于上层判断该降级、告警还是向用户反馈（详见 [05-tool-use-function-calling/04](../05-tool-use-function-calling/04-error-retry-fallback.md)）

## 面试官可能追问

- 追问 1：LLM 场景的重试和普通 HTTP 接口重试有什么特殊之处？（答题方向：几个差异——**单次调用成本高**（每次失败的调用可能已经消耗了 token 费用和数秒时间），所以无谓的重试代价比普通接口大得多，错误分类的价值更高；**流式响应的重试更复杂**（如果已经流式返回了一部分内容给用户，中途失败后重试会导致内容重复或不连贯，通常需要特殊处理而不是简单重跑）；**幂等性问题**（如果这次调用已经触发了有副作用的工具执行，重试可能造成重复执行，需要在更上层做幂等保护）
- 追问 2：多层调用链上每层都做重试会有什么问题？（答题方向：会产生**重试放大**——上层重试 3 次、每次都触发下层再重试 3 次，一次底层故障最终可能变成 9 次甚至更多的实际请求，在服务已经过载的情况下等于持续加压，可能引发雪崩。正确做法是明确约定重试逻辑只在某一层负责（通常是最接近实际调用的那一层），其他层遇到失败直接向上传递而不自己重试）

## 参考资料

- [AWS - Exponential Backoff and Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — 指数退避与抖动的经典工程实践
