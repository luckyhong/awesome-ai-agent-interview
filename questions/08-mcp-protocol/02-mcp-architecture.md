<!-- question-metadata
---
id: MCP-002
volume: 分轨卷
chapter: MCP 协议与生态
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：MCP 原理和传输 25 位作者 / 26 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q2. MCP 的架构组成是怎样的？Host、Client、Server 各自的角色是什么？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/08-mcp-protocol/02-mcp-architecture.md)

国内高频 中 · 国内常见问法：MCP 的客户端和服务端怎么分工？一次调用怎么走完？

## 30 秒速答

> Host 是面向用户、管理模型和权限的应用；Client 是它连接指定 Server 的协议组件；Server 提供能力和结果。一次调用经过发现、选择、授权和执行，结果回到 Host，不能让 Server 直接控制模型。

## 原理图解

课程助手可能有目录 Server 和进度 Server。Host 为各自管理 Client、凭据、工具命名和超时。工具名称相同也应按来源区分，不能把两个 search 混起来。

| 阶段 | 责任 |
|---|---|
| 能力发现 | 2026-07-28 客户端可选调用 `server/discover`；Server 必须支持 |
| 列表 | `tools/list` 获取契约，按页处理 |
| 调用 | Host 校验用户、参数和风险后，Client 发 `tools/call` |
| 结果 | Server 返回内容或错误；Host 决定如何给模型 |

新版版本放在请求元数据，HTTP 还使用协议版本头；若不支持，按返回的支持版本进行兼容处理。2025-11-25 及更早版本才走 `initialize`。两套兼容不能靠盲目重试写操作；旧版和新版结果都需要业务核验。

Tools / Resources / Prompts 常用的交互设计分别偏模型、应用、用户控制，但不是安全强制规则；Host 仍决策真正的交互界面。

![Q2. MCP 的架构组成是怎样的？Host、Client、Server 各自的角色是什么？](../../assets/diagrams/mcp-002-architecture.png)

[可编辑源文件](../../assets/diagrams/mcp-002-architecture.excalidraw)

## 追问链

**L1 (概念层)**：一个 Host 可以连多个 Server？
→ 可以；为不同来源管理各自客户端、凭据和命名。

**L2 (工程层)**：新旧 Server 都要接，如何设计？
→ 固定 SDK 及协议版；用明确的兼容探测，记录版本，验证不支持的错误。不能因升级失败绕过鉴权。

**L3 (验真层)**：目录服务异常，进度服务还在线怎么办？
→ 只提供已核验的部分数据，标出缺失；检查请求关联 ID、服务耗时和失败类型，不把目录旧缓存伪称实时。

## 常见踩坑

- 把 Client 当成 LLM。
- 把连接成功等同于业务成功。
- 不隔离同名工具和不同凭据。

## 证据与来源

- [MCP Architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) — Host、Client、Server 分工。
- [MCP release notes](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — 无状态核心、MRTR 和兼容变更。
- [MCP versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning) — 版本与双时代兼容。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本与本仓库真实面经回流分开。

## 过关标准（掌握门禁）

- [ ] 白板画一次查询的完整链路，区分模型和执行。
- [ ] 解释新版与旧版初始化差别。
- [ ] 设计一个工具同名或协议不兼容的失败回归。
