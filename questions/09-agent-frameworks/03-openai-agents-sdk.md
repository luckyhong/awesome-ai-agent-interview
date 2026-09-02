# Q3. OpenAI Agents SDK 有什么特点，和其他框架比核心差异在哪？

`难度` ⭐⭐ · `标签` #框架 #OpenAI · `更新` 2026-09-02 · `来源` 国外（OpenAI）

## 30 秒速答

> OpenAI Agents SDK 定位是"轻量级、生产可用的最小化框架"，核心抽象只有几个：Agent（模型+指令+工具的组合）、Handoff（一个 Agent 把任务转交给另一个 Agent 的机制）、Guardrails（输入输出的校验护栏）、Session（跨轮次的对话状态管理）。相比 LangGraph 那种通用图编排引擎，它的抽象层级更贴近"Agent 场景本身"而不是通用工作流引擎，学习成本更低、心智模型更直接，代价是灵活性和适用范围不如通用图框架广（更适合相对标准的多 Agent 协作场景，遇到非常规控制流需求时定制空间较小）。

## 详细解析

**核心抽象**：

- **Agent**：一个 Agent 实例封装了模型选择、指令（instructions，相当于 System Prompt）、可用工具列表——是最基本的构建单元
- **Handoff（任务转交）**：允许一个 Agent 在运行过程中把控制权完整转交给另一个 Agent（比如"分诊 Agent 判断用户问题属于退款类，直接把整个对话上下文转交给专职的退款处理 Agent"），转交后续对话由新的 Agent 接管。这是一种比 Supervisor 模式更"轻"的多 Agent 协作方式——不是中心节点持续协调子 Agent，而是控制权直接线性传递
- **Guardrails**：在 Agent 执行前后插入校验逻辑，比如输入护栏检查用户请求是否包含不该处理的内容、输出护栏检查生成内容是否符合规范，校验不通过可以提前终止或触发替代逻辑
- **Session**：处理跨多轮对话的状态持久化，让开发者不需要手动管理每一轮对话历史的拼接

**设计哲学上的差异**：相比 LangGraph 提供通用的图编排能力（节点可以是任意逻辑，图结构可以表达几乎任何控制流），OpenAI Agents SDK 的抽象更收敛、更贴合"多个专职 Agent 互相协作处理对话式任务"这个具体场景，好处是新手上手更快、心智负担更小（不需要理解图、边、状态合并这些相对底层的概念），代价是遇到标准抽象覆盖不了的定制需求时，扩展空间不如通用图框架大。

**Handoff vs Supervisor 模式的差异**：Handoff 更像"接力棒交接"——一个 Agent 完成自己该做的判断后，把后续对话完整交给另一个 Agent，交接之后原 Agent 基本不再参与；Supervisor 模式（详见 [06-multi-agent-systems/01](../06-multi-agent-systems/01-multi-agent-architecture-patterns.md)）里中心节点持续协调、每个子 Agent 完成后结果要回传给 Supervisor 决定下一步。Handoff 适合"分诊后完全转交给专家处理"这类线性交接场景，Supervisor 适合需要持续统筹多个子任务、汇总多方结果的场景。

## 面试官可能追问

- 追问 1：Guardrails 和之前提到的工具调用前置校验（参考 [05-tool-use-function-calling/04](../05-tool-use-function-calling/04-error-retry-fallback.md)）是同一类机制吗？（答题方向：思路上相似，都是"在关键节点插入独立于模型判断之外的校验"，但 Guardrails 通常作用于更宏观的输入/输出层面（比如整体对话内容是否合规），而工具调用校验更聚焦于单次具体调用的参数合法性，两者可以同时存在、作用于不同粒度）
- 追问 2：只用一个框架的 SDK，会不会被厂商锁定（vendor lock-in）？（答题方向：是一个需要权衡的问题——厂商官方 SDK 通常和该厂商模型的新特性适配最快、文档最完善，但深度使用其特有抽象（如 Handoff）会增加迁移到其他框架/模型厂商的成本；工程上可以通过在业务逻辑和框架特定代码之间保持一定的分层（比如核心 Prompt/工具逻辑不深度耦合框架特有语法）来降低锁定风险）

## 参考资料

- [OpenAI Agents SDK 官方文档](https://openai.github.io/openai-agents-python/) — 核心概念与设计说明
