from lab import TaskService
def test_repeat():
    s=TaskService(); a=s.create("alice","k",{"course":"A"})
    assert a==s.create("alice","k",{"course":"A"})
    assert len(s.tasks)==1 and a["status"]==202
def test_changed_payload():
    s=TaskService(); s.create("alice","k",{"course":"A"})
    assert s.create("alice","k",{"course":"B"})["status"]==422
    assert len(s.tasks)==1
def test_scope():
    s=TaskService(); a=s.create("alice","k",{})
    b=s.create("bob","k",{})
    assert a["task"]["task_id"]!=b["task"]["task_id"]
    assert len(s.tasks)==2
def test_invalid_and_denied():
    s=TaskService()
    assert s.create("alice","",{})["status"]==400
    assert s.create("guest","k",{})["status"]==403
    assert not s.tasks
def test_receipt_copy():
    s=TaskService(); r=s.create("alice","k",{});r["task"]["status"]="done"
    assert s.create("alice","k",{})["task"]["status"]=="queued"

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"✓ {name}")
    print("全部自检通过")
