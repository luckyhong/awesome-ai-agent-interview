<!-- question-metadata
---
id: MCP-004
volume: 分轨卷
chapter: MCP 协议与生态
tracks: [agent, 应用]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mcp-004/lab.py
asked_in_interviews: 0
---
-->

# Q4. 接入第三方 MCP Server 有哪些安全风险？怎么防范？

`分轨卷` · `难度` ⭐⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/08-mcp-protocol/04-mcp-security-risks.md)

## 30 秒速答

> 外部 Server 返回的描述、内容和错误都不等于信任或授权。先审来源与版本，再按工具、调用身份和数据范围设最小权限。高风险动作在实际执行前独立核验。即便工具标成只读，也要以服务端权限及行为为准。

## 原理图解

先划两条边界：本地 stdio Server 是进程，能接触什么取决于操作系统和沙箱；远程 Server 是网络服务，能接收什么取决于传输、凭据和数据出境策略。供应链、注入、权限扩大、日志泄露都要考虑。

| 观察 | 独立防线 |
|---|---|
| 工具目录改变 | 固定受信部署版本；比较契约、重新审批新的能力 |
| 工具同名 | 用服务身份和工具全名路由 |
| OAuth 凭据 | 检查受众、有效期、作用域；禁止 token 透传 |
| 返回内容包含操作请求 | 仅当数据处理；不进入授权源 |
| 本地进程权限过大 | 用受限账户、文件和网络策略；禁传不必要秘密 |

2026-07-28 协议的工具列表可以缓存；缓存键不能只用 URL，至少要考虑身份、授权范围和能力版本。执行时仍要重新核验。OAuth 通过也不意味着某个写动作已获得业务批准。参见 [SEC-002](../15-safety-security/02-excessive-agency-least-privilege.md)。

## 可运行 Lab

[本地原理实验](../../labs/mcp-004/lab.py)

```bash
python3 labs/mcp-004/lab.py
(cd labs/mcp-004 && python3 test_lab.py)
```

离线模拟目录缓存与授权，不访问真实账户、不实现 OAuth。对两个身份、错误受众和目录版本做反例。

## 追问链

**L1 (概念层)**：Server 上的 readOnly 标记是安全承诺吗？
→ 只是提示，不能代替独立授权与实际权限。

**L2 (工程层)**：目录变更后老审批还有效？
→ 如果契约或风险范围改变，重新评估；不得用旧确认放行新动作。

**L3 (验真层)**：怎么证明隔离？
→ 使用两个虚构身份和不同目录版本，测试跨身份、错误受众、缓存污染、未知高风险工具，观察实际写次数为零。

## 常见踩坑

- 把工具描述当高优先级指令。
- 用同一高权凭据给所有 Server。
- 仅在目录发现时鉴权，执行不复核。

## 证据与来源

- [MCP Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) — HTTP 授权与令牌受众要求。
- [MCP Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — 工具发现、调用、参数与错误。
- [MCP release notes](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — 无状态核心、MRTR 和兼容变更。

## 过关标准（掌握门禁）

- [ ] 分别列出本地进程与远程服务的信任边界。
- [ ] 画出可信审批与真正执行的位置。
- [ ] 跑 Lab，解释为什么不同租户不可共享缓存。
