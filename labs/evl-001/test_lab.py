"""Lab 自检：CI 里跑的就是这个文件。python3 -m pytest test_lab.py 或直接 python3 test_lab.py"""
from lab import pass_at_k, pass_pow_k, required_p_for_reliability, judge_agreement, ci_gate


def test_pass_at_k():
    assert abs(pass_at_k(0.8, 5) - 0.99968) < 1e-4
    assert pass_at_k(0.0, 5) == 0.0
    assert pass_at_k(1.0, 5) == 1.0


def test_pass_pow_k():
    assert abs(pass_pow_k(0.8, 5) - 0.32768) < 1e-4


def test_required_p():
    p = required_p_for_reliability(0.9, 10)
    assert abs(pass_pow_k(p, 10) - 0.9) < 1e-9
    assert p > 0.98  # 连续可靠对单次成功率的要求远超直觉


def test_judge():
    m = judge_agreement(tp=70, fp=30, fn=0, tn=0)
    assert m["accuracy"] == 0.70
    assert m["precision"] < 0.75  # 全判通过的 judge 精确率暴露问题


def test_ci_gate():
    assert ci_gate([0.81, 0.83, 0.80], 0.82) is True
    assert ci_gate([0.70, 0.72, 0.71], 0.82) is False


def test_missing_samples_and_critical_failure():
    assert ci_gate([], 0.82) is False
    assert ci_gate([1, 1, 1, 1, 0], 0.8, critical_failures=1) is False
    assert ci_gate([1, 1, 1, 1, 0], 0.8, critical_failures=0) is True


def test_invalid_inputs_and_undefined_metrics():
    for fn, args in [(pass_at_k, (0.8, 0)), (pass_pow_k, (1.1, 5)),
                     (judge_agreement, (0, 0, 0, 0)), (ci_gate, ([float("nan")], 0.8))]:
        try:
            fn(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    assert judge_agreement(0, 0, 1, 1)["precision"] is None
    assert judge_agreement(0, 1, 0, 1)["recall"] is None


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
