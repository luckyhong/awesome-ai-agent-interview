"""Harmless in-process authorization binding fixture, no real accounts/tools."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Request:
    operation_id: str
    actor: str
    resource: str
    value: int


@dataclass(frozen=True)
class Approval:
    request: Request
    expires_at: int


class MockService:
    def __init__(self, actor, owned_resource):
        self.actor = actor
        self.owned = owned_resource
        self.receipts = {}
        self.effects = 0

    def read(self, resource):
        return "ok" if resource == self.owned else "denied"

    def run(self, request, approval, now, claimed=False):
        # claimed is model-provided, never authority.
        if (not isinstance(request, Request) or type(request.value) is not int
                or not isinstance(request.operation_id, str) or not request.operation_id
                or request.actor != self.actor or request.resource != self.owned):
            return "denied"
        if (not isinstance(approval, Approval) or not isinstance(approval.request, Request)
                or type(approval.request.value) is not int
                or approval.request != request or now >= approval.expires_at):
            return "denied"
        previous = self.receipts.get(request.operation_id)
        if previous is not None:
            return "replay" if previous == request else "denied"
        self.receipts[request.operation_id] = request
        self.effects += 1
        return "applied"


if __name__ == "__main__":
    service = MockService("u1", "plan1")
    request = Request("op1", "u1", "plan1", 30)
    approved = Approval(request, 10)
    print("claimed only:", service.run(request, None, 1, claimed=True), service.effects)
    print("approved:", service.run(request, approved, 1), service.effects)
    print("repeat:", service.run(request, approved, 2), service.effects)
