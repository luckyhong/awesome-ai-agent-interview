from lab import options,break_even
def test_combination():
    assert options(True,True)==["retrieval","schema_or_prompt"]
def test_behavior_needs_eval():
    assert options(False,False,True,False)==["diagnose_first"]
    assert options(False,False,True,True)==["compare_finetuning"]
def test_break_even():
    assert break_even(2000,.02)==100000
    assert break_even(2000,0) is None and break_even(2000,-1) is None

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
