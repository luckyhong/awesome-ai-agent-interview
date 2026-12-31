"""Single-process fictional task creation. Not durable or an HTTP server."""
import hashlib
import json
import copy

class TaskService:
    def __init__(self):
        self.tasks = []
        self.seen = {}
    def create(self, principal, key, params):
        if principal not in {"alice","bob"}:
            return {"status":403}
        if not isinstance(key,str) or not key or not isinstance(params,dict):
            return {"status":400}
        fingerprint=hashlib.sha256(json.dumps(params,sort_keys=True).encode()).hexdigest()
        scoped=(principal,"create",key)
        if scoped in self.seen:
            old,saved=self.seen[scoped]
            return copy.deepcopy(saved) if old==fingerprint else {"status":422,"code":"KEY_REUSED"}
        task={"task_id":len(self.tasks)+1,"status":"queued","principal":principal}
        self.tasks.append(task)
        result={"status":202,"task":task}
        self.seen[scoped]=(fingerprint,copy.deepcopy(result))
        return copy.deepcopy(result)
if __name__=="__main__":
    s=TaskService()
    for user,key,p in [("alice","k",{"course":"A"}),("alice","k",{"course":"A"}),("alice","k",{"course":"B"}),("bob","k",{"course":"A"})]:
        print(s.create(user,key,p))
    print("task count",len(s.tasks))
