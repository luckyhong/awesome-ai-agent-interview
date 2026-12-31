from lab import Cohort,costs,example
def near(a,b):
    assert abs(a-b)<1e-8
def test_base():
    near(costs([Cohort(100000,2000,500,10,30)])[2],3500)
def test_route():
    near(costs(example())[2],1295)
def test_input_only_cache():
    x=costs(example(.6))
    near(x[0],340.4);near(x[1],555);near(x[2],895.4)
def test_same_hit_ratio_diff_distribution():
    x=costs([Cohort(30000,2000,500,10,30,0),Cohort(70000,2000,500,1,3,6/7)])
    near(x[2],1187)
    assert x[2]!=costs(example(.6))[2]
def test_bad_ratio():
    try: costs(example(2))
    except ValueError: return
    raise AssertionError("invalid ratio")

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
