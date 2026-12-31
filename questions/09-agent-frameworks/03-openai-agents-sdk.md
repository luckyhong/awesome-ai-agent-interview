---
id: FRM-003
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
---

# Q3. OpenAI Agents SDK 有什么特点，和其他框架比核心差异在哪？

`分轨卷` · `难度` ⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

## 30 秒速答

> OpenAI Agents SDK 定位是"轻量级、生产可用的最小化框架"，核心抽象只有几个：Agent（模型+指令+工具的组合）、Handoff（一个 Agent 把任务转交给另一个 Agent 的机制）、Guardrails（输入输出的校验护栏）、Session（跨轮次的对话状态管理），后来又长出了 Sandbox Agent（在隔离工作区里干长任务）、Realtime 语音 Agent 和默认开启的 Tracing。相比 LangGraph 那种通用图编排引擎，它的抽象层级更贴近"Agent 场景本身"而不是通用工作流引擎，学习成本更低、心智模型更直接，代价是灵活性和适用范围不如通用图框架广（更适合相对标准的多 Agent 协作场景，遇到非常规控制流需求时定制空间较小）。

## 原理图解

**一句话**：OpenAI Agents SDK 用少数几个贴近 Agent 场景的抽象来组织多 Agent 协作，核心是 Agent、Handoff、Guardrails 和 Session。

**核心抽象**：

- **Agent**：一个 Agent 实例封装了模型选择、指令（instructions，相当于 System Prompt）、可用工具列表——是最基本的单元
- **Handoff（任务转交）**：允许一个 Agent 在运行过程中把控制权完整转交给另一个 Agent（比如"分诊 Agent 判断用户问题属于退款类，直接把整个对话上下文转交给专职的退款处理 Agent"），转交后续对话由新的 Agent 接管。这是一种比 Supervisor 模式更"轻"的多 Agent 协作方式——不是中心节点持续协调子 Agent，而是控制权直接线性传递
- **Guardrails（护栏）**：在 Agent 执行前后插入校验逻辑，比如输入护栏检查用户请求是否包含不该处理的内容、输出护栏检查生成内容是否符合规范，校验不通过可以提前终止或触发替代逻辑
- **Session（会话）**：跨多轮对话的状态持久化，不用手动拼历史。2026 年这块已经比较完整：SQLite、Redis、SQLAlchemy 等后端可选，还有自动压缩长历史的 compaction session
- **Sandbox Agent / Realtime**：前者在隔离工作区（本地、Docker 或托管环境）里跑文件和命令类的长任务，后者是低延迟语音。核心原语没变，周围的生产件在补齐
- **Tracing**：默认开启，模型调用、工具调用、handoff、guardrail 都记到 OpenAI 的 Traces 面板。注意数据会出到 OpenAI，敏感场景记得关掉敏感数据记录

**Handoff 和 Supervisor 差在哪**：Handoff 更像"接力棒交接"——一个 Agent 完成自己该做的判断后，把后续对话完整交给另一个 Agent，交接之后原 Agent 基本不再参与；Supervisor 模式（详见 [06-multi-agent-systems/01](../06-multi-agent-systems/01-multi-agent-architecture-patterns.md)）里中心节点持续协调、每个子 Agent 完成后结果要回传给 Supervisor 决定下一步。

Handoff 适合"分诊后完全转交给专家处理"这类线性交接场景，Supervisor 适合需要持续统筹多个子任务、汇总多方结果的场景。

**和 LangGraph 的取舍**：LangGraph 提供通用的图编排能力，节点可以是任意逻辑，图结构可以表达几乎任何控制流。OpenAI Agents SDK 的抽象更收敛、更贴合"多个专职 Agent 互相协作处理对话式任务"这个具体场景，好处是新手上手更快、心智负担更小（不需要理解图、边、状态合并这些相对底层的概念），代价是遇到标准抽象覆盖不了的定制需求时，扩展空间不如通用图框架大。

**一个容易被忽略的现状**：这 SDK 到 2026 年底还是 0.x 版本。2026-12-31 再查 PyPI，Python 包 `openai-agents` 最新仍是 0.30.0（12 月 24 日发布）。官方的发版说明写明：版本号是 0.Y.Z，Y 增加时可能包含对公开接口的破坏性变更。所以生产里必须锁版本。TypeScript 版 `@openai/agents` 独立发版。默认走 Responses API，接其他厂商模型要靠 LiteLLM 之类的适配层，官方标注是尽力而为的 beta——说"不锁定厂商"之前先想清楚这一层。

## 追问链

**L1（概念层）**：Guardrails 和工具调用前置校验（见 [05-tool-use-function-calling/04](../05-tool-use-function-calling/04-error-retry-fallback.md)）是同一类机制吗？
→ 思路一样，都是在关键节点插一道独立于模型判断的校验，粒度不同。Guardrails 管宏观的输入输出合规，工具校验管单次调用的参数合法性。SDK 里其实还有一层 tool guardrails，挂在每次工具调用前后——三层可以同时存在。

**L2（工程层）**：只用一家厂商的 SDK，会不会被锁定？
→ 会有一部分。官方 SDK 跟自家模型新特性适配最快，但 Handoff、Session、Tracing 这些抽象用深了，迁移成本就上来了；默认 Responses API、非 OpenAI 模型靠 beta 适配层，也是锁定的具体形态。我的防法是分层：Prompt 和工具的业务逻辑不耦合 SDK 语法，编排层保持薄，真要换只换薄的那层。

**L3（验真层）**：你用它上线过什么？版本锁的哪个？升级踩过什么坑？
→ 说出锁定的版本号，以及锁在哪个文件里。再讲一次升级：从哪个版本升到哪个版本，哪里坏了，是看变更记录发现的还是测试发现的，怎么修的。没升级过，就讲你升级前会检查什么，比如先看破坏性变更记录，再在测试环境跑一遍工具调用和 handoff。0.x 的 SDK 说不出版本号和一次升级经历的，多半只跑过 quickstart。

## 常见踩坑

下面是准备建议，不是面试统计。

- 把 Guardrails 和单次工具参数校验当成同一层。一个管输入输出，一个管这次调用。问问自己能不能说出输入护栏、输出护栏、工具护栏各在什么时候执行。
- 业务逻辑写进 SDK 语法里，版本一变就整段重写。这个 SDK 还在 0.x。假设 SDK 改了 Agent 的写法，数一数你的代码有多少个文件需要跟着改。
- 说上线过，却报不出锁的版本和一次升级踩的坑。不打开配置文件，直接说出项目锁定的版本号。

## 证据与来源

- [OpenAI Agents SDK 官方文档](https://openai.github.io/openai-agents-python/) — 核心原语、Sandbox Agent、Sessions、Tracing 的官方说明。原先引用的 `/beta/v0.html` 是同一份 v0 文档的旧路径
- [OpenAI Agents SDK：发版说明](https://openai.github.io/openai-agents-python/release/) — 版本号 0.Y.Z，Y 增加可能包含破坏性变更。2026-12-31 打开核对
- [OpenAI Agents SDK：Models](https://openai.github.io/openai-agents-python/models/) — 默认使用 Responses API；Any-LLM 和 LiteLLM 适配层是尽力而为的 beta。2026-12-31 打开核对
- [PyPI：openai-agents](https://pypi.org/project/openai-agents/) — 2026-12-31 查到最新版 0.30.0
- [官方文档：Guardrails](https://openai.github.io/openai-agents-python/guardrails/) — 输入/输出/工具三层护栏与并行、阻塞两种执行模式
- [官方文档：Handoffs](https://openai.github.io/openai-agents-python/handoffs/) — handoff 作为工具暴露给模型、input_filter 等细节
- 证据等级：原语与功能为官方一手；版本号与 beta 适配层的提醒来自 2026 年 11–12 月的公开版本记录，选型判断是我自己的。

## 过关标准（掌握门禁）

- [ ] 闭卷说出 Agent、Handoff、Guardrail、Session 各自管什么
- [ ] 能讲清三层护栏和工具前置校验的差别
- [ ] L3 追问能报出版本号和一次升级经历；没上线过就直说
