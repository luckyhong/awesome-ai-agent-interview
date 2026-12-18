"""Lab: 成本优化三杠杆 —— 路由、缓存、批处理，各值多少钱。

零依赖，python3 lab.py 直接跑。配套题目：
questions/14-system-design/04-cost-and-latency-optimization.md

单价是假设的示例值（大模型 10 元/百万 token、小模型 1 元/百万 token），
换成你供应商的真实价，结论的形状不变：三杠杆是乘法关系，
先砍大头（路由），再砍重复（缓存），最后砍单价（批处理）。
"""

# ---- 假设（示例单价，面试时换成你的真实数字）----
BIG_PRICE = 10.0     # 元 / 百万 token
SMALL_PRICE = 1.0    # 元 / 百万 token
CACHE_DISCOUNT = 0.1  # 前缀缓存命中部分按 1 折计（各家不同，量级如此）
BATCH_DISCOUNT = 0.5  # 批处理接口常见 5 折


def daily_cost(requests: int, tokens_per_req: int,
               small_ratio: float = 0.0, cache_hit: float = 0.0,
               batch_ratio: float = 0.0) -> float:
    """一天的 token 账（元）。

    small_ratio: 路由到小模型的请求占比
    cache_hit:   输入 token 里命中前缀缓存的占比
    batch_ratio: 走批处理接口的请求占比（只适合能等几小时的离线任务）
    """
    total_tokens = requests * tokens_per_req / 1_000_000  # 百万 token
    price = (1 - small_ratio) * BIG_PRICE + small_ratio * SMALL_PRICE
    cache_factor = (1 - cache_hit) + cache_hit * CACHE_DISCOUNT
    batch_factor = (1 - batch_ratio) + batch_ratio * BATCH_DISCOUNT
    return total_tokens * price * cache_factor * batch_factor


if __name__ == "__main__":
    req, tok = 100_000, 2_000  # 每天 10 万请求，单请求平均 2000 token
    base = daily_cost(req, tok)
    print(f"假设：每天 {req} 请求 × {tok} token，大模型 {BIG_PRICE} 元/百万、小模型 {SMALL_PRICE} 元/百万")
    print(f"  全走大模型            {base:>8.0f} 元/天")
    r = daily_cost(req, tok, small_ratio=0.7)
    print(f"  + 路由 70% 到小模型   {r:>8.0f} 元/天  （省 {(1-r/base)*100:.0f}%）")
    c = daily_cost(req, tok, small_ratio=0.7, cache_hit=0.6)
    print(f"  + 前缀缓存命中 60%    {c:>8.0f} 元/天  （省 {(1-c/base)*100:.0f}%）")
    b = daily_cost(req, tok, small_ratio=0.7, cache_hit=0.6, batch_ratio=0.3)
    print(f"  + 30% 离线走批处理    {b:>8.0f} 元/天  （省 {(1-b/base)*100:.0f}%）")
    print()
    print("三杠杆是乘法不是加法。顺序也有讲究：路由先砍请求数的大头，")
    print("缓存砍重复输入，批处理只对能等的任务成立——在线请求别指望它。")
