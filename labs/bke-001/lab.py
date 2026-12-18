"""Lab: 幂等键去重——同一个键发三次，只下单一次。

零依赖，python3 lab.py 直接跑。配套题目见
questions/17-backend-foundations/01-http-and-api-design.md。
"""
import hashlib
import json


class OrderService:
    """带幂等键的下单接口，模拟服务端行为。"""

    def __init__(self):
        self.orders = []          # 真正创建的订单
        self.seen = {}            # 幂等键 -> (参数指纹, 存好的响应)

    def create_order(self, idempotency_key: str, params: dict) -> dict:
        fingerprint = hashlib.sha256(
            json.dumps(params, sort_keys=True).encode()
        ).hexdigest()
        if idempotency_key in self.seen:
            old_fingerprint, saved = self.seen[idempotency_key]
            if old_fingerprint != fingerprint:
                # 同一个键配了不同参数：多半是调用方把键用错了，拒绝
                return {"status": 422, "code": "IDEMPOTENCY_KEY_REUSED"}
            # 重试命中：返回第一次的结果，不再执行
            return {**saved, "replayed": True}
        order = {"order_id": f"ord_{len(self.orders) + 1}", **params}
        self.orders.append(order)
        response = {"status": 201, "order": order}
        self.seen[idempotency_key] = (fingerprint, response)
        return response


if __name__ == "__main__":
    svc = OrderService()
    print("先猜：一共发 5 次请求，真正创建几单？\n")
    print("1) 首次下单        ", svc.create_order("k1", {"item": "咖啡", "amount": 18}))
    print("2) 超时后同键重试  ", svc.create_order("k1", {"item": "咖啡", "amount": 18}))
    print("3) 再重试一次      ", svc.create_order("k1", {"item": "咖啡", "amount": 18}))
    print("4) 同键换参数      ", svc.create_order("k1", {"item": "茶", "amount": 12}))
    print("5) 新的一单换新键  ", svc.create_order("k2", {"item": "咖啡", "amount": 18}))
    print(f"\n真正创建的订单数：{len(svc.orders)}（请求发了 5 次）")
