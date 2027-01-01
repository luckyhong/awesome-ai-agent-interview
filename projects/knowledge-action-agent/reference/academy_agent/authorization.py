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
    if (not isinstance(actor, Actor) or actor.identity != owner
            or not isinstance(course, str) or course not in COURSES
            or (actor.identity, course) not in grants):
        raise Refused("denied")


def task_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", value):
        raise Refused("invalid_task")
    return value
