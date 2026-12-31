"""Offline outbox pattern: duplicate delivery is deliberately injected."""
class Demo:
    def __init__(self):
        self.tasks={}
        self.outbox={}
        self.messages=[]
        self.receipts=set()
    def create(self,task,fail=False):
        # A simulation of an atomic database commit, not an actual transaction.
        if fail or task in self.tasks:
            return False
        self.tasks[task]="queued"; self.outbox[task]=False
        return True
    def publish(self,task,crash=False):
        if self.outbox.get(task) is not False:
            return False
        self.messages.append(task)
        if not crash:
            self.outbox[task]=True
        return True
    def consume(self,task):
        if task not in self.tasks:
            return "unknown"
        if task in self.receipts:
            return "duplicate"
        self.receipts.add(task); self.tasks[task]="done"
        return "done"
if __name__=="__main__":
    d=Demo();d.create("A")
    d.publish("A",True);d.publish("A")
    print(d.messages,[d.consume(m) for m in d.messages],len(d.receipts))
