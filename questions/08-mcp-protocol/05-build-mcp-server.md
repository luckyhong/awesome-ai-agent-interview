<!-- question-metadata
---
id: MCP-005
volume: 分轨卷
chapter: MCP 协议与生态
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mcp-005/lab.py
asked_in_interviews: 0
---
-->

# Q5. 怎么开发一个 MCP Server？核心步骤是什么？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/08-mcp-protocol/05-build-mcp-server.md)

## 30 秒速答

> 先从一个小而明确的业务工具做起：设计输入、输出和错误契约，使用匹配协议版本的 SDK 注册工具，按部署环境选择 stdio 或 Streamable HTTP。在真实 Host 验证发现与调用，再补鉴权、超时、监控和版本兼容。

## 原理图解

例：虚构课程目录的只读 `get_course(course_id)`。输入非空且受长度限制；缺失课程返回明确的业务未找到，而不是编一个课程。输出有课程 ID、名称和版本。不要把整个数据库查询能力交给模型。

| 验收层 | 看什么 |
|---|---|
| 业务函数 | 合法、错误类型、缺失、越权 |
| 协议 | SDK 的版本、发现、列表、调用、错误映射 |
| 部署 | stdio 标准输出只走协议，日志走 stderr；HTTP 传输独立鉴权 |
| Host | 能列出并调用、结果关联、超时有界 |
| 上线 | 限流、版本锁定、审计、回滚 |

2026-07-28 版 Streamable HTTP 每请求 POST，响应可为 JSON 或该请求的 SSE 流；stdio 用换行分隔 JSON-RPC。使用版本化 SDK 示例，不把旧版初始化要求复制进新实现。HTTP 授权按规范与业务安全设计；本地 stdio 权限由进程环境与 OS 管控。Lab 先练业务边界，不声称实现标准协议。

## 可运行 Lab

[本地原理实验](../../labs/mcp-005/lab.py)

```bash
python3 labs/mcp-005/lab.py
(cd labs/mcp-005 && python3 test_lab.py)
```

标准库业务契约练习：合法课程、空 ID、未找到、错误类型和身份拒绝；无 SDK、无网络。

## 追问链

**L1 (概念层)**：一个 Server 必须提供 Resource 和 Prompt？
→ 不必。只声明所实现的能力。

**L2 (工程层)**：工具报错该怎么表示？
→ 区分协议/传输失败与工具执行失败；将业务错误映射成 SDK 对应的结果，保留链路 ID，不返回敏感堆栈。

**L3 (验真层)**：如何验收真实兼容性？
→ 记录 SDK 和 Host 的锁定版本、协议版本、实际请求/结果（脱敏）、非法输入与拒绝路径。实验桩不能替代这一步。

## 常见踩坑

- 打印日志到 stdio 协议流。
- 只有正常查询用例。
- 将本地函数测试说成 MCP 互操作测试。

## 证据与来源

- [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) — 版本化规范；原语和传输。
- [MCP Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — 工具发现、调用、参数与错误。
- [MCP transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) — 两种标准传输。
- [Build a server](https://modelcontextprotocol.io/docs/develop/build-server) — 实际 SDK 与 Host 开发入口。

## 过关标准（掌握门禁）

- [ ] 写一个只读工具契约，列出三种失败。
- [ ] 运行本地实验；有条件再用官方 SDK 和 Host 完成实际连通测试。
- [ ] 记录哪些是本地业务验证、哪些才是协议验证。
