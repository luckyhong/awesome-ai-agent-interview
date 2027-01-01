import json
import socket
import threading
import time
import unittest
import httpx
import uvicorn
from academy_agent.web_api import create_app
from academy_agent.web_auth import Tokens
from academy_agent.queue import run_once
from academy_agent.web_eval import evaluate,PATH
from test_d21 import WebCase,TOKENS


class D25Tests(WebCase):
    def test_baseline_and_mutation(self):
        report=evaluate()
        self.assertEqual((report["passed"],report["total"],report["ok"],report["live"]),(12,12,True,"not_run"))
        data=json.loads(PATH.read_text(encoding="utf-8"))
        data["cases"][0]["rows"]=[0,1,0]
        self.assertEqual(evaluate(data)["passed"],11)
        data["cases"].pop()
        with self.assertRaises(ValueError):
            evaluate(data)

    def test_http_socket_reconnect_and_restart(self):
        # Bind an ephemeral local port before starting Uvicorn, avoiding a
        # race with another process choosing the same port. No internet call.
        def start(tokens):
            listener=socket.socket()
            listener.bind(("127.0.0.1",0))
            port=listener.getsockname()[1]
            server=uvicorn.Server(uvicorn.Config(create_app(self.path,tokens,port=port,clock=lambda:100),
                           log_level="error",access_log=False,proxy_headers=False))
            thread=threading.Thread(target=server.run,kwargs={"sockets":[listener]},daemon=True)
            thread.start()
            def stop():
                server.should_exit=True
                thread.join(timeout=15)
                listener.close()
                self.assertFalse(thread.is_alive(),"server did not stop")
            self.addCleanup(stop)
            deadline=time.monotonic()+10
            while not server.started and thread.is_alive() and time.monotonic()<deadline:
                time.sleep(.02)
            self.assertTrue(server.started,"server failed to start")
            return port,stop
        port,stop=start(TOKENS)
        with httpx.Client(base_url=f"http://127.0.0.1:{port}",headers={"Authorization":"Bearer "+TOKENS.alice},
                          timeout=10,trust_env=False) as client:
            self.assertEqual(client.get("/").status_code,200)
            self.assertIs(client.post("/api/eligibility",json={"course":"A"}).json()["eligible"],False)
            p=client.post("/api/preview",json={"course":"A","task":"tcp"}).json()
            f={"course":"A","task":"tcp","digest":p["digest"]}
            self.assertEqual(client.post("/api/decision",json={**f,"decision":"approve"}).status_code,200)
            self.assertEqual(client.post("/api/jobs",json=f).status_code,202)
            # Read one real SSE frame then deliberately close the connection.
            with client.stream("GET","/api/jobs/tcp/events?after=0&wait=2") as response:
                self.assertEqual(response.status_code,200)
                lines=response.iter_lines()
                self.assertEqual(next(lines),"id: 1")
                self.assertEqual(next(lines),"event: state")
                self.assertIn('"state":"queued"',next(lines))
                self.assertEqual(next(lines),"")
            self.assertTrue(run_once(self.path,clock=lambda:101))
            r=client.get("/api/jobs/tcp/events?after=1&wait=0")
            self.assertIn("id: 3\n",r.text)
            self.assertNotIn("id: 1\n",r.text)
            before=client.post("/api/receipt",json=f).json()
        stop()
        new=Tokens.generate()
        port,_=start(new)
        with httpx.Client(base_url=f"http://127.0.0.1:{port}",timeout=10,trust_env=False) as client:
            self.assertEqual(client.get("/api/session",headers={"Authorization":"Bearer "+TOKENS.alice}).status_code,401)
            client.headers["Authorization"]="Bearer "+new.alice
            self.assertEqual(client.get("/api/jobs/tcp").json()["state"],"succeeded")
            self.assertEqual(client.post("/api/receipt",json=f).json(),before)
            self.assertEqual(client.post("/api/jobs",json=f).json()["state"],"succeeded")
        self.assertEqual(self.counts(),(1,1,1))
