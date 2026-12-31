"""Lab 自检：CI 里跑的就是这个文件。python3 test_lab.py"""
from lab import simulate, BUDGET


def test_none_overflows():
    r = simulate("none")
    assert r["overflow_at"] == 31          # 25K + 3.4K×31 > 128K
    assert r["peak"] == 25_000 + 3_400 * 40


def test_sliding():
    r = simulate("sliding")
    assert r["overflow_at"] is None
    assert r["peak"] == 25_000 + 8 * 3_400  # 稳态 52.2K
    assert r["raw_steps"] == 8              # 代价：早期原文全丢


def test_compaction():
    r = simulate("compaction")
    assert r["overflow_at"] is None
    assert r["peak"] <= BUDGET
    assert r["raw_steps"] < 40              # 压缩过，原文不全


def test_externalize():
    r = simulate("externalize")
    assert r["overflow_at"] is None
    assert r["peak"] == 25_000 + 40 * 550   # 47K
    assert r["raw_steps"] == 40
    assert r["tool_raw_external"] == 40 and r["tool_raw_in_context"] == 0


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
