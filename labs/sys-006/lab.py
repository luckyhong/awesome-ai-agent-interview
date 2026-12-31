"""Fictional browser page. No real desktop, credentials or payment."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Approval:
    principal:str
    resource:str
    revision:int
    expires:int
class Console:
    def __init__(self):
        self.principal="alice";self.domain="course.test"
        self.resource="report-a";self.revision=1;self.receipts=set()
    def act(self,proposal,approval=None,now=0):
        if self.domain!="course.test":
            return "denied_domain"
        action=proposal.get("action")
        if action=="preview":
            return "preview"
        if action!="save":
            return "unknown"
        if (approval is None or approval.principal!=self.principal or
            approval.resource!=self.resource or approval.revision!=self.revision or
            approval.expires<=now or proposal.get("resource")!=self.resource or
            proposal.get("revision")!=self.revision):
            return "denied"
        op=(self.principal,self.resource,self.revision)
        if op in self.receipts:
            return "receipt"
        self.receipts.add(op)
        return "saved"
if __name__=="__main__":
    c=Console();p={"action":"save","resource":"report-a","revision":1,"confirmed":True}
    print(c.act(p),len(c.receipts))
    a=Approval("alice","report-a",1,10)
    print(c.act(p,a),c.act(p,a),len(c.receipts))
