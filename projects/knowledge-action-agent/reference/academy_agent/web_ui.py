"""D22: serve the three explicit, same-origin assets."""
from pathlib import Path
from fastapi.responses import FileResponse

ASSETS={"html":("web.html","text/html"),"js":("web.js","application/javascript"),"css":("web.css","text/css")}


def asset(kind):
    name,media=ASSETS[kind]
    return FileResponse(Path(__file__).with_name(name),media_type=media)
