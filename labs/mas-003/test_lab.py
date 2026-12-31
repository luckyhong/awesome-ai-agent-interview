"""Lab 自检。python3 test_lab.py"""
from lab import run


def test_normal_handoff_keeps_date_and_limit():
    out = run()
    assert out["发布日期"] == "2024-03-01"
    assert "提交审批" in out["决定"]


def test_stale_fact_passes_downstream_unchecked():
    assert run(stale=True)["发布日期"] == "2023-01-01"


def test_summary_dropping_limit_changes_decision():
    out = run(keep_fields=("发布日期",))
    assert "直接下单" in out["决定"]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
