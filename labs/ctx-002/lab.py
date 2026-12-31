"""Lab: 上下文预算分配 —— 四种打法跑 40 步，看谁先爆。

零依赖，python3 lab.py 直接跑。配套题目：questions/10-context-engineering/02-context-window-management.md
设定：128K 窗口，固定开销与输出预留 25K（系统提示+工具定义+检索与输出预留），
每步新增 3.4K（对话 0.4K + 工具结果 3K）。什么都不做，第 31 步超限。
"""

BUDGET = 128_000
FIXED = 25_000          # 系统提示 2K + 工具定义 8K + 检索和输出预留 15K，永不裁剪
STEP_DIALOG = 400       # 每步对话新增
STEP_TOOL = 3_000       # 每步工具结果新增
STEPS = 40


def simulate(strategy: str, steps: int = STEPS) -> dict:
    """返回峰值占用、超限步数（None=没爆）、40 步后还留着多少步原文。"""
    if strategy not in {"none", "sliding", "compaction", "externalize"} or steps < 0:
        raise ValueError("unknown strategy or invalid step count")
    history = 0          # 历史区占用（对话+工具结果，或压缩后的形态）
    raw_steps = 0        # 还保留原文的步数
    peak = FIXED
    overflow_at = None
    for step in range(1, steps + 1):
        if strategy == "externalize":
            history += STEP_DIALOG + 150   # 工具结果存外部，上下文只留 150 token 引用
            raw_steps = step               # 原文都在外部，随时可取回
        else:
            history += STEP_DIALOG + STEP_TOOL
            raw_steps += 1
        if strategy == "sliding" and raw_steps > 8:
            history -= STEP_DIALOG + STEP_TOOL   # 只留最近 8 步，更早的直接丢
            raw_steps = 8
        if strategy == "compaction" and history > 60_000:
            history = 3_000                # 旧历史压成 3K 摘要，原文不再保留
            raw_steps = 0
        total = FIXED + history
        peak = max(peak, total)
        if total > BUDGET and overflow_at is None:
            overflow_at = step
    # In externalize, raw tool results are recoverable outside the context.
    # This fixture assumes storage succeeds; it does not test actual retrieval.
    return {"peak": peak, "overflow_at": overflow_at, "raw_steps": raw_steps,
            "tool_raw_in_context": 0 if strategy == "externalize" else raw_steps,
            "tool_raw_external": steps if strategy == "externalize" else 0}


if __name__ == "__main__":
    names = {"none": "什么都不做", "sliding": "滑动窗口(留8步)",
             "compaction": "定期压缩", "externalize": "工具结果外部化"}
    for key, name in names.items():
        r = simulate(key)
        boom = f"第{r['overflow_at']}步超限" if r["overflow_at"] else "没爆"
        print(f"{name:<16} 峰值 {r['peak'] / 1000:6.1f}K  {boom:<10} "
              f"工具原文：上下文 {r['tool_raw_in_context']} 步，外部 {r['tool_raw_external']} 步")
    print()
    print("固定 40 步下外部化占用较少，工具原文留在外部；真实系统需验证取回。")
    print("滑动窗口最简单，但早期约束丢了就是丢了；压缩居中，摘要有损。")
    print("此处仅核算 token 假设，不测摘要信息损失或模型效果。")
