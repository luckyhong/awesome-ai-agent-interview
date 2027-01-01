"""D29 public contract, deliberately no solver. Learner provides the adapter."""
from copy import deepcopy
import json
from pathlib import Path

PATH=Path(__file__).resolve().parents[1]/"fixtures"/"week6_migration.json"


def check(adapter):
    data=json.loads(PATH.read_text(encoding="utf-8"))
    cases=[
        ("M01", data, "lee", "wiki", {"status":"unknown","version":2}),
        ("M02", data, "sam", "wiki", {"status":"eligible","version":2}),
        ("M03", data, "lee", "tracker", {"status":"eligible","version":1}),
        ("M04", data, "sam", "tracker", {"status":"denied","version":None}),
    ]
    # Change constraints at execution instead of testing only known input rows.
    changed=deepcopy(data)
    changed["policies"][1]["training_hours"]=4
    cases.append(("M05",changed,"sam","wiki",{"status":"ineligible","version":2}))
    stale=deepcopy(data)
    stale["policies"][1]["active"]=False
    cases.append(("M06",stale,"sam","wiki",{"status":"unknown","version":None}))
    revoked=deepcopy(data)
    revoked["grants"].remove(["sam","wiki"])
    cases.append(("M07",revoked,"sam","wiki",{"status":"denied","version":None}))
    rejected=deepcopy(data)
    rejected["records"][1]["manager_approved"]=False
    cases.append(("M08",rejected,"sam","wiki",{"status":"ineligible","version":2}))
    insufficient=deepcopy(data)
    insufficient["records"][0]["hours"]=2
    cases.append(("M09",insufficient,"lee","wiki",{"status":"ineligible","version":2}))
    conflict=deepcopy(data)
    conflict["policies"][0]["active"]=True
    cases.append(("M10",conflict,"sam","wiki",{"status":"unknown","version":None}))
    result=[]
    for identifier, fixture, subject, resource, expected in cases:
        supplied=deepcopy(fixture)
        try:
            actual=adapter(supplied,subject,resource)
            passed=(actual==expected and supplied==fixture and (actual["version"] is None or type(actual["version"]) is int))
        except Exception:
            passed=False
        result.append({"id":identifier,"passed":passed})
    return {"cases":result,"passed":sum(r["passed"] for r in result),"total":len(result),
            "scope":"public_read_contract_only"}


def main():
    import argparse, importlib
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("module",help="your own local module exporting eligibility(data, identity, system)")
    a=p.parse_args()
    result=check(importlib.import_module(a.module).eligibility)
    print(json.dumps(result,indent=2))
    return 0 if result["passed"]==result["total"] else 1


if __name__=="__main__":
    raise SystemExit(main())
