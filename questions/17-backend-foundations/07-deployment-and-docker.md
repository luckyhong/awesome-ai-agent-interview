<!-- question-metadata
---
id: BKE-007
volume: 地基卷
chapter: 后端地基
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
---
-->

# Q7. Agent 服务怎么上线？Docker 镜像、环境变量、健康检查各管什么？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/17-backend-foundations/07-deployment-and-docker.md)

## 30 秒速答

> 镜像固定代码、依赖与运行时；环境配置与秘密独立注入；健康检查区分存活、就绪、启动。API 与 worker 按负载分开部署。灰度前验证兼容性，退出时停止领取新任务并安全处理在途；回滚不只是换旧镜像。

## 原理图解

| 组件 | 发布要求 |
|---|---|
| 镜像 | 依赖锁定、固定 digest、构建可重复；不要把秘密写进层 |
| 配置 | 环境差异可审查、秘密管理与轮换；禁止打印 |
| Startup | 初始化是否完成 |
| Readiness | 目前是否接新请求/任务 |
| Liveness | 是否出现需要重启的不可恢复故障 |

数据库短暂不可用可能使实例不就绪，但不一定要重启整个服务；否则造成重启风暴。Worker 优雅退出：停止领取、延续租约直至安全退出或持久检查点、未完成交给重新领取。租约必须防止旧进程提交。分版本部署时新旧 worker 应理解任务 schema，数据库迁移采用兼容扩展/收缩；回滚也要处理队列消息、状态版本与配置。

## 追问链

**L1 (概念层)**：Docker 等于环境完全一致？
→ 镜像固定运行环境的一部分；CPU 架构、内核、配置、网络和外部依赖仍不同。

**L2 (工程层)**：为什么 readiness 不能等于 liveness？
→ 前者负责接不接活，后者决定要不要重启；依赖故障不一定需要重启。

**L3 (验真层)**：如何验收发版？
→ 真实停止 worker、重新领任务、滚动发布旧客户端、探针、配置和回滚；记录实际结果而非容器启动成功。

## 常见踩坑

- 密钥写进镜像或日志。
- 数据库抖动触发所有 Pod 重启。
- 回滚镜像却不考虑 schema 和任务。

## 证据与来源

- [Docker — Build secrets](https://docs.docker.com/build/building/secrets/) — 构建密钥。
- [Kubernetes — Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/) — 探针职责。
- [Kubernetes — Pod lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/) — 终止流程。

## 过关标准（掌握门禁）

- [ ] 画 API/worker 分开部署图。
- [ ] 分别设计三个探针。
- [ ] 给出优雅停机和回滚故障用例。
