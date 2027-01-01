"""D21: a local bearer-token identity boundary; not a production login."""
from dataclasses import dataclass
import hmac
import secrets

from .authorization import Actor, Refused


@dataclass(frozen=True)
class Tokens:
    alice: str
    bob: str

    def __post_init__(self):
        if (not all(isinstance(t,str) and len(t)>=24 and t.isascii()
                    for t in (self.alice,self.bob)) or self.alice==self.bob):
            raise ValueError("invalid fixture tokens")

    @classmethod
    def generate(cls):
        return cls(secrets.token_urlsafe(32),secrets.token_urlsafe(32))

    def actor(self, header):
        if not isinstance(header,str) or not header.startswith("Bearer "):
            raise Refused("unauthenticated")
        token=header[7:]
        if len(token)>128 or not token.isascii():
            raise Refused("unauthenticated")
        for name,expected in (("alice",self.alice),("bob",self.bob)):
            if hmac.compare_digest(token,expected):
                return Actor(name)
        raise Refused("unauthenticated")
