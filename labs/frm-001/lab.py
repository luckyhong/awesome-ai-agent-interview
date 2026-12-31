"""Minimal graph + idempotent external-effect model, not LangGraph."""
def run(need_tool):
    visits=[]
    node="decide"
    for _ in range(5):
        visits.append(node)
        if node=="decide":
            node="tool" if need_tool else "done"
        elif node=="tool":
            need_tool=False
            node="decide"
        elif node=="done":
            return visits
    raise RuntimeError("budget exceeded")

class Service:
    def __init__(self):
        self.effects={}
    def save(self, op, payload):
        if op in self.effects and self.effects[op]!=payload:
            return "conflict"
        self.effects[op]=payload
        return "saved"

def resume(checkpoint, service, crash=False):
    # Operation identity is in the already durable checkpoint in this fixture.
    if checkpoint["done"]:
        return "done"
    if service.save(checkpoint["op"],checkpoint["payload"])!="saved":
        return "conflict"
    if crash:
        return "crashed"
    checkpoint["done"]=True
    return "done"

if __name__=="__main__":
    print(run(True),run(False))
    s=Service(); cp={"op":"report-a","payload":"preview","done":False}
    print(resume(cp,s,True), resume(cp,s), len(s.effects))
