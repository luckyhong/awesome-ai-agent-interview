# 从一个接口到可恢复的 Agent 服务

[English](SYSTEM-ENGINEERING.en.md) · [总学习路线](../README.md#学习路线) · [上一阶段：系统集成](INTEGRATION.md)

本阶段 18 道题，12 道后端地基、6 道系统设计。重点不是背架构，而是从真实业务约束推导所需组件、验证失败路径和容量假设。没有服务器、显卡或付费模型也能完成核心练习。

## 按已有经验选择入口

| 出发点 | 建议先读 | 最小交付 |
|---|---|---|
| 学生 / 刚学开发 | BKE-001、002、003、009；先补函数、JSON、HTTP 与 SQL | 一个本地任务提交/查询流程，能说清请求与任务的区别 |
| iOS / Android / 前端 | BKE-001、009、010、012 | 进度、断线重连、取消、附件与权限边界；可先写一个简单客户端 |
| 后端 / 全栈 | BKE-003、005、006、007、012 | 条件更新、租约、事务回执、重启恢复；补 Agent 证据与评测 |
| QA / 数据 | BKE-008、009、012、SYS-001/003 | 故障矩阵、真实成功定义与跨身份反例 |
| 平台 / SRE / 高阶 | BKE-011、SYS-004/005、BKE-007/012 | 容量预算、排队与限流、灰度、回滚、故障隔离 |

没有必要每个人按同一速度推进。熟悉的主题用对应题的过关标准闭卷验证；不熟悉的主题先完成本地练习再升级成服务。没有真实上线经历就写明原型范围，不包装成生产业绩。

## 第一段：后端地基

| 机制 | 题目与产物 |
|---|---|
| 接口与身份 | [BKE-001](../questions/17-backend-foundations/01-http-and-api-design.md)、[002](../questions/17-backend-foundations/02-auth-and-security-basics.md)：API 契约和资源授权矩阵 |
| 数据与缓存 | [BKE-003](../questions/17-backend-foundations/03-database-and-indexes.md)、[004](../questions/17-backend-foundations/04-cache-and-redis.md)：数据表、索引、事务范围与缓存失效 |
| 任务运行 | [BKE-005](../questions/17-backend-foundations/05-message-queue-and-async.md)、[006](../questions/17-backend-foundations/06-concurrency-and-rate-limit.md)：双写故障、重复投递、限流与超载 |
| 交互与文件 | [BKE-009](../questions/17-backend-foundations/09-websocket-and-streaming.md)、[010](../questions/17-backend-foundations/10-file-and-object-storage.md)：流式游标、授权上传与核验 |
| 上线与容量 | [BKE-007](../questions/17-backend-foundations/07-deployment-and-docker.md)、[008](../questions/17-backend-foundations/08-observability-logs-metrics-traces.md)、[011](../questions/17-backend-foundations/11-cost-and-capacity-basics.md)：探针、监控、预算、平均在途 |
| 综合 | [BKE-012](../questions/17-backend-foundations/12-backend-system-design-drill.md)：持久任务平台与恢复机制 |

## 第二段：设计六种系统

阅读 [客服](../questions/14-system-design/01-design-customer-service-agent.md)、[代码 Agent](../questions/14-system-design/02-design-coding-agent.md)、[企业知识问答](../questions/14-system-design/03-design-enterprise-knowledge-qa.md)、[成本与延迟](../questions/14-system-design/04-cost-and-latency-optimization.md)、[高并发 LLM](../questions/14-system-design/05-high-concurrency-llm-service.md)、[Computer Use](../questions/14-system-design/06-design-computer-use-agent.md)。每种设计回答下面六件事：

1. 使用者要什么，哪些动作不允许？明确成功、权限与安全门禁。
2. 到达率、服务时间、上下文、模型调用与 token 多少？写出单位、假设及测量计划。
3. 哪些步骤确定，哪些需要模型？把状态、数据流与信任边界画出来。
4. 超时、重复、过期、断线、取消、进程退出时，真实状态如何判定？
5. 如何上线与回滚？列观察指标、评测集、关键失败与容量限制。
6. 改一个输入条件，哪些组件就不再需要？说明简化和扩展的代价。

## 综合实战：持久任务平台（真实退出与恢复）

```bash
python3 labs/bke-012/lab.py
(cd labs/bke-012 && python3 test_lab.py)
```

[本地平台源码](../labs/bke-012/lab.py) · [回归用例](../labs/bke-012/test_lab.py)

SQLite 将任务创建与事件放在同一事务，任务表作为小规模队列。两个独立连接竞争同一任务；真实子进程领取租约并在报告 INSERT 后、提交前退出，重开数据库后任务仍 running，报告数为 0。过期后新 worker 领取，版本递增；旧 worker 无法提交；新 worker 成功提交时本地报告、事件和终态同一事务完成，重试返回同一回执。没有网络、模型 API 或真实邮件/订单。

| 验收 | 必须观察到 |
|---|---|
| 同用户同键同参数提交 | 同任务 ID；改参数冲突 |
| 不同身份使用相同键 | 两个独立任务；跨身份查询拒绝 |
| 两连接竞争 | 一个租约有效 |
| 子进程在事务中退出 | 持久任务仍在，未提交的报告被回滚 |
| 过期回收与旧 worker 返回 | 旧提交被拒，新提交一次 |
| 取消与完成竞争 | 未提交可取消；已经完成不能谎报撤回 |
| 事件断线补发 | 只返回属于当前身份、游标之后的事件 |
| 重试预算耗尽 | failed，不无限领取 |

**逐级扩展**：先用本地 CLI 读懂测试，再自行增加带真实认证的 HTTP API、SSE 流和 UI；独立验证游标保留、慢客户端、真实取消与事件重放。接着用支持幂等的外部工具与可选真实模型，加入提交后回执丢失的故障和独立对账。在多实例部署前测试共享时间/租约、事务隔离、权限、队列上限和吞吐。这个 Lab 证明的是本地事务行为，不证明真实网络、分布式 exactly-once、生产安全或模型质量。

## 模拟面试：15 分钟白板

假设日活 1 万、人均 5 个任务，任务平均 90 秒，要求断线可续；基于 BKE-011 给出估算。再抽一个变化：任务变成 3 秒、模型额度减半、所有用户必须审批、数据来自不同租户、某依赖断开。重新回答前面的六件事。提交架构图、关键状态表、容量草稿和真实测试记录。验收者应改变一个条件，而不是要求背标准答案。
