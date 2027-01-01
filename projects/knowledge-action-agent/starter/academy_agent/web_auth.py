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
        raise NotImplementedError("TODO: actor")
