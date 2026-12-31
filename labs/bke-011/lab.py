"""Lab: 容量与 token 成本估算器 —— 面试现场那张草稿纸，写成代码。

零依赖，python3 lab.py 直接跑。配套题目见
questions/17-backend-foundations/11-cost-and-capacity-basics.md。

核心直觉：普通接口活 0.2 秒，Agent 任务活 90 秒。QPS 看着不大，
并发却差两个数量级——连接数、worker 数、模型配额全被时长吃掉。
单价是示例值，换成你用的模型再算。
"""
import math


def avg_qps(dau: int, tasks_per_user: float) -> float:
    """日均 QPS = 日活 × 人均任务数 ÷ 86400。只是起点，不是容量。"""
    return dau * tasks_per_user / 86400


def peak_qps(dau: int, tasks_per_user: float, peak_factor: float = 4.0) -> float:
    """峰值 QPS = 日均 × 峰值系数。系数靠业务形态猜，面试时把假设说出口。"""
    return avg_qps(dau, tasks_per_user) * peak_factor


def concurrency(qps: float, duration_s: float) -> float:
    """Little 定律：平均并发 = 到达率 × 平均停留时长。Agent 的命门在这。"""
    return qps * duration_s


def workers_needed(peak_concurrency: float, per_worker: int = 20,
                   headroom: float = 1.5) -> int:
    """worker 数 = 峰值并发 ÷ 单 worker 并发槽 × 冗余系数，向上取整。"""
    return math.ceil(peak_concurrency / per_worker * headroom)


def bandwidth_mbps(qps: float, payload_kb: float) -> float:
    """带宽 Mbps = QPS × 单请求 KB × 8 ÷ 1000。注意 KB 和 Kb 差 8 倍。"""
    return qps * payload_kb * 8 / 1000


def storage_gb_per_day(dau: int, tasks_per_user: float, mb_per_task: float) -> float:
    """日增存储 GB = 日任务数 × 单任务文件 MB ÷ 1000。"""
    return dau * tasks_per_user * mb_per_task / 1000


def token_cost_per_task(input_tokens: int, output_tokens: int,
                        price_in_per_m: float, price_out_per_m: float) -> float:
    """单任务 token 成本。输入输出分开计价，输出通常贵几倍。"""
    return (input_tokens * price_in_per_m
            + output_tokens * price_out_per_m) / 1_000_000


def estimate(dau=10_000, tasks_per_user=5, peak_factor=4.0, duration_s=90,
             input_tokens=20_000, output_tokens=3_000,
             price_in_per_m=1.0, price_out_per_m=5.0, mb_per_task=2.0, queue_wait_s=0) -> dict:
    """一个 Agent 产品的容量与成本全景。默认参数就是题目里的例子。"""
    if not 0 <= queue_wait_s <= duration_s:
        raise ValueError("queue wait must fit total residence")
    tasks_day = dau * tasks_per_user
    pk = peak_qps(dau, tasks_per_user, peak_factor)
    conc = concurrency(pk, duration_s)
    cost_task = token_cost_per_task(input_tokens, output_tokens,
                                    price_in_per_m, price_out_per_m)
    return {
        "tasks_per_day": tasks_day,
        "avg_qps": avg_qps(dau, tasks_per_user),
        "peak_qps": pk,
        "peak_concurrency": conc,
        "workers": workers_needed(concurrency(pk, duration_s-queue_wait_s)),
        "mean_running": concurrency(pk, duration_s-queue_wait_s),
        "storage_gb_day": storage_gb_per_day(dau, tasks_per_user, mb_per_task),
        "cost_per_task": cost_task,
        "cost_per_day": cost_task * tasks_day,
        "cost_per_month": cost_task * tasks_day * 30,
    }


if __name__ == "__main__":
    r = estimate()
    print("场景：日活 1 万，人均每天 5 个 Agent 任务，单任务跑 90 秒")
    print(f"  日任务量      {r['tasks_per_day']:,} 个")
    print(f"  日均 QPS      {r['avg_qps']:.2f}    峰值 QPS（×4）{r['peak_qps']:.2f}")
    print(f"  峰值并发      {r['peak_concurrency']:.0f} 个任务同时在跑")
    print(f"  需要 worker   {r['workers']} 台（单台 20 槽，留 1.5 倍冗余）")
    print(f"  日增存储      {r['storage_gb_day']:.0f} GB（单任务附件 2 MB）")
    print(f"  单任务成本    ${r['cost_per_task']:.3f}（示例单价：输入 $1/M，输出 $5/M）")
    print(f"  token 账单    ${r['cost_per_day']:,.0f}/天，${r['cost_per_month']:,.0f}/月")
    print()
    print("对照：如果这是个 0.2 秒返回的普通接口，同样峰值 QPS 的并发只有 "
          f"{concurrency(r['peak_qps'], 0.2):.2f} 个。")
    print("QPS 没变，时长变了，并发差 450 倍。Agent 容量估算先看时长。")
