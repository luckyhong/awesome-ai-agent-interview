from lab import weight_bytes, kv_bytes


def test_rounded_weight_bytes():
    assert weight_bytes(3_000_000_000, 4) == 1_500_000_000
    assert weight_bytes(3, 4) == 2


def test_kv_doubles_for_context_or_batch():
    base = kv_bytes(24, 8, 128, 2048, 2)
    assert base == 192 * 2**20
    assert kv_bytes(24, 8, 128, 4096, 2) == 2 * base
    assert kv_bytes(24, 8, 128, 2048, 2, 2) == 2 * base


def test_gqa_heads():
    assert kv_bytes(24, 32, 128, 2048, 2) == 4 * kv_bytes(24, 8, 128, 2048, 2)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
