"""Toy retrieval: filter authorization, select a domain, compare keywords.

No LLM, no invented accuracy penalty, and no tool execution. Ties abstain.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Tool:
    name: str
    domain: str
    keywords: tuple[str, ...]


TOOLS = (
    Tool("查天气", "天气", ("天气", "气温")),
    Tool("查快递", "物流", ("快递", "物流")),
    Tool("查库存", "仓储", ("库存", "商品")),
    Tool("查订单", "订单", ("订单", "商品")),
    Tool("改密码", "账户", ("密码",)),
    Tool("查看工资", "人事", ("工资",)),
)
DEFAULT_ALLOWED = frozenset(t.name for t in TOOLS if t.domain != "人事")


def candidates(domain=None, allowed=DEFAULT_ALLOWED):
    return tuple(t for t in TOOLS
                 if t.name in allowed and (domain is None or t.domain == domain))


def pick(query, tools):
    scores = [(sum(word in query for word in tool.keywords), tool.name) for tool in tools]
    best = max((score for score, _ in scores), default=0)
    if best == 0:
        return "no_match"
    matches = [name for score, name in scores if score == best]
    return matches[0] if len(matches) == 1 else "clarify"


def route_then_pick(query, domain, allowed=DEFAULT_ALLOWED):
    return pick(query, candidates(domain, allowed))


if __name__ == "__main__":
    for query, domain in [("查天气", None), ("查天气", "天气"),
                          ("查天气", "物流"), ("商品", None),
                          ("明天见", None), ("工资", "人事")]:
        subset = candidates(domain)
        print(query, domain or "all authorized", len(subset), pick(query, subset))
