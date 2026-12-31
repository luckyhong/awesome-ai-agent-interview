<!-- question-metadata
---
id: MCP-003
volume: 分轨卷
chapter: MCP 协议与生态
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：Skill、MCP、Function Calling 边界 47 位作者 / 59 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q3. MCP 和传统的 Function Calling 有什么区别？是替代关系吗？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/08-mcp-protocol/03-mcp-vs-function-calling.md)

国内高频 高 · 国内常见问法：MCP 和 Function Calling 有什么区别？有了 MCP 为什么还要 Skill？

## 30 秒速答

> 不替代。Function Calling 是模型提出结构化调用的接口能力，MCP 是应用与外部服务之间的协议。Host 可以把 MCP 工具描述转换成模型可识别的 Schema，再把模型输出转回 MCP 调用。Skill 补充做事方法，也不替代授权。

## 原理图解

| 层 | 输入与输出 |
|---|---|
| 模型接口 | 工具描述 → 工具名、参数、调用 ID |
| 应用 | 校验参数、权限、审批、路由及结果关联 |
| MCP | 工具列表、调用请求、服务结果 |
| 业务服务 | 数据库查询或业务动作 |

例如 `course_progress(course_id)`：模型只产出意图；应用根据登录用户确定身份，不接受模型在参数里声明别的用户。应用可直接调用内部函数，也可经 MCP Client 连到课程 Server。结果再作为工具消息送模型继续判断。不是每个 MCP Client 都需要 LLM，也不是每次模型工具调用都要经 MCP。

选择一个内部只读函数，先直接调用；要被多类 Host 复用、独立维护，才评估 MCP 与额外成本。模型提供商托管的连接方式可能隐藏中间适配，但权限仍需明确。

![Q3. MCP 和传统的 Function Calling 有什么区别？是替代关系吗？](../../assets/diagrams/mcp-003-vs-function-calling.png)

[可编辑源文件](../../assets/diagrams/mcp-003-vs-function-calling.excalidraw)

## 追问链

**L1 (概念层)**：Skill 和 MCP 怎么区分？
→ Skill 是按需加载的业务方法/资料，MCP 是标准化能力接口；二者可以结合。

**L2 (工程层)**：模型 Schema 和服务 Schema 不一致怎么办？
→ 适配器负责转换并拒绝不支持的参数；以执行端契约为准，不靠模型自动补权限。

**L3 (验真层)**：换模型后如何验收？
→ 跑固定工具选择和参数测试、拒绝越权测试、超时及结果关联测试；记录业务成功率而不仅是 JSON 合法率。

## 常见踩坑

- 宣称用了 MCP 就不需要 Function Calling。
- 直接透传模型提供的身份。
- 把兼容层转换成功视为工具成功。

## 证据与来源

- [MCP Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — 工具发现、调用、参数与错误。
- [MCP Architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) — Host、Client、Server 分工。
- [OpenAI Agents SDK — Tools](https://openai.github.io/openai-agents-python/tools/) — 函数工具及嵌套 Agent 的应用接口。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本与本仓库真实面经回流分开。

## 过关标准（掌握门禁）

- [ ] 画同一查询的本地函数与 MCP 两条调用路径。
- [ ] 说明 Skill、模型工具调用、MCP 的边界。
- [ ] 列出换模型时三项契约和安全测试。
