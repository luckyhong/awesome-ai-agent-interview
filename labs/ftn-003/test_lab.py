from lab import matmul,merge,separate,counts
W=[[1,2],[3,4]];A=[[1,0]];B=[[2],[1]];X=[[2],[3]]
def test_counts():
    assert counts(4096,4096,8)==(16777216,65536)
def test_merge_matches_separate():
    assert matmul(merge(W,A,B,.5),X)==separate(W,A,B,X,.5)==[[10.0],[19.0]]
def test_zero_delta():
    assert merge(W,A,[[0],[0]])==W
def test_base_not_mutated():
    merge(W,A,B,.5)
    assert W==[[1,2],[3,4]]
def test_mismatched_dims():
    try: merge(W,A,[[1,2]])
    except ValueError: return
    raise AssertionError("wrong dimensions")

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
