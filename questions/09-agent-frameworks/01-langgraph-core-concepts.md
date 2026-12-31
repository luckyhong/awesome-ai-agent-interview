<!-- question-metadata
---
id: FRM-001
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
lab: labs/frm-001/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：40 位作者 / 55 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q1. LangGraph 的核心概念是什么？和 LangChain 是什么关系？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/09-agent-frameworks/01-langgraph-core-concepts.md)

国内高频 高 · 国内常见问法：LangGraph 和 LangChain 有什么区别？项目为什么用或不用？

## 30 秒速答

> LangGraph 是有状态的图编排运行时。节点做工作，边决定下一步，State 保存工作流数据；条件边允许分支和循环。LangChain 的高层 Agent 构建接口基于 LangGraph。检查点可恢复状态，但外部副作用仍需幂等。

## 原理图解

用课程报告举例：

- State：用户目标、证据引用、查找状态、操作 ID。
- Nodes：检索、判断证据是否齐全、补查、生成预览、验证。
- Edges：证据不足时补查，超过预算转失败；确认后才进入允许的写入节点。
- Checkpointer：按 thread 保存运行状态；Store 可保存跨线程业务信息。内存检查点不耐进程重启。

节点可能并行，状态合并必须定义 reducer（合并规则）；不能靠最后写入。恢复可能重新执行未完成节点或重放检查点之后的动作，写入前持久化操作 ID，以业务幂等或查询真实状态防重复。框架不会让普通外部 API 自动获得 exactly-once 语义。

LangChain 高层入口与低层图机制是不同抽象；面试可先用自己的状态机讲清楚，再说选择框架。实际 API 以锁定版本为准。

## 可运行 Lab

[本地原理实验](../../labs/frm-001/lab.py)

```bash
python3 labs/frm-001/lab.py
(cd labs/frm-001 && python3 test_lab.py)
```

离线最小图和可重放写入模型；不依赖 LangGraph。真实部署还要用持续存储、并发与实际重启测试。

## 追问链

**L1 (概念层)**：State 和消息列表是一回事？
→ 不是。消息只是一种状态；任务状态、证据、权限引用、预算应有独立字段。

**L2 (工程层)**：检查点与跨线程 Store 区别？
→ 前者记录图运行快照，后者保存应用定义的跨线程数据；二者都要租户隔离。

**L3 (验真层)**：保存报告后进程崩了怎么办？
→ 恢复时按同一操作 ID 查询/幂等重放，不可只看 State 里有没有完成标记。

## 常见踩坑

- 将节点重跑理解成零副作用。
- 用全局共享字典存所有租户状态。
- 以为内存检查点能跨重启。

## 证据与来源

- [LangGraph — Overview](https://docs.langchain.com/oss/python/langgraph/overview) — 图运行时与显式控制流。
- [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) — 检查点、线程与跨线程存储的区分。
- [LangGraph — Checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers) — 检查点与重放机制；幂等是应用设计。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本与本仓库真实面经回流分开。

## 过关标准（掌握门禁）

- [ ] 画含循环、成功和失败退出的状态图。
- [ ] 解释检查点和外部操作的两个持久化边界。
- [ ] 运行 Lab 正常与故障恢复路径。
