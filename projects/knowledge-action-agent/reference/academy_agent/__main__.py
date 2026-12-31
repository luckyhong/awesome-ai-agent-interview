import sys
from .cli import main

if __name__ == "__main__":
    # A portable UTF-8 boundary, including redirected output on Windows.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main())
