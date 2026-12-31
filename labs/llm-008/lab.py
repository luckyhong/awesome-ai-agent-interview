"""Lab: KV Cache 显存账 —— 并发上限是算出来的，不是调出来的。

零依赖，python3 lab.py 直接跑。配套题目：questions/01-llm-fundamentals/08-kv-cache.md
核心直觉：32 层、32 个 KV 头的模型，8K 上下文光 KV Cache 就吃掉 4GiB/请求。
GQA 减少 KV 头，理想固定 KV 预算的上限变化；不是实际吞吐或并发测量。
"""

GIB = 1024 ** 3


def kv_bytes_per_token(layers: int, kv_heads: int, head_dim: int, bytes_per_elem: int = 2) -> int:
    """每 token 的 KV Cache 字节数。乘 2 是因为 K 和 V 各一份。"""
    if min(layers,kv_heads,head_dim,bytes_per_elem)<=0:
        raise ValueError("positive dimensions required")
    return 2 * layers * kv_heads * head_dim * bytes_per_elem


def kv_gib_per_request(layers: int, kv_heads: int, head_dim: int,
                       seq_len: int, bytes_per_elem: int = 2) -> float:
    if seq_len<=0: raise ValueError("positive sequence required")
    return kv_bytes_per_token(layers, kv_heads, head_dim, bytes_per_elem) * seq_len / GIB


def max_concurrency(kv_budget_gib: float, layers: int, kv_heads: int,
                    head_dim: int, seq_len: int, bytes_per_elem: int = 2) -> int:
    """留给 KV Cache 的显存预算内，最多同时跑多少个请求（向下取整）。"""
    if kv_budget_gib<0: raise ValueError("nonnegative budget required")
    per_req = kv_gib_per_request(layers, kv_heads, head_dim, seq_len, bytes_per_elem)
    return int(kv_budget_gib // per_req)


if __name__ == "__main__":
    layers, head_dim, seq = 32, 128, 8192
    print(f"模型 {layers} 层、头维度 {head_dim}、上下文 {seq}、fp16：")
    for name, heads in (("MHA（32 KV头）", 32), ("GQA（8 KV头）", 8), ("MQA（1 KV头）", 1)):
        per_tok_kb = kv_bytes_per_token(layers, heads, head_dim) // 1024
        per_req = kv_gib_per_request(layers, heads, head_dim, seq)
        conc = max_concurrency(60, layers, heads, head_dim, seq)
        print(f"  {name:<14} {per_tok_kb:>4}KiB/token  {per_req:5.2f}GiB/请求  60GiB预算并发 {conc}")
    print()
    print("上下文翻倍到 16K，GQA 并发从",
          max_concurrency(60, layers, 8, head_dim, 8192), "掉到",
          max_concurrency(60, layers, 8, head_dim, 16384),
          "——长上下文和并发在抢同一块显存")
    print("KV 量化到 int8（1字节），GQA 8K 并发回到",
          max_concurrency(60, layers, 8, head_dim, 8192, bytes_per_elem=1))
