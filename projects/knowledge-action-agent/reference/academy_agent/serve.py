"""Start the synthetic local web application. Never bind publicly."""
import argparse
from .stage import STAGE


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",default="academy-web.sqlite3")
    p.add_argument("--port",type=int,default=8765)
    a=p.parse_args()
    if STAGE<21:
        return 1
    from .web_auth import Tokens
    from .web_api import create_app
    import uvicorn
    tokens=Tokens.generate()
    app=create_app(a.db,tokens,port=a.port)
    # Synthetic, ephemeral demo tokens; do not print or paste real credentials.
    print(f"Local demo: http://127.0.0.1:{a.port}",flush=True)
    print(f"Alice demo token: {tokens.alice}\nBob demo token: {tokens.bob}",flush=True)
    uvicorn.run(app,host="127.0.0.1",port=a.port,access_log=False,proxy_headers=False)
    return 0


if __name__=="__main__":
    raise SystemExit(main())
