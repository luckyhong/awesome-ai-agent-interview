"""D23: run the local queue in a separate terminal (no network)."""
import argparse
import time
import sqlite3
from .storage import Store
from .stage import STAGE


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",default="academy-web.sqlite3")
    p.add_argument("--once",action="store_true")
    a=p.parse_args()
    if STAGE<23:
        return 1
    from .queue import initialize,run_once
    with Store(a.db) as store:
        store.initialize()
        initialize(store)
    try:
        while True:
            try:
                found=run_once(a.db)
            except sqlite3.OperationalError as exc:
                if exc.sqlite_errorcode not in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED):
                    raise
                found=False
            if a.once:
                return 0
            if not found:
                time.sleep(.25)
    except KeyboardInterrupt:
        return 0


if __name__=="__main__":
    raise SystemExit(main())
