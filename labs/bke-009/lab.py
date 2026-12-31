"""Per-call delta assembly; no real model, SSE transport or write action."""
import json

def unique_object(pairs):
    result = {}
    for key,value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key]=value
    return result

class Assembler:
    def __init__(self):
        self.buffers={}
        self.seen={}
        self.finished=set()
        self.ready=[]
    def feed(self, event_id, call_id, chunk, done=False):
        if (not isinstance(event_id,str) or not event_id or not isinstance(call_id,str)
                or not call_id or not isinstance(chunk,str) or type(done) is not bool):
            return "invalid"
        signature=(call_id,chunk,done)
        if event_id in self.seen:
            return "duplicate" if self.seen[event_id]==signature else "conflict"
        self.seen[event_id]=signature
        if call_id in self.finished:
            return "closed"
        self.buffers[call_id]=self.buffers.get(call_id,"")+chunk
        if not done:
            return "partial"
        self.finished.add(call_id)
        buf=self.buffers.pop(call_id)
        try:
            args=json.loads(buf,object_pairs_hook=unique_object)
        except (ValueError,TypeError):
            return "invalid"
        if not isinstance(args,dict) or set(args)!={"course_id"} or not isinstance(args.get("course_id"),str) or not args["course_id"]:
            return "invalid"
        self.ready.append((call_id,args["course_id"]))
        return "ready_for_authorization"
if __name__=="__main__":
    a=Assembler()
    for evt in [("1","a",'{"course_id":',False),("2","b",'{"course_id":"B"}',True),("3","a",'"A"}',True),("3","a",'"A"}',True)]:
        print(a.feed(*evt))
    print(a.ready)
