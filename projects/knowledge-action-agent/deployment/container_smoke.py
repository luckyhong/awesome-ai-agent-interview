"""Actual local Docker Compose acceptance. Operates only on a fresh project/volume."""
import json
import re
import subprocess
import time
import uuid
from pathlib import Path
import sys
import httpx


def smoke(workspace):
    project="academy-ci-"+uuid.uuid4().hex[:12]
    def compose(*args):
        return subprocess.run(["docker","compose","-p",project,*args],cwd=workspace,
                              check=True,capture_output=True,text=True,timeout=300).stdout
    def tokens():
        log=compose("logs","--no-color","--no-log-prefix","api")
        alice=re.findall(r"Alice demo token: ([A-Za-z0-9_-]+)",log)
        bob=re.findall(r"Bob demo token: ([A-Za-z0-9_-]+)",log)
        if not alice or not bob:
            raise RuntimeError("demo service did not emit synthetic tokens")
        return alice[-1],bob[-1]
    def ready():
        deadline=time.monotonic()+60
        while time.monotonic()<deadline:
            try:
                if client.get("/").status_code==200:
                    a,b=tokens()
                    if client.get("/api/session",headers={"Authorization":"Bearer "+a}).status_code==200:
                        return a,b
            except (httpx.HTTPError,RuntimeError):
                pass
            time.sleep(.5)
        raise RuntimeError("service readiness timed out")
    def check(condition, label):
        if not condition:
            raise RuntimeError(label)
    try:
        compose("up","-d","--build","--wait")
        with httpx.Client(base_url="http://127.0.0.1:8765",timeout=5,trust_env=False) as client:
            a,b=ready()
            client.headers["Authorization"]="Bearer "+a
            check(client.post("/api/eligibility",json={"course":"A"}).json()["eligible"] is False,"eligibility")
            p=client.post("/api/preview",json={"course":"A","task":"container"}).json()
            f={"course":"A","task":"container","digest":p["digest"]}
            check(client.post("/api/decision",json={**f,"decision":"approve"}).status_code==200,"decision")
            check(client.post("/api/jobs",json=f).status_code==202,"queue")
            deadline=time.monotonic()+30
            while time.monotonic()<deadline:
                if client.get("/api/jobs/container").json()["state"]=="succeeded":
                    break
                time.sleep(.2)
            else:
                raise RuntimeError("worker did not finish")
            before=client.post("/api/receipt",json=f).json()
            check(before.get("status")=="committed","receipt")
            compose("restart","api","worker")
            new_a,new_b=ready()
            check(new_a!=a and new_b!=b,"new synthetic tokens")
            check(client.get("/api/session").status_code==401,"old token rejected")
            client.headers["Authorization"]="Bearer "+new_a
            check(client.post("/api/receipt",json=f).json()==before,"receipt persisted")
            check(client.post("/api/jobs",json=f).json()["state"]=="succeeded","replay")
            check(client.get("/api/jobs/container",headers={"Authorization":"Bearer "+new_b}).status_code==404,"scope")
            # Restart alone reuses containers. Replace both to prove the named
            # volume, not the original writable container layer, holds the receipt.
            old_ids = {service: compose("ps","-q",service).strip()
                       for service in ("api","worker")}
            check(all(old_ids.values()),"container IDs before recreation")
            compose("up","-d","--force-recreate","--wait")
            new_ids = {service: compose("ps","-q",service).strip()
                       for service in ("api","worker")}
            check(all(new_ids[s] and new_ids[s]!=old_ids[s] for s in old_ids),
                  "both containers replaced")
            fresh_a,fresh_b=ready()
            check(fresh_a!=new_a and fresh_b!=new_b,"recreated synthetic tokens")
            check(client.get("/api/session").status_code==401,"restart token rejected")
            client.headers["Authorization"]="Bearer "+fresh_a
            check(client.post("/api/receipt",json=f).json()==before,"receipt after recreation")
            check(client.post("/api/jobs",json=f).json()["state"]=="succeeded","recreation replay")
            check(client.get("/api/jobs/container",headers={"Authorization":"Bearer "+fresh_b}).status_code==404,
                  "recreation scope")

        counts=compose("exec","-T","api","python","-c",
                       "from academy_agent.storage import Store; s=Store('/data/academy.sqlite3'); print(s.counts()); s.db.close()")
        check(counts.strip()=="(1, 1, 1)","duplicate or absent write")
        print(json.dumps({"mode":"actual_compose","receipt_persisted":True,"both_containers_recreated":True,"rows":[1,1,1]}))
    except Exception:
        # Keep useful diagnostic output without printing even synthetic bearer values.
        try:
            print(compose("ps"),file=sys.stderr)
            log=compose("logs","--no-color","--no-log-prefix")
            log=re.sub(r"(?m)(Alice|Bob) demo token: [^\r\n]+",r"\1 demo token: [redacted]",log)
            print(log[-4000:],file=sys.stderr)
        except Exception:
            pass
        raise
    finally:
        # This randomly named test project is disposable; never remove learner volumes.
        compose("down","-v","--remove-orphans")


if __name__=="__main__":
    smoke(Path(sys.argv[1]).resolve())
