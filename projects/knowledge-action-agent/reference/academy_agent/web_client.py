"""Maintainer/test client: real ASGI requests without a socket."""
import asyncio
import httpx


def request(app, method, path, *, token=None, payload=None, headers=None):
    async def run():
        h=dict(headers or {})
        if token is not None:
            h["Authorization"]="Bearer "+token
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),
                                     base_url="http://127.0.0.1:8765",headers=h) as client:
            return await client.request(method,path,json=payload)
    return asyncio.run(run())
