<!-- question-metadata
---
id: BKE-012
volume: 地基卷
chapter: 后端地基
tracks: [agent, 应用]
difficulty: 4
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-012/lab.py
asked_in_interviews: 0
---
-->

# Q12. 系统设计实战：设计一个 Agent 任务平台

`地基卷` · `难度` ⭐⭐⭐⭐ · `轨道` agent / 应用 · `证据` 作者推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/17-backend-foundations/12-backend-system-design-drill.md)

## 30 秒速答

> 任务是持久化状态机，不是 HTTP 连接。接入层鉴权、限流并原子创建任务；队列和 worker 解耦，租约及 fencing token 防旧 worker 覆盖；业务效果与状态回执核对；事件表支持进度续传；取消、失败、未知结果和成功各有清晰语义。

## 原理图解

需求：分钟级课程报告任务，用户提交可断线、查询进度、取消。根据 BKE-011 假设日任务 5 万、峰段 2.315/s、平均在途 208；若全部为执行时长且每台实测 20 槽、1.5 倍余量得约 16 台。不得将假设当部署承诺。

| 层 | 职责 |
|---|---|
| API | 认证、租户授权、幂等创建、202 + ID |
| DB/队列 | 小型用任务表队列，跨 broker 用 transactional outbox |
| Worker | 领取带版本租约；执行前核验权限，操作 ID 去重；过期不可提交 |
| 状态/事件 | queued → running → succeeded/failed/canceled；租约重领 running→running 版本增加 |
| 流与结果 | 独立 GET 状态及授权事件游标；文件存对象存储，私有下载 |
| 运维 | 资源配额、可观测、灰度、恢复、数据保留 |

取消不是撤回：如果当前操作已经生效，记录实际结果与取消未生效或需补偿，不能报已取消。执行未知进入独立状态/人工对账，不能重复提交。实际外部服务需支持幂等键或查询回执；fencing token 只对验证它的存储/服务生效。队列供给不足要限制新任务。

本地综合实验使用 SQLite 任务表、事务、事件序号与租约；通过真实子进程退出验证数据库状态持久化。它只实现无外部副作用的报告任务，不能证明远端恰好一次。面试时先画架构，再讲数据、故障、容量。将一个条件变成 3 秒任务或 10 倍流量，重新判断是否还需要异步、SSE 和同样的资源。

![Q12. 系统设计实战：设计一个 Agent 任务平台](../../assets/diagrams/bke-012-task-platform.png)

[可编辑源文件](../../assets/diagrams/bke-012-task-platform.excalidraw)

## 可运行 Lab

[本地实验](../../labs/bke-012/lab.py)

```bash
python3 labs/bke-012/lab.py
(cd labs/bke-012 && python3 test_lab.py)
```

SQLite 标准库任务平台：持久任务、租约、单调版本、取消与事件回放；真实子进程退出，不访问真实模型或外部服务。

旧任务达到重试上限时，先将其标为失败，再继续寻找其他待执行任务；不能把局部任务耗尽误认为队列已空。

## 追问链

**L1 (概念层)**：为什么提交不直接同步等？
→ 长任务需要独立状态、可恢复和断线进度；短且可安全重试的请求可能同步即可。

**L2 (工程层)**：worker 租约过期后旧进程又回来怎么办？
→ 新租约增加版本，提交须匹配当前版本及有效时间；真实外部动作还需要独立幂等。

**L3 (验真层)**：怎么证明平台可靠？
→ 真实创建、子进程退出、重开数据库、重新领取、拒绝旧 worker、取消与事件回放；线上另测并发、配额、身份和外部故障。

## 常见踩坑

- DB 落库和入队无一致性方案。
- 租约过期却接受旧执行结果。
- 把取消、超时或 SSE 结束当副作用已撤销。

## 证据与来源

- [AWS — Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) — 数据库与消息双写故障、重复投递。
- [AWS — Idempotent mutating operations](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel04-bp04.html) — 安全重复提交的设计。
- [Google SRE Workbook — Non-Abstract Large System Design](https://sre.google/workbook/non-abstract-design/) — 容量与约束的工程设计；本文为假设案例。

## 过关标准（掌握门禁）

- [ ] 白板 10 分钟做需求、估算、架构、数据、故障。
- [ ] 运行真实进程退出夹具，核对唯一回执和持久事件。
- [ ] 说明本地原型和生产系统的差距。
