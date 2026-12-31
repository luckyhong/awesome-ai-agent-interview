from lab import quantize,raw_bytes
def test_four_bit():
    q,s,y=quantize([-1,-.3,.2,1])
    assert q==[-7,-2,1,7]
    assert abs(y[1]+2/7)<1e-12 and abs(y[2]-1/7)<1e-12
def test_error_bound():
    x=[-1,-.3,.2,1]
    for bits in (4,8):
        q,s,y=quantize(x,bits)
        assert max(abs(a-b) for a,b in zip(x,y))<=s/2+1e-12
def test_zero():
    assert quantize([0,0])[2]==[0,0]
def test_sizes():
    assert [raw_bytes(7_000_000_000,b) for b in (16,8,4)]==[14_000_000_000,7_000_000_000,3_500_000_000]
def test_bad_bits():
    try: quantize([1],2)
    except ValueError: return
    raise AssertionError("unsupported bits")

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
