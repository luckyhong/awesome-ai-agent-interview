"""D21–D24: loopback-only API over the prior course's application layer."""
import json
import sqlite3
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, StreamingResponse
from fastapi.concurrency import run_in_threadpool
from fastapi.exceptions import RequestValidationError

from .authorization import Refused
from .approval import preview, decide, clock_seconds
from .commit_report import execute, receipt
from .agent_loop import run_agent
from .tools import ToolSession
from .storage import Store
from .stage import STAGE
from .validation import unique_object, reject_constant

MAX_BODY=16384


def error_status(reason):
    if reason=="unauthenticated":
        return 401
    if reason=="denied":
        return 404
    if reason in ("invalid_body","invalid_task","invalid_digest","invalid_cursor","invalid_decision"):
        return 422
    if reason=="evidence_missing":
        return 422
    return 409


async def body(request, fields):
    raw=bytearray()
    if request.headers.get("content-type","").split(";")[0].strip().lower()!="application/json":
        raise Refused("invalid_body")
    async for chunk in request.stream():
        if len(raw)+len(chunk)>MAX_BODY:
            raise Refused("invalid_body")
        raw.extend(chunk)
    try:
        value=json.loads(raw.decode("utf-8"),object_pairs_hook=unique_object,parse_constant=reject_constant)
    except (ValueError,UnicodeError,RecursionError):
        raise Refused("invalid_body") from None
    if not isinstance(value,dict) or set(value)!=set(fields) or any(type(v) is not str for v in value.values()):
        raise Refused("invalid_body")
    return value


def create_app(path,tokens,*,port=8765,clock=clock_seconds,session_factory=ToolSession):
    path=Path(path)
    if not 1<=port<=65535:
        raise ValueError("invalid port")
    origin=f"http://127.0.0.1:{port}"
    with Store(path) as store:
        store.initialize()
        if STAGE>=23:
            from .queue import initialize
            initialize(store)
    app=FastAPI(title="Academy Agent (local fixture)",docs_url=None,redoc_url=None,openapi_url=None)

    @app.middleware("http")
    async def boundary(request,call_next):
        if (request.headers.get("host")!=f"127.0.0.1:{port}"
                or request.headers.get("origin") not in (None,origin)):
            return JSONResponse({"status":"refused","reason":"origin_or_host"},status_code=403)
        response=await call_next(request)
        response.headers["Cache-Control"]="no-store"
        response.headers["X-Content-Type-Options"]="nosniff"
        response.headers["Content-Security-Policy"]="default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"
        return response

    @app.exception_handler(Refused)
    async def refused(_,exc):
        reason=str(exc)
        return JSONResponse({"status":"refused","reason":reason},status_code=error_status(reason),
                            headers={"WWW-Authenticate":"Bearer"} if reason=="unauthenticated" else None)

    @app.exception_handler(RequestValidationError)
    async def invalid(_,exc):
        return JSONResponse({"status":"refused","reason":"invalid_body"},status_code=422)

    @app.exception_handler(sqlite3.Error)
    async def database_error(_,exc):
        return JSONResponse({"status":"error","reason":"local_storage_error"},status_code=503)

    def actor(request):
        return tokens.actor(request.headers.get("authorization"))

    async def operation(request,fields,fn):
        user=actor(request)  # authenticate before inspecting a resource
        payload=await body(request,fields)
        def run():
            with Store(path) as store:
                return fn(store,user,**payload)
        return await run_in_threadpool(run)

    @app.get("/api/session")
    def session(request:Request):
        return {"identity":actor(request).identity,"stage":STAGE,"mode":"local_fixture"}

    @app.post("/api/eligibility")
    async def eligibility(request:Request):
        def run(store,user,course):
            with store.transaction():
                store.grant_check(user,user.identity,course)
                return run_agent(f"Can I get the Course {course} certificate?",session_factory(user.identity))
        return await operation(request,("course",),run)

    @app.post("/api/preview")
    async def report_preview(request:Request):
        def run(store,user,course,task):
            with store.transaction():
                return preview(store,user,course,task,session_factory=session_factory)
        return await operation(request,("course","task"),run)

    @app.post("/api/decision")
    async def decision(request:Request):
        def run(store,user,course,task,digest,decision):
            return decide(store,user,course,task,digest,decision,clock=clock,session_factory=session_factory)
        return await operation(request,("course","task","digest","decision"),run)

    @app.post("/api/execute")
    async def save(request:Request):
        def run(store,user,course,task,digest):
            if STAGE>=23:
                raise Refused("use_queue")
            return execute(store,user,course,task,digest,clock=clock,session_factory=session_factory)
        return await operation(request,("course","task","digest"),run)

    @app.post("/api/receipt")
    async def get_receipt(request:Request):
        def run(store,user,course,task,digest):
            with store.transaction():
                return receipt(store,user,course,task,digest)
        return await operation(request,("course","task","digest"),run)

    if STAGE>=22:
        from .web_ui import asset
        @app.get("/")
        def home():
            return asset("html")
        @app.get("/app.js")
        def javascript():
            return asset("js")
        @app.get("/style.css")
        def css():
            return asset("css")

    if STAGE>=23:
        from .queue import enqueue,get_job,cancel_job
        @app.post("/api/jobs")
        async def submit(request:Request):
            def run(store,user,course,task,digest):
                return enqueue(store,user,course,task,digest,clock=clock)
            result=await operation(request,("course","task","digest"),run)
            return JSONResponse(result,status_code=202)
        @app.get("/api/jobs/{task}")
        def status(task:str,request:Request):
            user=actor(request)
            with Store(path) as store:
                return get_job(store,user,task)
        @app.post("/api/jobs/{task}/cancel")
        async def cancel(task:str,request:Request):
            def run(store,user):
                return cancel_job(store,user,task)
            return await operation(request,(),run)

    if STAGE>=24:
        from .events import read_events,stream
        @app.get("/api/jobs/{task}/events")
        def events(task:str,request:Request,after:int=0,wait:int=2):
            user=actor(request)
            if not 0<=wait<=5:
                raise Refused("invalid_cursor")
            with Store(path) as store:
                first=read_events(store,user,task,after)
            return StreamingResponse(stream(path,user,task,after,first,wait=wait),media_type="text/event-stream",
                                     headers={"X-Accel-Buffering":"no"})
    return app
