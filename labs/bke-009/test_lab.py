"""Lab 自检。python3 test_lab.py"""
from lab import StreamAssembler


def test_partial_json_does_not_execute():
    stream = StreamAssembler()
    assert stream.feed("1", '{"order_id":') == "还没收齐，不执行"
    assert stream.executed == []


def test_complete_json_executes_once():
    stream = StreamAssembler()
    stream.feed("1", '{"order_id":')
    assert stream.feed("1", '"A-9"}', done=True) == "执行 A-9"
    assert stream.executed == ["A-9"]


def test_reconnect_skips_duplicate_event():
    stream = StreamAssembler()
    stream.feed("1", '{"order_id":"A-9"}', done=True)
    assert stream.feed("1", '{"order_id":"A-9"}', done=True) == "重复事件，跳过"
    assert stream.executed == ["A-9"]


def test_broken_json_does_not_execute():
    stream = StreamAssembler()
    assert stream.feed("2", '{"order_id":', done=True) == "JSON 不完整，不执行"
    assert stream.executed == []


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
