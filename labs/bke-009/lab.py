"""Lab: 半截 JSON 不执行，重连后同一事件不执行第二次。

零依赖，python3 lab.py 直接跑。
配套题目：questions/17-backend-foundations/09-websocket-and-streaming.md

先猜：参数只到了一半时，工具会不会被调用？猜完再跑。
"""
import json


class StreamAssembler:
    def __init__(self):
        self.buffer = ""
        self.seen_ids = set()
        self.executed = []

    def feed(self, event_id, chunk, done=False):
        """喂一段增量。done=True 表示这条工具调用的参数已经结束。"""
        if event_id in self.seen_ids:
            return "重复事件，跳过"
        self.buffer += chunk
        if not done:
            return "还没收齐，不执行"
        try:
            args = json.loads(self.buffer)
        except json.JSONDecodeError:
            self.buffer = ""
            return "JSON 不完整，不执行"
        if "order_id" not in args:
            self.buffer = ""
            return "缺字段，不执行"
        self.seen_ids.add(event_id)
        self.executed.append(args["order_id"])
        self.buffer = ""
        return "执行 " + args["order_id"]


def demo():
    stream = StreamAssembler()
    print(stream.feed("1", '{"order_id":'))
    print(stream.feed("1", '"A-9"}', done=True))
    print(stream.feed("1", '"A-9"}', done=True))
    broken = StreamAssembler()
    print(broken.feed("2", '{"order_id":', done=True))


if __name__ == "__main__":
    demo()
