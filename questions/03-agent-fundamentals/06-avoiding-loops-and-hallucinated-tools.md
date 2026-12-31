<!-- question-metadata
---
id: AGT-006
volume: 地基卷
chapter: Agent 核心架构
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/agt-006/lab.py
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-08-18 至 10-18 统计：11 位作者 / 12 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q6. 怎么避免 Agent 死循环、幻觉调用不存在的工具？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md)

国内高频 低 · 国内常见问法：死循环怎么防？没到步数上限却一直在重复，怎么办？

## 30 秒速答

> 应用先设步数、时间和费用上限，再用业务进度识别无效重复。工具调用前校验工具名是否注册、参数是否合规、权限是否允许；错误以结构化结果反馈，但纠错次数也有上限。同样的调用不一定是死循环，例如状态轮询。判断依据是是否有进展，而不是只看字符串相同。

## 原理图解

![AGT-006 — 原理图解](../../assets/diagrams/agt-006-loop-guards.png)

源文件: [agt-006-loop-guards.excalidraw](../../assets/diagrams/agt-006-loop-guards.excalidraw).

日志里看到两次 `get_job(job_id="42")`，不能仅凭参数认定卡死。第一次返回 queued，第二次 running，是进展；连续三次返回同一状态且已经超过等待策略，才应暂停、退避或交接。

| 防线 | 目的 |
|---|---|
| 总预算 | 每次决策与工具开销计入，不因重新规划清零 |
| 注册表与 Schema | 未注册名字、不合规参数不进入执行 |
| 权限与审批 | 合法格式并不等于有权限 |
| 已有结果及进度 | 对重复失败、无进展行动做限流或停止 |
| 可观察的退出 | 区分完成、预算耗尽、待确认和不可恢复错误 |

用稳定键（工具名、规范化参数、任务范围）聚合日志。不要对副作用工具仅凭参数去重：相同参数也可能是两个独立操作；重试的幂等键来自同一操作意图，见 [TOL-004](../05-tool-use-function-calling/04-error-retry-fallback.md)。

工具 API 的 strict 模式可约束支持的结构，不保证选对业务工具、真实对象存在或权限正确。工具返回的文本也是数据，不能因为错误提示自称有权限就扩大工具集合。

## 可运行 Lab

[原理实验 labs/agt-006](../../labs/agt-006/lab.py)（Python 标准库，不调用模型或真实服务）。

```bash
python3 labs/agt-006/lab.py
(cd labs/agt-006 && python3 test_lab.py)
```

先猜：连续两次相同查询有不同返回状态时会不会停？脚本使用固定状态和明确阈值；未知工具不执行，连续无进展会停，预算耗尽也会停。它不是通用语义循环检测器。

## 追问链

**L1（概念层）**：未知工具如何处理？
→ 先挡住执行，返回可用的合法选项或明确失败，预算内允许纠正。

**L2（工程层）**：重复查询如何避免误拦？
→ 给轮询定义间隔和终态，使用服务返回的状态变化判断进展；不要把请求计数和业务进展混为一谈。

**L3（验真层）**：怎么报告防线有效？
→ 统计有明确标注的无进展轨迹和正常轮询轨迹；分别给拦截率、误拦率、退出原因、预算耗尽率。

## 常见踩坑

- 把所有重复调用都判死循环。
- strict 结果直接执行，不检查权限。
- 错误回传一直纠错直到超时。

## 证据与来源

- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents) — 区分固定编排与动态决策、强调可靠反馈和清晰停止条件。
- [Claude — Strict tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use) — 约束解码和输入结构；业务权限与进度检测属于应用设计。
- 国内频次与样本口径见 [面经来源](../../interviews/china-hot/SOURCES.md)，常见问法为改写。

## 过关标准（掌握门禁）

- [ ] 写出未知工具、合法轮询、无进展轮询的三条轨迹。
- [ ] 跑 Lab，解释为什么 queued → running 不被拦。
- [ ] 说明总预算与幂等键如何配合。
