"""Bounded fake model loop; no external service."""
def run(events, max_steps, allowed=True):
    calls=0
    for step in range(max_steps):
        action=events[step] if step<len(events) else "read"
        if action=="final":
            return {"status":"done","steps":step+1,"calls":calls}
        if action not in {"read","error"} or not allowed:
            return {"status":"denied","steps":step+1,"calls":calls}
        if action=="error":
            calls+=1
            return {"status":"tool_failed","steps":step+1,"calls":calls}
        calls+=1
    return {"status":"budget","steps":max_steps,"calls":calls}

if __name__=="__main__":
    print(run([],3))
    print(run(["read","final"],3))
    print(run(["unknown"],3))
    print(run(["error"],3))
