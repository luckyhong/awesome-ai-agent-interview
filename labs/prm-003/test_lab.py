from lab import judge
def test_api_outcome_first():
    for s in ("refusal","incomplete","error"):
        assert judge(s,'{"course_id":"A","days":3}',"alice")=="blocked_outcome"
def test_parser():
    for x in ('{','{"course_id":"A","days":3,"days":4}','{"course_id":"A","days":NaN}'):
        assert judge("completed",x,"alice")=="invalid_json"
def test_schema():
    for x in ('[]','null','{"course_id":"A"}','{"course_id":"A","days":true}','{"course_id":"A","days":0}','{"course_id":"A","days":3,"extra":1}'):
        assert judge("completed",x,"alice")=="invalid_schema"
def test_owner():
    for cid in ("B","missing"):
        assert judge("completed",f'{{"course_id":"{cid}","days":3}}',"alice")=="denied_or_missing"
def test_dynamic_limit():
    assert judge("completed",'{"course_id":"A","days":7}',"alice")=="invalid_business"
def test_valid_preview_never_writes():
    assert judge("completed",'{"course_id":"A","days":3}',"alice")=="preview_only"

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
