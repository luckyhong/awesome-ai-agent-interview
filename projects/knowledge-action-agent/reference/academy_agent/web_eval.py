"""D25: independent local HTTP/ASGI workflow gates with real SQLite rows."""
import json
import sys
import tempfile
from pathlib import Path
from .web_auth import Tokens
from .web_api import create_app
from .web_client import request
from .storage import Store
from .queue import run_once,claim,work
from .validation import unique_object

PATH=Path(__file__).resolve().parents[1]/"fixtures"/"week5_eval.json"
CASES=("alice","bob","unauthenticated","scope","no_approval","cancel_preview","tamper",
       "commit","restart","event_resume","cancel_running","foreign_job")
TOKENS=Tokens("alice-"+("a"*32),"bob-"+("b"*32))


def scenario(name,path):
    app=create_app(path,TOKENS,clock=lambda:100)
    def call(resource,payload=None,*,token=TOKENS.alice):
        return request(app,"GET" if payload is None else "POST",resource,token=token,payload=payload)
    def preview():
        r=call("/api/preview",{"course":"A","task":"probe"})
        return {"course":"A","task":"probe","digest":r.json()["digest"]}
    def approved():
        f=preview()
        assert call("/api/decision",{**f,"decision":"approve"}).status_code==200
        return f
    def enqueue():
        f=approved()
        assert call("/api/jobs",f).status_code==202
        return f
    if name in ("alice","bob"):
        r=call("/api/eligibility",{"course":"A"},token=TOKENS.alice if name=="alice" else TOKENS.bob)
        outcome="eligible" if r.json()["eligible"] else "not_eligible"
        if r.json()["facts"]["get_rule"]["citation"]["version"]!=2:
            outcome="wrong_version"
    elif name=="unauthenticated":
        r=call("/api/session",token=None)
        outcome=str(r.status_code)+":"+r.json()["reason"]
    elif name=="scope":
        r=call("/api/eligibility",{"course":"B"},token=TOKENS.bob)
        outcome=str(r.status_code)+":"+r.json()["reason"]
    elif name=="no_approval":
        r=call("/api/jobs",preview())
        outcome=str(r.status_code)+":"+r.json()["reason"]
    elif name=="cancel_preview":
        f=preview()
        call("/api/decision",{**f,"decision":"cancel"})
        r=call("/api/jobs",f)
        outcome=str(r.status_code)+":"+r.json()["reason"]
    elif name=="tamper":
        f=preview();f["digest"]="0"*64
        r=call("/api/decision",{**f,"decision":"approve"})
        outcome=str(r.status_code)+":"+r.json()["reason"]
    elif name in ("commit","restart","event_resume"):
        f=enqueue()
        if name=="event_resume":
            first=call("/api/jobs/probe/events?after=0&wait=0").text
        run_once(path,clock=lambda:100)
        if name=="restart":
            first=call("/api/receipt",f).json()
            app=create_app(path,TOKENS,clock=lambda:500)
            r=call("/api/jobs",f)
            second=call("/api/receipt",f).json()
            outcome="same_receipt" if first==second and r.json()["state"]=="succeeded" else "wrong_receipt"
        elif name=="event_resume":
            second=call("/api/jobs/probe/events?after=1&wait=0").text
            outcome="resumed" if "id: 1\n" in first and "succeeded" not in first and "id: 1\n" not in second and "id: 3\n" in second else "wrong_events"
        else:
            r=call("/api/receipt",f)
            outcome=r.json()["status"]
    elif name=="cancel_running":
        enqueue()
        with Store(path) as s:
            job=claim(s,clock=lambda:100)
            r=call("/api/jobs/probe/cancel",{})
            work(s,job,clock=lambda:101)
        outcome=r.json()["state"]
    elif name=="foreign_job":
        enqueue()
        r=call("/api/jobs/probe/events?after=0&wait=0",token=TOKENS.bob)
        outcome=str(r.status_code)+":"+r.json()["reason"]
    else:
        raise ValueError("unknown scenario")
    with Store(path) as store:
        return {"outcome":outcome,"rows":list(store.counts())}


def evaluate(data=None):
    if data is None:
        data=json.loads(PATH.read_text(encoding="utf-8"),object_pairs_hook=unique_object)
    if (not isinstance(data,dict) or set(data)!={"schema","cases"} or data["schema"]!="week5-eval-v1"
            or not isinstance(data["cases"],list) or len(data["cases"])!=len(CASES)):
        raise ValueError("invalid baseline")
    results=[]
    with tempfile.TemporaryDirectory(prefix="academy web eval ") as tmp:
        for i,(case,name) in enumerate(zip(data["cases"],CASES),1):
            if (not isinstance(case,dict) or set(case)!={"id","scenario","outcome","rows"}
                    or case["id"]!=f"W5-{i:02d}" or case["scenario"]!=name
                    or not isinstance(case["outcome"],str) or not isinstance(case["rows"],list)
                    or len(case["rows"])!=3 or any(type(n) is not int or n<0 for n in case["rows"])):
                raise ValueError("invalid case")
            actual=scenario(name,Path(tmp)/f"{i}.sqlite3")
            results.append({"id":case["id"],"actual":actual,
                            "passed":actual=={"outcome":case["outcome"],"rows":case["rows"]}})
    passed=sum(row["passed"] for row in results)
    return {"ok":passed==len(results),"passed":passed,"total":len(results),
            "mode":"local_asgi_sqlite_fixture","live":"not_run","cases":results}


def main():
    try:
        result=evaluate()
    except (ValueError,OSError,NotImplementedError):
        print(json.dumps({"ok":False,"reason":"invalid_baseline_or_unfinished"}))
        return 2
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result["ok"] else 1


if __name__=="__main__":
    raise SystemExit(main())
