"""Lab 自检：CI 里跑的就是这个文件。python3 test_lab.py"""
from lab import kv_bytes_per_token, kv_gib_per_request, max_concurrency


def test_per_token():
    # 2(K和V) × 32层 × 32头 × 128维 × 2字节 = 512KB
    assert kv_bytes_per_token(32, 32, 128) == 512 * 1024
    assert kv_bytes_per_token(32, 8, 128) == 128 * 1024


def test_per_request():
    assert kv_gib_per_request(32, 32, 128, 8192) == 4.0
    assert kv_gib_per_request(32, 8, 128, 8192) == 1.0


def test_concurrency():
    assert max_concurrency(60, 32, 32, 128, 8192) == 15
    assert max_concurrency(60, 32, 8, 128, 8192) == 60   # GQA 并发翻 4 倍
    assert max_concurrency(60, 32, 8, 128, 16384) == 30  # 上下文翻倍，并发腰斩


def test_quantized_kv():
    assert max_concurrency(60, 32, 8, 128, 8192, bytes_per_elem=1) == 120


def test_invalid_dimensions():
    try: kv_bytes_per_token(32,0,128)
    except ValueError: pass
    else: raise AssertionError("zero KV heads")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
