<!-- question-metadata
---
id: BKE-005
volume: 地基卷
chapter: 后端地基
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-005/lab.py
asked_in_interviews: 0
---
-->

# Q5. Agent 长任务为什么要走消息队列？削峰、重试、死信怎么设计？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/17-backend-foundations/05-message-queue-and-async.md)

## 30 秒速答

> 长任务与连接解耦，创建成功后提供任务 ID，再由 worker 执行。队列吸收突发而不能增加持续供给；至少一次投递需要幂等消费。数据库与消息双写用事务 outbox 或同库任务队列避免丢任务，确认在持久处理后，失败按预算进入可审查状态。

## 原理图解

接入层在同一事务写任务和 outbox（待发布消息）。发布器发送后标记，发送成功但标记失败会重发，因此消费端仍按任务 ID 去重。也可小规模先用数据库任务表本身做队列，减少跨系统双写。

| 故障点 | 结果与防线 |
|---|---|
| DB 已提交，消息没发 | outbox 尚未发送，重新发布 |
| 消息发了，标记丢了 | 重复投递；消费去重 |
| worker 处理完成未 ack | 重新投递；按操作回执对账 |
| worker 卡住 | 租约到期可重领；旧租约不可提交 |
| 错误不可恢复/超预算 | 失败或死信，保留原因；人工审核后才重放 |

RabbitMQ 等 broker 的具体 ack、死信及交付语义依配置；进入 DLQ 并不是永远不会丢的承诺。任务状态、业务副作用与消息确认是三条边界。假设 30/s 到达、20/s 服务持续 60 秒，积压增 600；必须限流或扩供。

![原理图](../../assets/diagrams/bke-005-outbox.png)

[可编辑源文件](../../assets/diagrams/bke-005-outbox.excalidraw)

## 可运行 Lab

[本地实验](../../labs/bke-005/lab.py)

```bash
python3 labs/bke-005/lab.py
(cd labs/bke-005 && python3 test_lab.py)
```

本地 outbox 与重复消费机制夹具，不运行 broker；后续综合 Lab 使用持久任务表。

## 追问链

**L1 (概念层)**：任务存在队列里就可靠了吗？
→ 不能保证业务状态和消息一致。检查持久化、发布、消费、回执与 broker 配置。

**L2 (工程层)**：重复投递怎么处理？
→ 按作用域与操作 ID 查结果，原子写本地效果；远端用幂等契约或对账。

**L3 (验真层)**：怎么验收？
→ 在提交前后、发布后标记前、效果后 ack 前注入故障；核对任务状态、唯一效果与未解决死信。

## 常见踩坑

- DB 与 broker 直接双写无补偿。
- ack 早于持久结果。
- 无限重试或盲目重放死信。

## 证据与来源

- [AWS — Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) — 数据库与消息双写故障、重复投递。
- [RabbitMQ — Consumer acknowledgements](https://www.rabbitmq.com/docs/confirms) — 投递确认和发布确认。
- [RabbitMQ — Dead Letter Exchanges](https://www.rabbitmq.com/docs/dlx) — 死信条件及配置。

## 过关标准（掌握门禁）

- [ ] 画 outbox 原子与非原子边界。
- [ ] 计算积压和队列有界策略。
- [ ] 运行重复投递回执实验。
