<div align="center">

# Awesome AI Agent Interview

### 给要去面 AI Agent 岗的软件工程师。题不多，但每道都能讲清楚。

[English](README.en.md) · [学习路线](#学习路线) · [题库导航](#题库导航) · [怎么用](#怎么用) · [面经回流](interviews/README.md) · [国内高频](interviews/china-hot/README.md) · [贡献](CONTRIBUTING.md) · [更新日志](CHANGELOG.md)

<!-- STATS_START -->
![Questions](https://img.shields.io/badge/题目总数-126-blueviolet)
![Categories](https://img.shields.io/badge/分类-20-blue)
![Last Update](https://img.shields.io/badge/最近更新-2026--12--31-green)
<!-- STATS_END -->
![Labs](https://img.shields.io/badge/可运行_Lab-69-teal)
![License](https://img.shields.io/badge/License-MIT-lightgrey)
![Stars](https://img.shields.io/github/stars/luckyhong/awesome-ai-agent-interview?style=flat&color=yellow)

![架构图](assets/architecture.svg)

</div>

这是一份中英双语的面试题库，也是一份可以按顺序学的材料。读者里有写了很多年客户端、前端、后端的人，也有刚开始碰大模型的人。所以术语第一次出现时会解释一句。

**Agent**（智能体）在这里指：模型不只回答问题，还会自己决定下一步要不要查资料、调工具、改计划。  
**RAG**（检索增强生成）指：先从你的资料库里找出相关段落，再让模型根据这些段落回答。  
**MCP**（Model Context Protocol）指：一套让 AI 应用连接外部工具和数据的标准接口。

不承诺看完就能过面试。能做到的是：高频题有答案、有追问、有出处，过时了能被扫出来。

## 目录

- [这份仓库里有什么](#这份仓库里有什么)
- [学习路线](#学习路线)
- [题库导航](#题库导航)
- [一道题怎么读](#一道题怎么读)
- [怎么用](#怎么用)
- [手绘图解](#手绘图解)
- [面经怎么回流](#面经怎么回流)
- [质量怎么保证](#质量怎么保证)
- [项目结构](#项目结构)
- [路线图](#路线图)
- [参与贡献](#参与贡献)
- [License](#license)

## 这份仓库里有什么

| 你想找的 | 去哪 |
|---|---|
| 按顺序学 | 下面的 [学习路线](#学习路线) |
| 按主题刷题 | [题库导航](#题库导航) |
| 不同出身怎么转 | [docs/LEARNING-PATHS.md](docs/LEARNING-PATHS.md) |
| 难题的白板图 | [assets/diagrams/](assets/diagrams/) |
| 能跑的代码 | [labs/](labs/) |
| 交一份真实面经 | [interviews/](interviews/) |
| 看国内面试最近在问什么 | [interviews/china-hot/](interviews/china-hot/) |
| 英文入口和学习路线 | [README.en.md](README.en.md) |
| 2026-12-30 的质量体检 | [docs/ANALYSIS.md](docs/ANALYSIS.md)（历史体检） · [核心样板验收](docs/CORE-PILOT.md) |

和常见「一万道题」的差别很具体：题量封顶大约 150；答案尽量能追到官方文档或论文；一部分题带着能跑的 Lab；每题有核验日期，过期会被脚本标出来。

## 学习路线

首次接触 Agent？建议先完成 [五道核心样板：从决策、工具到检索与评测](docs/CORE-PILOT.md)。每道有独立理解与验收任务，实验不需要付费 API。接下来完成[核心架构与工具调用（12 题、8 个 Lab）](docs/CORE-MECHANISMS.md)，从决策、工具到错误恢复。之后学习 [知识获取与记忆（16 题、11 个 Lab）](docs/KNOWLEDGE-MEMORY.md)。再学习 [上下文、评估与安全（17 题、12 个 Lab）](docs/RELIABILITY.md)。继续学习 [MCP、框架与多 Agent 系统（17 题、8 个专题 Lab + 1 个综合练习）](docs/INTEGRATION.md)，可按基础与出身分流。进入 [系统设计与后端工程（18 题）](docs/SYSTEM-ENGINEERING.md)，通过真实进程退出与持久任务恢复练习。按基础和目标穿插 [模型基础、Prompt 与对齐（19 题）](docs/MODEL-ENGINEERING.md)，提供数值和分层验收练习。最后通过 [面试实战与分轨（27 题）](docs/INTERVIEW-READINESS.md)，独立写代码、证明项目、模拟面试。完整路线在下面。

按这个顺序走。前一段没讲清楚，先别跳到系统设计。

### 1. 零基础概念

先建立直觉，不急着背框架名。

1. [什么是 AI Agent](questions/03-agent-fundamentals/07-what-is-an-agent.md)
2. [自注意力在做什么](questions/01-llm-fundamentals/01-self-attention-mechanism.md)
3. [Token 怎么切](questions/01-llm-fundamentals/04-tokenization-bpe.md)
4. [上下文窗口为什么不能无限大](questions/01-llm-fundamentals/03-context-window-and-long-text.md)
5. [幻觉为什么会出现](questions/01-llm-fundamentals/06-hallucination.md)
6. [Temperature、Top-p 怎么影响输出](questions/01-llm-fundamentals/02-sampling-parameters.md)

这一段的目标：别人说「上下文」「幻觉」「采样」，你知道他在指什么。

### 2. 核心原理

面试里最常被追问的机制。这几道配了手绘图，建议先看图再看字。

1. [Agent Loop](questions/03-agent-fundamentals/02-agent-loop-state-machine.md)
2. [ReAct 和 Plan-and-Execute](questions/03-agent-fundamentals/01-react-vs-plan-and-execute.md)
3. [Function Calling](questions/05-tool-use-function-calling/01-function-calling-mechanism.md)
4. [RAG 整条链路](questions/07-rag/01-rag-pipeline-overview.md)
5. [记忆怎么分层](questions/04-agent-memory/01-memory-hierarchy.md)
6. [MCP 是什么](questions/08-mcp-protocol/01-what-is-mcp.md)
7. [MCP 的 Host、Client、Server](questions/08-mcp-protocol/02-mcp-architecture.md)

这一段的目标：能在白板上把循环、检索、工具调用画出来。

### 3. 工程实战

开始碰会翻车的地方：工具太多、检索不准、上下文越跑越长、缓存没命中。

1. [工具 Schema 怎么写](questions/05-tool-use-function-calling/02-tool-schema-design.md)
2. [RAG 效果差，怎么定位](questions/07-rag/06-rag-troubleshooting.md)
3. [上下文窗口怎么管](questions/10-context-engineering/02-context-window-management.md)
4. [Prompt Caching 什么时候真省钱](questions/10-context-engineering/06-prompt-caching.md)
5. [后端地基](questions/17-backend-foundations/)：HTTP、鉴权、缓存、队列、流式输出
6. [手写代码题](questions/16-coding-challenges/)：先自己写，再对答案

Lab 在 [labs/](labs/)。看懂和跑通之间，隔着一场面试。

### 4. 系统设计与高阶

能把前面的零件装成一个能上线的系统。

1. [怎么评估一个 Agent](questions/11-evaluation-observability/01-how-to-evaluate-agents.md)
2. [多 Agent 什么时候值得上](questions/06-multi-agent-systems/02-when-to-use-multi-agent.md)
3. [Prompt Injection 怎么防](questions/15-safety-security/01-prompt-injection-taxonomy.md)
4. [Guardrails 挡在哪几层](questions/15-safety-security/06-guardrails.md)
5. [设计客服 Agent](questions/14-system-design/01-design-customer-service-agent.md)
6. [设计能操作电脑的 Agent](questions/14-system-design/06-design-computer-use-agent.md)
7. [Agent Skills 和 MCP 的分工](questions/09-agent-frameworks/06-agent-skills.md)

分轨题在 [questions/20-role-tracks/](questions/20-role-tracks/)：FDE、端侧、模型网关、推理优化。按你要面的岗位挑。

### 5. 模拟面试

概念会了，还要经得起追问。

1. [项目深挖](questions/19-verification/01-project-deep-dive.md)
2. [指标怎么验真](questions/19-verification/03-metrics-verification.md)
3. [模拟面试怎么练](questions/19-verification/04-mock-interview-protocol.md)
4. [平时怎么用 AI 编程工具](questions/19-verification/08-ai-coding-tools-daily.md)
5. [现场能用 AI 写代码时怎么查错](questions/19-verification/05-live-coding-with-ai.md)
6. [系统设计被挑战时怎么守](questions/19-verification/06-system-design-defense.md)

练法很土：找人按追问链问你，录音，听自己卡在哪。卡在 L3 的，回去补项目数字，别再背定义。

出身不同，补课顺序不同。iOS、前端、后端、测试、运维、数据，见 [转型分流路径](docs/LEARNING-PATHS.md)。

## 题库导航

<!-- INDEX_START -->
| 分类 | 题目数 |
| --- | --- |
| [LLM 基础必备](questions/01-llm-fundamentals/) | 8 |
| [Prompt 工程](questions/02-prompt-engineering/) | 6 |
| [Agent 核心架构](questions/03-agent-fundamentals/) | 7 |
| [Agent 记忆机制](questions/04-agent-memory/) | 5 |
| [工具调用 / Function Calling](questions/05-tool-use-function-calling/) | 5 |
| [多智能体协作系统](questions/06-multi-agent-systems/) | 5 |
| [检索增强生成 RAG](questions/07-rag/) | 6 |
| [MCP 协议与生态](questions/08-mcp-protocol/) | 5 |
| [主流 Agent 框架](questions/09-agent-frameworks/) | 7 |
| [上下文工程 Context Engineering](questions/10-context-engineering/) | 6 |
| [评估与可观测性](questions/11-evaluation-observability/) | 5 |
| [向量数据库与 Embedding](questions/12-vector-db-embedding/) | 5 |
| [微调与对齐](questions/13-fine-tuning-alignment/) | 5 |
| [开放性系统设计题](questions/14-system-design/) | 6 |
| [Agent 安全与红队](questions/15-safety-security/) | 6 |
| [手写代码题](questions/16-coding-challenges/) | 5 |
| [后端地基](questions/17-backend-foundations/) | 12 |
| [转型卷](questions/18-transition/) | 8 |
| [验真卷](questions/19-verification/) | 8 |
| [分轨卷](questions/20-role-tracks/) | 6 |
<!-- INDEX_END -->

点进分类目录，能看到每题的难度和最近核验日期。

## 一道题怎么读

先看旗舰样板：[怎么评估一个 Agent 系统](questions/11-evaluation-observability/01-how-to-evaluate-agents.md)。

每道题必须有这些内容，实验根据知识点选用，不机械复制模板。验收细则见 [QUALITY-GATE.md](docs/QUALITY-GATE.md)：

| 块 | 干什么 |
|---|---|
| 30 秒速答 | 面试现场先说出口的版本 |
| 原理图解 | 讲为什么这样设计。难题配手绘图 |
| 追问链 L1 到 L3 | 概念、工程、拿项目数字验真 |
| 证据与来源 | 哪句有官方出处，哪句是作者判断 |
| 过关标准 | 合上书能不能讲出来 |

Lab 不是每题都有。有 Lab 的题，先猜一个结果再跑。

## 怎么用

| 你现在的情况 | 建议 |
|---|---|
| 刚开始转 | 按学习路线从第 1 段走到第 5 段 |
| 下周就面试 | 先过第 2 段的图，再把目标岗位相关分类的 30 秒速答过一遍。项目数字提前写下来。国内场次可以先看 [国内高频](interviews/china-hot/README.md) |
| 只补一块短板 | 从题库导航进对应分类。有图的先看图 |

完整路径大约一百二十多题。先把第 2 段讲顺，比把所有分类收藏起来有用。

## 手绘图解

难题配了白板图。PNG 可以直接看，`.excalidraw` 可以再改。完整目录在 [assets/diagrams/README.md](assets/diagrams/README.md)。

学习路线第 2 段先看这几张：

- [Agent Loop](assets/diagrams/agt-002-agent-loop.png)
- [ReAct 和 Plan-and-Execute](assets/diagrams/agt-001-react-vs-plan.png)
- [Function Calling](assets/diagrams/tol-001-function-calling.png)
- [RAG 链路](assets/diagrams/rag-001-pipeline.png)
- [记忆分层](assets/diagrams/mem-001-hierarchy.png)
- [MCP 架构](assets/diagrams/mcp-002-architecture.png)

## 面经怎么回流

面试里真被问到的题，比再多写十道题更有用。交法见 [interviews/README.md](interviews/README.md)：开 Issue，或按模板放进 `interviews/reports/`。

国内公开面经里最近在问什么，见 [国内高频](interviews/china-hot/README.md)。那页的作者数来自外部统计，和读者回流的 `asked_in_interviews` 分开。

维护者按原题映射到已有题目，对上了才给 `asked_in_interviews` 加 1。对不上再讨论要不要新开题。仓库不收录编造的公司面经，`reports/` 现在是空的。

## 质量怎么保证

- 先对官方文档、论文和能核对的面经，再写进题里。
- 证据分成三档：官方一手、真实面经、作者推断。推断会标明。
- 每题有 `verified_at` 和保质期。框架题短，原理题长。用 [scripts/check_freshness.py](scripts/check_freshness.py) 扫描。
- 信息源清单在 [sources/SOURCES.md](sources/SOURCES.md)。改动记在 [CHANGELOG.md](CHANGELOG.md)。

## 项目结构

```
awesome-ai-agent-interview/
├── questions/          题目，按 20 个分类放
├── questions-en/       完整英文题库（20 个分类）
├── interviews/         面经回流，以及国内高频汇总
├── labs/               能跑的小实验
├── assets/diagrams/    手绘图：PNG + Excalidraw 源文件
├── docs/               设计说明、学习路径、本轮分析
├── scripts/            索引、格式检查、保质期、出图
└── sources/            平时盯着的信息源
```

## 路线图

已经做完的：126 题、69 个 Lab、55 张中文图解（全部提供英文版）、面经回流入口、国内高频汇总、英文 README 和 126 道题完整英译。明细在 [CHANGELOG.md](CHANGELOG.md)。

还没做完的：

- [ ] 其余题目英译，进度见 [docs/TRANSLATION.md](docs/TRANSLATION.md)
- [ ] 面经回流仍然空着。国内高频页上的作者数来自外部统计，不能代替读者回流
- [ ] 国内高频按 4 周节奏更新。春招、秋招可以改成 2 周

## 参与贡献

欢迎三类贡献，按有用程度排：你面试里真被问到的题（见 [面经回流](interviews/README.md)）、指出过时或写错的答案、按模板补新题或 Lab。步骤见 [CONTRIBUTING.md](CONTRIBUTING.md)。

觉得有用，点个 Star 就行。这是仓库还在更新的信号。

## License

[MIT](LICENSE)。作者 [luckyhong](https://github.com/luckyhong)。
