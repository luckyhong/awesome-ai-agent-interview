"""Optional Chromium smoke test for a completed D25 learner workspace.

Install playwright separately and run python -m playwright install chromium,
or pass --chromium /path/to/chromium. The script does not install anything.
"""
import argparse
from pathlib import Path
import secrets
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time

import httpx
from playwright.sync_api import sync_playwright, expect

CHILD="""
import sys,uvicorn
from academy_agent.web_api import create_app
from academy_agent.web_auth import Tokens
app=create_app(sys.argv[1],Tokens(sys.argv[2],sys.argv[3]),port=int(sys.argv[4]))
uvicorn.run(app,host='127.0.0.1',port=int(sys.argv[4]),access_log=False,proxy_headers=False,log_level='error')
"""


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("workspace",type=Path)
    p.add_argument("--chromium")
    p.add_argument("--screenshots",type=Path)
    args=p.parse_args()
    workspace=args.workspace.resolve()
    with tempfile.TemporaryDirectory(prefix="academy browser ") as directory:
        db=Path(directory)/"browser.sqlite3"
        with socket.socket() as s:
            s.bind(("127.0.0.1",0))
            port=s.getsockname()[1]
        token,bob=secrets.token_urlsafe(32),secrets.token_urlsafe(32)
        base=f"http://127.0.0.1:{port}"
        server=subprocess.Popen([sys.executable,"-c",CHILD,str(db),token,bob,str(port)],cwd=workspace,
                                stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try:
            with httpx.Client(trust_env=False,timeout=1) as client:
                deadline=time.monotonic()+15
                while True:
                    try:
                        if client.get(base).status_code==200:
                            break
                    except httpx.HTTPError:
                        pass
                    if server.poll() is not None or time.monotonic()>deadline:
                        raise RuntimeError("local server failed to start")
                    time.sleep(.1)
            with sync_playwright() as pw:
                options={"headless":True}
                if args.chromium:
                    options["executable_path"]=args.chromium
                browser=pw.chromium.launch(**options)
                page=browser.new_page(viewport={"width":1280,"height":900},color_scheme="light")
                errors=[]
                page.on("pageerror",lambda exc:errors.append(str(exc)))
                def connect(who):
                    page.goto(base)
                    page.locator("#token").fill(who)
                    page.locator("#connect").click()
                    expect(page.locator("#identity")).to_contain_text("fixture")
                connect(token)
                page.locator("#query").click()
                expect(page.locator("#evidence")).to_contain_text("Progress: 4/6")
                expect(page.locator("#evidence")).to_contain_text("v2")
                page.locator("#preview").click()
                expect(page.locator("#report")).to_contain_text('"digest"')
                expect(page.locator("#submit")).to_be_disabled()
                page.locator("#cancel").click()
                expect(page.locator("#status")).to_contain_text("Cancelled")
                page.locator("#new-task").click()
                task=page.locator("#task").input_value()
                page.locator("#preview").click()
                expect(page.locator("#report")).to_contain_text('"digest"')
                if args.screenshots:
                    args.screenshots.mkdir(parents=True,exist_ok=True)
                    page.screenshot(path=str(args.screenshots/"preview-desktop.png"),full_page=True)
                page.locator("#approve").click()
                expect(page.locator("#status")).to_contain_text("Approved")
                page.locator("#submit").click()
                expect(page.locator("#status")).to_contain_text("queued")
                subprocess.run([sys.executable,"-m","academy_agent.worker","--db",str(db),"--once"],
                               cwd=workspace,check=True,timeout=20)
                expect(page.locator("#receipt")).to_contain_text('"committed"',timeout=10000)
                expect(page.locator("#events")).to_contain_text("succeeded")
                page.reload()
                expect(page.locator("#identity")).to_have_text("Not connected")
                page.locator("#token").fill(token);page.locator("#connect").click()
                expect(page.locator("#identity")).to_contain_text("alice")
                page.locator("#task").fill(task);page.locator("#recover").click()
                expect(page.locator("#receipt")).to_contain_text('"committed"',timeout=10000)
                if args.screenshots:
                    page.set_viewport_size({"width":390,"height":844})
                    page.emulate_media(color_scheme="dark")
                    page.screenshot(path=str(args.screenshots/"receipt-mobile.png"),full_page=True)
                    if page.evaluate("document.documentElement.scrollWidth > innerWidth"):
                        raise AssertionError("horizontal mobile overflow")
                connect(bob)
                page.locator("#task").fill(task);page.locator("#recover").click()
                expect(page.locator("#status")).to_contain_text("denied")
                if errors:
                    raise AssertionError(errors)
                browser.close()
            connection=sqlite3.connect(db)
            try:
                counts=tuple(connection.execute(f"SELECT count(*) FROM {t}").fetchone()[0]
                             for t in ("intents","reports","receipts"))
                if counts!=(2,1,1):
                    raise AssertionError(counts)
            finally:
                connection.close()
            print("Chromium: query, cancel, preview, approve, queue, worker, SSE, refresh/recover and cross-user refusal PASS; rows 2/1/1")
        finally:
            server.terminate()
            try:server.wait(timeout=10)
            except subprocess.TimeoutExpired:server.kill();server.wait()


if __name__=="__main__":
    main()
