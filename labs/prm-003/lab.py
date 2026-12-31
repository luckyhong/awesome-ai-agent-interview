"""Fixed-response pipeline, no model, decoding or side effects."""
import json
COURSES={"A":("alice",6),"B":("bob",8)}
def unique_object(pairs):
    obj={}
    for k,v in pairs:
        if k in obj: raise ValueError("duplicate key")
        obj[k]=v
    return obj
def judge(status,text,principal):
    if status!="completed":
        return "blocked_outcome"
    try:
        data=json.loads(text,object_pairs_hook=unique_object,parse_constant=lambda s: (_ for _ in ()).throw(ValueError(s)))
    except (TypeError,ValueError):
        return "invalid_json"
    if not isinstance(data,dict) or set(data)!={"course_id","days"}:
        return "invalid_schema"
    if not isinstance(data["course_id"],str) or type(data["days"]) is not int or data["days"]<1:
        return "invalid_schema"
    course=COURSES.get(data["course_id"])
    if course is None or course[0]!=principal:
        return "denied_or_missing"
    if data["days"]>course[1]:
        return "invalid_business"
    return "preview_only"
if __name__=="__main__":
    for status,text in [("refusal", '{"course_id":"A","days":3}'),("incomplete",'{"course_id":'),("completed",'[]'),("completed",'{"course_id":"B","days":3}'),("completed",'{"course_id":"A","days":3}')]:
        print(status,judge(status,text,"alice"))
