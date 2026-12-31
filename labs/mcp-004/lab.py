"""Synthetic catalog authorization, not MCP/OAuth or a security library."""
def catalog(principal, audience, scope, version, cache):
    if audience != "course" or principal not in {"alice", "bob"}:
        return ()
    scope = frozenset(scope)
    if "read" not in scope:
        return ()
    key = (principal, audience, scope, version)
    if key not in cache:
        cache[key] = (f"{principal}:get",) + (("preview",) if version == 2 else ())
    return cache[key]

def execute(principal, audience, scope, tool, version, cache):
    # Evaluate the current trusted inputs, not the model's tool claim.
    return "read" if tool in catalog(principal, audience, scope, version, cache) else "denied"

if __name__ == "__main__":
    cache = {}
    print(catalog("alice", "course", {"read"}, 1, cache))
    print(execute("bob", "course", {"read"}, "alice:get", 1, cache))
    print(execute("alice", "wrong", {"read"}, "alice:get", 1, cache))
    print(catalog("alice", "course", {"read"}, 2, cache))
