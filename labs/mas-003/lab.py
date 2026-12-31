"""Lab: 主管把任务交给两个工人，看交接时错误怎么传下去。

玩具，不是真实多 Agent 框架。三个场景：
1. 正常交接：工人交回带出处的结果，主管汇总。
2. 误差传递：研究员给了过时日期，写作工人照抄，没人核对。
3. 摘要丢约束：工人只回一句摘要，预算上限丢了，下游按没有上限处理。

python3 lab.py
"""

TRUTH = {"发布日期": "2024-03-01", "预算上限": 50}


def research(stale=False):
    date = "2023-01-01" if stale else TRUTH["发布日期"]
    return {"发布日期": date, "出处": "过时网页" if stale else "官方公告"}


def summarize(result, keep_fields):
    # 只保留 keep_fields 里的字段，其余在摘要里丢掉
    return {k: v for k, v in result.items() if k in keep_fields}


def write_report(message):
    date = message.get("发布日期", "未知")
    limit = message.get("预算上限")
    quote = 80
    if limit is None:
        decision = "没看到预算上限，按 %d 元直接下单" % quote
    elif quote > limit:
        decision = "报价 %d 元超过上限 %d 元，提交审批" % (quote, limit)
    else:
        decision = "报价 %d 元在上限内，直接下单" % quote
    return {"发布日期": date, "决定": decision}


def run(stale=False, keep_fields=("发布日期", "出处", "预算上限")):
    found = research(stale)
    found["预算上限"] = TRUTH["预算上限"]
    message = summarize(found, keep_fields)
    return write_report(message)


if __name__ == "__main__":
    print("正常交接", run())
    print("研究员给了过时日期", run(stale=True))
    print("摘要只留日期", run(keep_fields=("发布日期",)))
