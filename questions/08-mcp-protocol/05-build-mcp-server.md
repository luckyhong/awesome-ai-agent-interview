<!-- question-metadata
---
id: MCP-005
volume: 分轨卷
chapter: MCP 协议与生态
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-29
half_life_days: 180
asked_in_interviews: 0
---
-->

# Q5. 怎么开发一个 MCP Server？核心步骤是什么？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-29 核验

## 30 秒速答

> 核心步骤：① 选一个官方 SDK（Python / TypeScript 等都有官方实现），初始化一个 Server 实例；② 定义要对外暴露的能力——**Tools**（可执行的动作，需要写清楚功能描述和参数 JSON Schema）、**Resources**（可读取的数据）、**Prompts**（可复用的模板），每一项都要注册到 Server 上；③ 实现每个 Tool 对应的真实业务逻辑（查数据库、调 API 等）；④ 选择传输方式启动服务——本地工具通常用 stdio（标准输入输出，进程间通信），远程服务用基于 HTTP 的传输；⑤ 在 Host 应用（如支持 MCP 的客户端）的配置里注册这个 Server，连接后就能被模型使用。工程上的重点不在协议本身（SDK 已经封装好了），而在**工具描述和参数 Schema 写得够不够清楚**——这直接决定模型能不能正确使用你的 Server。

## 原理图解

**第一步：初始化 Server**。官方提供了多语言 SDK（Python、TypeScript 等），封装了协议层的消息收发。现行规范（2026-07-28）已经取消 initialize 握手和协议会话：每个请求自带协议版本和客户端能力，能力发现走 `server/discover`。老教程里的握手流程是 2025 版的，别照着写。初始化时声明 Server 的名称、版本，以及它支持哪些能力类别（Tools / Resources / Prompts）。

**第二步：定义并注册能力**。这是最需要认真对待的一步：

- **Tools**：每个工具要提供工具名、一段自然语言描述（说明这个工具做什么、什么时候该用它）、以及参数的 JSON Schema（字段名、类型、必填项、枚举取值）。**这部分内容会直接进入模型的上下文，是模型判断"要不要用、怎么用"的唯一依据**——写得含糊或者和实际行为不符，模型就会用错。工具设计的具体原则完全适用于这里，详见 [05-tool-use-function-calling/02](../05-tool-use-function-calling/02-tool-schema-design.md)
- **Resources**：对外暴露的可读取数据，用 URI 标识（比如 `file:///path/to/doc` 或自定义 scheme），Host 可以列出有哪些 Resource、按 URI 读取具体内容
- **Prompts**：预定义的参数化 Prompt 模板，方便用户/应用复用这个 Server 提供的标准化交互模式

**第三步：实现业务逻辑**。每个 Tool 注册时绑定一个处理函数，接收模型传来的参数，执行真实操作（查数据库、调用第三方 API、读写文件），返回结果。这一层和普通的后端开发没有本质区别，重点是**做好参数校验和错误处理**——不要假设模型传来的参数一定合法，校验失败时返回清晰的错误信息让模型能自我纠正（详见 [05-tool-use-function-calling/04](../05-tool-use-function-calling/04-error-retry-fallback.md)）。

**第四步：选择传输方式**：

- **stdio（标准输入输出）**：Server 作为一个本地子进程运行，通过标准输入输出和 Host 通信。适合需要访问本地资源的工具（文件系统、本地数据库、本地命令行工具），部署简单（Host 直接启动这个进程即可），没有网络暴露面
- **Streamable HTTP**：Server 作为独立的网络服务运行，Host 通过 HTTP 连接。适合多个 Host 共享或云端部署。现行规范（2026-07-28）下远程 Server 是无状态的，能像普通 HTTP 服务一样扩；授权走 OAuth 2.1，动态客户端注册（DCR）已经弃用，新实现用 Client ID Metadata Documents，这块别照老教程写

**第五步：在 Host 里注册使用**。在支持 MCP 的 Host 应用配置里声明这个 Server（stdio 方式通常是配置启动命令，HTTP 方式是配置服务地址），Host 启动时建立连接并做能力发现，之后 Server 提供的 Tools 就会出现在模型可用的工具列表里。

**实践中最容易踩的坑**：

1. **工具描述写得太简略**：只写"查询用户信息"，没说清楚支持哪些查询条件、有什么限制（比如只支持查最近 90 天的数据），模型就会在不适用的场景下错误地调用它
2. **返回内容不加处理**：直接把第三方 API 的原始 JSON 响应整个返回给模型，里面大量无关字段会占满上下文、干扰模型提取真正有用的信息。应该提取关键字段、用简洁的结构化格式返回
3. **忽视权限边界**：MCP Server 拿到的权限就是它能做的事情的上限，开发时应该遵循最小权限原则，不要为了"以后可能用得上"而申请过宽的权限（详见 [04-mcp-security-risks.md](04-mcp-security-risks.md)）

## 追问链

**L1（概念层）**：什么能力做成 Tool，什么做成 Resource？
→ 模型主动决定要不要执行的，做 Tool；应用预先加载给模型读的背景材料，做 Resource。「查数据库」两种都行，取决于你想让模型自己决定查，还是应用先查好喂给它。细节见 [02-mcp-architecture.md](02-mcp-architecture.md)。

**L2（工程层）**：一个 Server 做大而全还是小而专？
→ 小而专。一个 Server 聚焦一个领域，权限边界好收、能被不同 Host 按需组合。做大而全的代价很具体：工具数量涨上去，模型选择准确率掉下来（见 [05-tool-use-function-calling/03](../05-tool-use-function-calling/03-too-many-tools.md)），描述还白吃上下文。我自己的经验是单个 Server 控制在十来个工具以内，超了就拆。

**L3（验真层）**：你写过的 Server 有几个工具？被哪个 Host 接过？模型调用错过吗，怎么改的？
→ 报得出工具数、接入方和一次真实的描述返工（比如把「查询用户信息」改成带条件和限制的说明后选错率降了多少），才算真写过并被人用过。只跑通过官方示例的，面试官问到返回内容怎么裁剪就答不上来了。

## 常见踩坑

- 工具描述只写「查询用户信息」，不写条件和限制，模型会在不适用的场景调用它。
- 把第三方接口的原始 JSON 整段返回，无关字段占满上下文。
- 为了以后可能用得上，给 Server 申请过宽的权限。

## 证据与来源

- [MCP 官方文档 — Server 开发指南](https://modelcontextprotocol.io/docs/develop/build-server) — 官方给出的 Server 开发流程
- [MCP 官方 SDK 仓库](https://github.com/modelcontextprotocol) — 各语言 SDK 与示例 Server
- [MCP 官方博客 — The 2026-07-28 Specification](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — 现行规范；新写的远程 Server 按无状态版做，授权走 OAuth 2.1，动态客户端注册（DCR）已弃用、新实现用 Client ID Metadata Documents
- 证据等级说明：开发流程与规范版本为官方一手；工具数量上限是我自己的经验值，属作者推断

## 过关标准（掌握门禁）

- [ ] 亲手写过一个 Server 并在真实 Host 里调通过
- [ ] 说得出 stdio 与 Streamable HTTP 各适合什么场景
- [ ] L3 追问能讲一次工具描述返工的真实经历
