from lab import attend
import math
def test_manual_value():
    w,y=attend([1,0],[[1,0],[0,1]],[[2,0],[0,4]],[True,True])
    a=math.exp(1/math.sqrt(2))/(1+math.exp(1/math.sqrt(2)))
    assert abs(w[0]-a)<1e-10 and abs(sum(w)-1)<1e-10
    assert abs(y[0]-2*a)<1e-10 and abs(y[1]-4*(1-a))<1e-10
def test_mask_disallows_future():
    assert attend([1,0],[[1,0],[0,1]],[[2,0],[0,4]],[True,False])==([1.0,0.0],[2.0,0.0])
def test_all_masked_rejected():
    try: attend([1],[[1]],[[2]],[False])
    except ValueError: return
    raise AssertionError("all masked")
def test_invalid_shape():
    try: attend([1,2],[[1]],[[2]],[True])
    except ValueError: return
    raise AssertionError("shape accepted")

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
