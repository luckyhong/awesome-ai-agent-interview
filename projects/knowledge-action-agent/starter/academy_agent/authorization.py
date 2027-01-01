"""D16: trusted local fixture identity and fail-closed resource authorization."""
from dataclasses import dataclass
import re

from .tools import COURSES, IDENTITIES


class Refused(Exception):
    """Only stable, non-sensitive error codes cross the application boundary."""


@dataclass(frozen=True)
class Actor:
    identity: str

    def __post_init__(self):
        if not isinstance(self.identity, str) or self.identity not in IDENTITIES:
            raise Refused("denied")


def authorize(actor, owner, course, grants):
    # Owner is the resource's subject, not an identity supplied to the model.
    # Same outcome for unknown and inaccessible resources.
    raise NotImplementedError("TODO: authorize")


def task_id(value):
    raise NotImplementedError("TODO: task_id")
