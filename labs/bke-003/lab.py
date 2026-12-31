"""SQLite transactional fixture, not a MySQL/PostgreSQL isolation benchmark."""
import sqlite3

def open_db(file=":memory:"):
    db=sqlite3.connect(file)
    db.executescript("""
    CREATE TABLE IF NOT EXISTS tasks (tenant TEXT, key TEXT, state TEXT, version INTEGER, PRIMARY KEY(tenant,key));
    CREATE TABLE IF NOT EXISTS events (tenant TEXT,key TEXT,event TEXT);
    CREATE INDEX IF NOT EXISTS tenant_state ON tasks(tenant,state);
    """)
    return db

def submit(db,tenant,key,fail=False):
    try:
        with db:
            db.execute("INSERT INTO tasks VALUES(?,?,'queued',0)",(tenant,key))
            if fail:
                raise RuntimeError("injected")
            db.execute("INSERT INTO events VALUES(?,?,'created')",(tenant,key))
    except (sqlite3.IntegrityError,RuntimeError):
        return False
    return True

def claim(db,tenant,key,version):
    with db:
        cur=db.execute("UPDATE tasks SET state='running',version=version+1 WHERE tenant=? AND key=? AND state='queued' AND version=?",(tenant,key,version))
        return cur.rowcount==1

if __name__=="__main__":
    db=open_db()
    print(submit(db,"alice","a",True),db.execute("SELECT COUNT(*) FROM tasks").fetchone())
    print(submit(db,"alice","a"), submit(db,"alice","a"))
    print(claim(db,"alice","a",0),claim(db,"alice","a",0))
    db.close()
