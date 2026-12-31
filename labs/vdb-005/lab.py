"""Versioned document publication toy. No vectors or concurrent DB claims."""
class Index:
    def __init__(self):
        self.staged = {}
        self.active = {}
        self.latest = {}

    def stage(self, doc, version, chunks):
        # Duplicate stage may add no new state; publication validates completeness.
        if version <= self.latest.get(doc, -1):
            return False
        self.staged[(doc, version)] = tuple(chunks)
        return True

    def publish(self, doc, version, expected_count):
        chunks = self.staged.get((doc, version), ())
        if version <= self.latest.get(doc, -1) or expected_count < 1 or len(chunks) != expected_count:
            return False
        self.active[doc] = (version, chunks)
        self.latest[doc] = version
        return True

    def delete(self, doc, version):
        if version <= self.latest.get(doc, -1):
            return False
        self.latest[doc] = version
        self.active.pop(doc, None)
        return True

    def read(self, doc):
        return self.active.get(doc)


if __name__ == "__main__":
    db = Index()
    db.stage("policy", 1, ["30d"])
    db.publish("policy", 1, 1)
    print("v1:", db.read("policy"))
    db.stage("policy", 2, ["7d"])
    print("incomplete publication:", db.publish("policy", 2, 2), db.read("policy"))
    db.stage("policy", 2, ["7d", "tag required"])
    db.publish("policy", 2, 2)
    print("v2:", db.read("policy"))
    db.delete("policy", 3)
    print("delete then old event:", db.stage("policy", 2, ["old"]), db.read("policy"))
