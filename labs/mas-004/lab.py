"""Deterministic version and deduplication model; no networking."""
class State:
    def __init__(self, owner):
        self.owner = owner
        self.version = 0
        self.data = {}
        self.receipts = {}
    def apply(self, principal, expected, task_id, patch):
        if principal != self.owner:
            return "denied"
        if task_id in self.receipts:
            return "duplicate" if self.receipts[task_id] == patch else "conflict"
        if expected != self.version:
            return "stale"
        self.data.update(patch)
        self.receipts[task_id] = dict(patch)
        self.version += 1
        return "applied"

if __name__ == "__main__":
    s = State("alice")
    for principal, v, task, patch in [
        ("alice",0,"catalog",{"catalog":"A"}),
        ("alice",0,"progress",{"progress":"B"}),
        ("alice",1,"progress",{"progress":"B"}),
        ("alice",1,"progress",{"progress":"B"}),
        ("bob",2,"x",{"other":"C"})]:
        print(s.apply(principal,v,task,patch),s.version)
    print(s.data)
