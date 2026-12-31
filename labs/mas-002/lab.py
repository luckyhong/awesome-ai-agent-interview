"""Illustrative critical-path model, not actual concurrent execution."""
def times(durations, join, overhead):
    if not durations or min(*durations, join, overhead) < 0:
        raise ValueError("durations must be nonempty and nonnegative")
    return sum(durations)+join, max(durations)+join+overhead

def conflicting():
    first, second = ["catalog"], ["progress"]
    result = first
    result = second  # deliberately naive lost update
    return result

def merge(parts):
    if len(parts) != len({key for key, _ in parts}):
        raise ValueError("duplicate owner")
    return {k:v for k,v in parts}

if __name__ == "__main__":
    print("serial, parallel:", times([2,3],1,0))
    print("with overhead:", times([2,3],1,2))
    print("lost:", conflicting())
    print("independent:",merge([("catalog","A"),("progress","B")]))
