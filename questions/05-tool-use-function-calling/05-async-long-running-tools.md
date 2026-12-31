<!-- question-metadata
---
id: TOL-005
volume: 地基卷
chapter: 工具调用 / Function Calling
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/tol-005/lab.py
asked_in_interviews: 0
china_hot:
  tier: 低
  basis: "牛客 2026-10-19 至 12-20 统计：19 位作者 / 23 场。这段样本不和 8 月到 10 月的排名混排"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q5. 工具调用耗时很长（几十秒甚至几分钟），架构上怎么处理？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/05-tool-use-function-calling/05-async-long-running-tools.md)

国内高频 低 · 国内常见问法：长任务跑到一半挂了，怎么续上？等人确认时状态存在哪？

## 30 秒速答

> 长任务一般拆成提交、查询和完成通知三段，提交返回任务 ID，工作进程异步执行，界面展示可验证的进度。Agent 可以保存状态等待，而不是持续消耗模型调用。重启后用同一任务和操作标识核对已执行的副作用，恢复不等于重新执行。

## 原理图解

![TOL-005 — 原理图解](../../assets/diagrams/tol-005-durable-job.png)

源文件: [tol-005-durable-job.excalidraw](../../assets/diagrams/tol-005-durable-job.excalidraw).

例如生成一个课程学习报告需要数分钟。普通请求提交任务并尽快返回 ID；工作队列负责运行；用户可以关闭页面，之后查询同一 ID。

| 状态 | 系统约定 |
|---|---|
| queued / running | 可查询，避免频繁轮询；返回真实进度或阶段 |
| waiting_approval | 保存待确认操作和参数，批准后重新核验 |
| succeeded | 持久化结果或引用，供后续读取 |
| failed / canceled | 有错误或取消原因；不要假装成功 |
| unknown | 外部写入结果未确认，先对账 |

需要保存任务 ID、租户、版本、下一阶段、执行意图、幂等键、已观察回执。进度通知可以丢、重复、乱序，状态存储才是权威。订阅中断后重新查询任务，不依赖旧 UI 进度条。

图框架可以帮助保存会话状态。例如 LangGraph 的 checkpointer 按线程保存图状态，支持恢复与人工介入；但节点重跑可能重复外部副作用，必须把操作设计为可重放或可对账。框架快照不等于端到端恰好一次。短小只读操作同步返回仍然合理；异步不是所有调用的默认答案。

取消也是业务状态：已提交外部任务不一定能撤回，只有观察到取消回执才报告已取消。

## 可运行 Lab

[原理实验 labs/tol-005](../../labs/tol-005/lab.py)（Python 标准库，不调用模型或真实服务）。

```bash
python3 labs/tol-005/lab.py
(cd labs/tol-005 && python3 test_lab.py)
```

使用临时 SQLite 文件模拟任务表和带唯一操作键的效果表。先猜：保存效果后、任务更新前抛出异常，关闭连接再打开，任务仍 running；恢复后读取已有效果并记成功，效果数仍是 1。这里能查询本地模拟效果；不证明外部 API 恰好一次、真实队列并发或强制撤销。

## 追问链

**L1（概念层）**：异步与流式是不是一回事？
→ 不是。异步解耦请求和任务生命周期，流式负责传递中间信息；两者可组合，不互相保证。

**L2（工程层）**：报告保存成功，进程在写任务成功状态前崩了，怎么办？
→ 根据操作 ID 查已保存记录并补结果，不重复写；若查不到且不支持幂等，进入 unknown。

**L3（验真层）**：怎么证明重启恢复可靠？
→ 注入提交前、外部写后回执前、回执后等崩溃点；核对任务 ID、真实副作用次数、恢复结果和未知率，测试重复完成通知。

## 常见踩坑

- 把长 HTTP 超时当成任务系统。
- 把进度事件当权威事务状态。
- 快照恢复后不核对已执行写入。
- 取消请求发出就宣称已取消。

## 证据与来源

- [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) — 线程状态、checkpoint 及恢复的职责。
- [LangGraph — Interrupts](https://docs.langchain.com/oss/javascript/langgraph/interrupts) — 人工中断与恢复时节点可能从头执行。
- [AWS — Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) — 请求标识、重复意图与迟到请求的设计。
- 国内频次与样本口径见 [面经来源](../../interviews/china-hot/SOURCES.md)，常见问法为改写。

## 过关标准（掌握门禁）

- [ ] 画出任务提交至完成的状态机，标记 unknown。
- [ ] 跑 Lab，解释进程重开后写入次数为什么仍为 1。
- [ ] 指出本地 SQLite 模型与真实分布式执行的差异。
