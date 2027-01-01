"""D28: container-only entry point, published to host loopback by Compose."""
import os
from pathlib import Path
from .stage import STAGE


def main():
    if STAGE < 28 or os.environ.get("ACADEMY_CONTAINER_DEMO") != "1":
        raise SystemExit("Use academy_agent.serve for native loopback execution")
    import uvicorn
    from .web_api import create_app
    from .web_auth import Tokens
    tokens=Tokens.generate()
    app=create_app(Path("/data/academy.sqlite3"), tokens, port=8765)
    # Synthetic ephemeral credentials are local-only. Never use actual user tokens.
    print(f"Alice demo token: {tokens.alice}\nBob demo token: {tokens.bob}", flush=True)
    uvicorn.run(app, host="0.0.0.0", port=8765, proxy_headers=False, access_log=False)
    return 0


if __name__=="__main__":
    raise SystemExit(main())
