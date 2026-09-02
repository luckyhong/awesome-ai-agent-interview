# 贡献指南

这个项目的目标是维护一份**持续更新、可信赖**的 AI / Agent 开发面试题库。欢迎任何形式的贡献：新增题目、修正答案、补充图解、反馈过时内容。

## 贡献方式

### 1. 新增一道题目

1. 确定分类：查看 [questions/](questions/) 下的 16 个分类目录，选一个最贴切的；如果都不合适，欢迎在 Issue 里提议新分类
2. 复制 [templates/question-template.md](templates/question-template.md) 到目标目录，按 `NN-kebab-case-slug.md` 命名（`NN` 是该分类下的两位数序号，接着现有最大编号往后排）
3. 按模板结构填写：30 秒速答 → 详细解析 → 图解（可选）→ 追问 → 参考资料
4. 运行 `python3 scripts/build_index.py` 自动刷新各分类 README 和根目录的题目索引/计数
5. 提 PR

### 2. 修正/更新已有题目

直接编辑对应文件，在题目头部的 `更新` 字段改成今天的日期。如果是因为官方文档/框架版本变化导致答案过时，请在 PR 描述里注明信息来源。

### 3. 只是发现问题，不想自己写

开一个 Issue，用 `新题目建议` 或 `内容纠错` 模板，写清楚题目和你了解的背景，会有人跟进补全。

## 内容质量要求

- **诚实**：不确定的内容标注"待验证"，不要为了显得完整而编造细节
- **可复现**：涉及代码/命令的，确保能跑通，标注版本号（框架迭代快，版本号很重要）
- **来源可追溯**：参考资料给真实链接，不是"据说""网上有人说"
- **图解只在真正需要时加**：不是所有题目都需要画图，讲清楚概念、涉及多个组件交互/状态流转的题目才值得画

## 分类速查

| 目录 | 覆盖范围 |
| --- | --- |
| `01-llm-fundamentals` | LLM 基础：Transformer、Tokenization、采样参数、上下文窗口 |
| `02-prompt-engineering` | Prompt 设计模式、Few-shot、CoT、结构化输出 |
| `03-agent-fundamentals` | Agent 核心概念：ReAct、Plan-and-Execute、Reflexion、状态机 |
| `04-agent-memory` | 短期/长期记忆、记忆压缩、遗忘策略 |
| `05-tool-use-function-calling` | Function Calling、工具选择、Schema 设计、错误重试 |
| `06-multi-agent-systems` | 多智能体协作模式、Supervisor、通信协议 |
| `07-rag` | 检索增强生成、Chunking、混合检索、Rerank |
| `08-mcp-protocol` | Model Context Protocol 协议细节与生态 |
| `09-agent-frameworks` | LangGraph / AutoGen / CrewAI / OpenAI Agents SDK 等对比 |
| `10-context-engineering` | 上下文工程：窗口管理、压缩、注入攻击防御 |
| `11-evaluation-observability` | Agent 评估指标、Trace、可观测性工具链 |
| `12-vector-db-embedding` | 向量数据库选型、Embedding 模型、索引算法 |
| `13-fine-tuning-alignment` | 微调方法、RLHF/DPO、对齐 |
| `14-system-design` | 开放性系统设计题（"设计一个 XXX Agent 系统"） |
| `15-safety-security` | Prompt 注入、越权工具调用、红队测试 |
| `16-coding-challenges` | 手写代码题：简易 Agent Loop、Function Calling 解析器等 |

感谢每一位贡献者，让这份题库对更多转型 AI 开发的程序员有用。
