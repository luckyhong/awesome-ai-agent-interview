"""Scoped version and TTL fixture. Logical read removal, not physical purge."""
class Memory:
    def __init__(self):
        self.records = {}
        self.versions = {}

    def write(self, user, key, version, value, expiry=None):
        slot = (user, key)
        if version <= self.versions.get(slot, -1):
            return False
        self.versions[slot] = version
        self.records[slot] = (value, expiry)
        return True

    def delete(self, user, key, version):
        slot = (user, key)
        if version <= self.versions.get(slot, -1):
            return False
        self.versions[slot] = version
        self.records.pop(slot, None)
        return True

    def recall(self, user, key, now):
        record = self.records.get((user, key))
        if record is None:
            return None
        value, expiry = record
        return value if expiry is None or now < expiry else None


if __name__ == "__main__":
    m = Memory()
    m.write("u1", "temporary", 1, "20 min", expiry=10)
    m.write("u2", "temporary", 1, "40 min")
    print("before expiry:", m.recall("u1", "temporary", 9))
    print("at expiry:", m.recall("u1", "temporary", 10))
    m.delete("u1", "temporary", 2)
    print("late update:", m.write("u1", "temporary", 1, "old"),
          "u1:", m.recall("u1", "temporary", 11), "u2:", m.recall("u2", "temporary", 11))
