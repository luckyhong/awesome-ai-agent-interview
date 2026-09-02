<div align="center">

# 🤖 Awesome AI Agent Interview

**持续更新的 AI / Agent 开发面试题库 —— 写给正在转型 AI 开发的程序员**

<!-- STATS_START -->
![Questions](https://img.shields.io/badge/题目总数-56-blueviolet)
![Categories](https://img.shields.io/badge/分类-16-blue)
![Last Update](https://img.shields.io/badge/最近更新-2026-09-02-green)
<!-- STATS_END -->

[贡献指南](CONTRIBUTING.md) · [更新日志](CHANGELOG.md) · [信息源追踪](sources/SOURCES.md)

</div>

---

## 这是什么

一份专注 **AI Agent 开发**方向的高频面试题库：LLM 基础、Prompt 工程、Agent 架构设计、多智能体系统、RAG、MCP 协议、主流框架（LangGraph / AutoGen / CrewAI）、Context Engineering、评估与可观测性……

和大多数"面经合集"不一样的地方：

- **不是简单堆砌题目和答案**。每道题先给面试现场能脱口而出的"30 秒速答"，再展开详细解析，讲清楚"为什么这么设计"而不只是"是什么"
- **难懂的概念配图**。Agent Loop、多智能体协作模式、RAG 全链路这类涉及多组件交互的题目，用 Mermaid 图直接画出来，比堆文字好理解
- **国内外资料同步追踪**。见 [sources/SOURCES.md](sources/SOURCES.md)，Anthropic/OpenAI/LangChain 官方博客到国内技术社区面经都在关注范围内
- **持续更新，不是一次性合集**。这个领域框架和最佳实践迭代很快，题库会跟着更新，过时的答案会被标注修订

## 适合谁

从传统开发（后端/前端/客户端/算法）转型做 AI 应用 / Agent 开发的程序员，准备面试，或者想系统补一遍这个方向的知识框架。

## 怎么用

- **按分类刷题**：从 [questions/](questions/) 里挑你薄弱的分类，从上往下过一遍
- **临场突击**：先看每道题的"30 秒速答"，能应付面试基础追问；有空再看"详细解析"和图解建立扎实理解
- **系统学习**：建议顺序 `01 → 02 → 03 → 05 → 07 → 06 → 10 → 08 → 09`，先打基础再进架构和协议

## 题库导航

<!-- INDEX_START -->
| 分类 | 题目数 |
| --- | --- |
| [LLM 基础必备](questions/01-llm-fundamentals/) | 3 |
| [Prompt 工程](questions/02-prompt-engineering/) | 4 |
| [Agent 核心架构](questions/03-agent-fundamentals/) | 6 |
| [Agent 记忆机制](questions/04-agent-memory/) | 3 |
| [工具调用 / Function Calling](questions/05-tool-use-function-calling/) | 4 |
| [多智能体协作系统](questions/06-multi-agent-systems/) | 5 |
| [检索增强生成 RAG](questions/07-rag/) | 5 |
| [MCP 协议与生态](questions/08-mcp-protocol/) | 4 |
| [主流 Agent 框架](questions/09-agent-frameworks/) | 4 |
| [上下文工程 Context Engineering](questions/10-context-engineering/) | 4 |
| [评估与可观测性](questions/11-evaluation-observability/) | 3 |
| [向量数据库与 Embedding](questions/12-vector-db-embedding/) | 3 |
| [微调与对齐](questions/13-fine-tuning-alignment/) | 2 |
| [开放性系统设计题](questions/14-system-design/) | 2 |
| [Agent 安全与红队](questions/15-safety-security/) | 2 |
| [手写代码题](questions/16-coding-challenges/) | 2 |
<!-- INDEX_END -->

> 表格由 [scripts/build_index.py](scripts/build_index.py) 自动生成，不要手动改根 README 里的题目列表。

## 项目结构

```text
awesome-ai-agent-interview/
├── questions/              # 核心题库，按分类组织
│   └── <分类>/
│       ├── README.md       # 自动生成的该分类题目索引
│       └── NN-slug.md      # 单道题目
├── assets/diagrams/        # 独立维护的图解源文件（复杂图先在这里画草稿）
├── templates/               # 新题模板
├── scripts/                 # 索引生成 / 格式校验脚本
├── sources/SOURCES.md       # 追踪的国内外信息源清单
└── CHANGELOG.md             # 每次更新记录
```

## 参与贡献

欢迎提 Issue / PR。新增题目、修正过时答案、补图解都算贡献，具体流程见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## License

[MIT](LICENSE)
