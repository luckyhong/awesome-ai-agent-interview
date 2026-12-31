<!-- question-metadata
---
id: MCP-001
volume: 分轨卷
chapter: MCP 协议与生态
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mcp-001/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：25 位作者 / 26 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q1. MCP（Model Context Protocol）是什么？解决了什么问题？

`分轨卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/08-mcp-protocol/01-what-is-mcp.md)

国内高频 中 · 国内常见问法：MCP 底层走什么？本地进程和远程服务有什么差别？

## 30 秒速答

> MCP 是 AI 应用和外部能力之间的开放协议。应用通过统一方式发现、读取和调用 Server 暴露的能力，减少重复适配。它不替模型判断，也不自动授予权限；模型提出调用，应用决定是否执行。

## 原理图解

想象三个不同的课程助手都要查课程目录和学习进度。直接集成可能要维护六个配对适配；共享协议后，理想化为三个客户端适配加两个 Server 适配，即五个。这个计数只描述接口数量，不是工作量或性能：单应用单工具可能直接调用更省事，身份、业务 Schema 和错误语义仍需设计。

| 原语 | 例子 | 作用 |
|---|---|---|
| Tool | 查课程状态 | 执行查询或动作 |
| Resource | 课程说明文档 | 提供可寻址内容 |
| Prompt | 生成学习小结模板 | 提供可复用交互模板 |

2026-07-28 版使用每请求协议元数据，不再要求旧版初始化握手或协议会话；业务仍可有持久状态。不要把无状态协议理解为无状态业务。

## 可运行 Lab

[本地原理实验](../../labs/mcp-001/lab.py)

```bash
python3 labs/mcp-001/lab.py
(cd labs/mcp-001 && python3 test_lab.py)
```

标准库模拟适配数量和调用；预测 6 与 5，并改为一个应用一个工具，得到 1 与 2。不是网络或 MCP SDK 测试。

## 追问链

**L1 (概念层)**：MCP 就是一个模型 API 吗？
→ 不是。它在应用与能力提供方之间；模型 API 是应用与模型之间。

**L2 (工程层)**：三种原语都要实现吗？
→ 按业务声明实际能力即可；查询工具的认证、输入验证与输出处理仍必须独立设计。

**L3 (验真层)**：怎样量化接入价值？
→ 记录新增一个应用/服务所需改动、契约失败率、维护时间，同时计算网关和授权成本；不把适配数量当速度。

## 常见踩坑

- 用 USB-C 类比代替调用链解释。
- 以为 Server 被发现就代表用户授权。
- 把旧版握手和新版请求混成同一协议。

## 证据与来源

- [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) — 版本化规范；原语和传输。
- [MCP release notes](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — 无状态核心、MRTR 和兼容变更。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本与本仓库真实面经回流分开。

## 过关标准（掌握门禁）

- [ ] 画出模型、应用、Server 三层并标出真正执行者。
- [ ] 手算 1×1 与 3×2 的适配个数，说出假设。
- [ ] 说明工具、资源、模板各适合什么场景。
