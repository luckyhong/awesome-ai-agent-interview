"""Memory arithmetic, not an on-device benchmark. Bytes use integer units."""


def positive(*values):
    if any(type(v) is not int or v <= 0 for v in values):
        raise ValueError("positive integer dimensions required")


def weight_bytes(parameters, bits):
    positive(parameters, bits)
    return (parameters * bits + 7) // 8


def kv_bytes(layers, kv_heads, head_dim, tokens, bytes_per_value, sequences=1):
    positive(layers, kv_heads, head_dim, tokens, bytes_per_value, sequences)
    return 2 * layers * kv_heads * head_dim * tokens * bytes_per_value * sequences


if __name__ == "__main__":
    print("raw weights GB", weight_bytes(3_000_000_000, 4) / 1e9)
    print("KV MiB", kv_bytes(24, 8, 128, 2048, 2) / 2**20)
