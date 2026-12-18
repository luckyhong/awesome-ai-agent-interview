"""Lab 自检：python3 test_lab.py"""
from lab import OrderService


def test_same_key_only_creates_once():
    svc = OrderService()
    r1 = svc.create_order("k1", {"item": "咖啡", "amount": 18})
    r2 = svc.create_order("k1", {"item": "咖啡", "amount": 18})
    r3 = svc.create_order("k1", {"item": "咖啡", "amount": 18})
    assert len(svc.orders) == 1
    assert r1["order"]["order_id"] == r2["order"]["order_id"] == r3["order"]["order_id"]
    assert r2.get("replayed") is True


def test_same_key_different_params_rejected():
    svc = OrderService()
    svc.create_order("k1", {"item": "咖啡", "amount": 18})
    r = svc.create_order("k1", {"item": "茶", "amount": 12})
    assert r["status"] == 422
    assert len(svc.orders) == 1


def test_new_key_new_order():
    svc = OrderService()
    svc.create_order("k1", {"item": "咖啡", "amount": 18})
    svc.create_order("k2", {"item": "咖啡", "amount": 18})
    assert len(svc.orders) == 2


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print(f"✓ {name}")
    print("全部自检通过")
