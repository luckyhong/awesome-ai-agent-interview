# Awesome AI Agent Interview

面向 AI Agent 开发岗位的开源学习指南与面试题库，涵盖模型基础、Agent 架构、工具调用、RAG、评估、安全和系统设计。

[English](README.en.md) · [快速开始](#快速开始) · [学习路线](#学习路线) · [题库导航](#题库导航) · [贡献指南](CONTRIBUTING.md)

[![CI (main)](https://github.com/luckyhong/awesome-ai-agent-interview/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/luckyhong/awesome-ai-agent-interview/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB) [![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

<!-- STATS_START -->
**126 道题** · 20 个分类 · 69 个 Lab · 55 组双语图解
<!-- STATS_END -->

每道题包含速答、原理、追问、来源与过关标准。部分题目配有可运行的 Python 实验，无需 GPU 或模型 API Key。

<a name="怎么用"></a>

<a name="这份仓库里有什么"></a>

## 快速开始

- **刚接触 Agent**：从 [五道入门题](docs/CORE-PILOT.md) 开始。
- **已有开发经验**：按 [技术背景选择路线](docs/LEARNING-PATHS.md)，补齐薄弱环节。
- **正在准备面试**：直接进入 [独立编码与模拟面试](docs/INTERVIEW-READINESS.md)。
- **想从零搭建项目**：开始 [第一周实战](projects/knowledge-action-agent/START.md)，继续 [第二周实战](projects/knowledge-action-agent/WEEK2.md)、[第三周实战](projects/knowledge-action-agent/WEEK3.md)、[第四周实战](projects/knowledge-action-agent/WEEK4.md)、[第五周实战](projects/knowledge-action-agent/WEEK5.md)、[第六周实战](projects/knowledge-action-agent/WEEK6.md)（D01–D30 本地实战）。

想先花几分钟跑一个 Lab？安装 Python 3.11 或以上版本。已有 Git 就克隆仓库；没有 Git，在本页选择 Code → Download ZIP，解压后在终端进入 `awesome-ai-agent-interview-main`（能看到 `scripts/` 和 `labs/` 的目录），直接执行最后一条命令。

```bash
git clone https://github.com/luckyhong/awesome-ai-agent-interview.git
cd awesome-ai-agent-interview
python3 scripts/run_labs.py agt-002 --smoke
```

Windows 可将最后一行的 `python3` 换成 `py -3`。这个实验展示请求、授权暂停、拒绝和恢复；先预测结果，再运行代码。[实验环境与完整 Lab 列表](labs/README.md)

## Agent 的基本工作方式

<div align="center">

![Agent 执行链路：运行时组织状态和证据、调用模型，在工具执行前校验参数和权限，并将实际结果回填。](assets/agent-runtime.svg)

</div>

图中模型提出工具请求，应用控制实际执行；检索结果和工具响应是待核验的资料，不能授予权限。授权不明时暂停，拒绝时不执行。[Agent Loop 原理](questions/03-agent-fundamentals/02-agent-loop-state-machine.md) · [工具调用](questions/05-tool-use-function-calling/01-function-calling-mechanism.md) · [安全边界](questions/15-safety-security/02-excessive-agency-least-privilege.md)

## 学习路线

1. [模型基础与 Prompt](docs/MODEL-ENGINEERING.md)：Token、采样、上下文、结构化输出；按需深入量化和微调。
2. [Agent 核心与工具调用](docs/CORE-MECHANISMS.md)：决策循环、工具契约、停止和错误恢复。
3. [知识检索与记忆](docs/KNOWLEDGE-MEMORY.md)：检索、重排、引用、状态和知识版本。
4. [上下文、评估与安全](docs/RELIABILITY.md)：任务评测、Trace、权限与失败处理。
5. [MCP、框架与多 Agent](docs/INTEGRATION.md)：协议、编排和系统集成。
6. [后端工程与系统设计](docs/SYSTEM-ENGINEERING.md)：API、队列、流式输出、持久任务与架构取舍。
7. [面试实战与岗位分轨](docs/INTERVIEW-READINESS.md)：独立编程、项目复盘与模拟面试。

可按 [目标岗位](docs/LEARNING-PATHS.md) 调整顺序。微调、推理平台与端侧专题按工作方向深入，不必一次读完所有题。

<a name="项目结构"></a>

## 题库导航

<!-- INDEX_START -->
- **模型与 Prompt**： [LLM 基础必备 (8)](questions/01-llm-fundamentals/README.md) · [Prompt 工程 (6)](questions/02-prompt-engineering/README.md) · [微调与对齐 (5)](questions/13-fine-tuning-alignment/README.md)
- **Agent 核心**： [Agent 核心架构 (7)](questions/03-agent-fundamentals/README.md) · [Agent 记忆机制 (5)](questions/04-agent-memory/README.md) · [工具调用 / Function Calling (5)](questions/05-tool-use-function-calling/README.md) · [上下文工程 Context Engineering (6)](questions/10-context-engineering/README.md)
- **检索与知识库**： [检索增强生成 RAG (6)](questions/07-rag/README.md) · [向量数据库与 Embedding (5)](questions/12-vector-db-embedding/README.md)
- **系统集成**： [多智能体协作系统 (5)](questions/06-multi-agent-systems/README.md) · [MCP 协议与生态 (5)](questions/08-mcp-protocol/README.md) · [主流 Agent 框架 (7)](questions/09-agent-frameworks/README.md)
- **评估与安全**： [评估与可观测性 (5)](questions/11-evaluation-observability/README.md) · [Agent 安全与红队 (6)](questions/15-safety-security/README.md)
- **工程与系统设计**： [后端地基 (12)](questions/17-backend-foundations/README.md) · [手写代码题 (5)](questions/16-coding-challenges/README.md) · [开放性系统设计题 (6)](questions/14-system-design/README.md)
- **面试与岗位**： [转型卷 (8)](questions/18-transition/README.md) · [验真卷 (8)](questions/19-verification/README.md) · [分轨卷 (6)](questions/20-role-tracks/README.md)
<!-- INDEX_END -->

[完整分类索引](questions/README.md) · [英文题库](questions-en/README.md)

## 一道题怎么读

以 [如何评估 Agent](questions/11-evaluation-observability/01-how-to-evaluate-agents.md) 为例：先闭卷回答，再读原理与追问；有 Lab 就预测输出、运行并修改失败条件，最后按过关标准复述。做过题不等于能独立解决问题。

## 手绘图解

每组题目图解均有中英文版本及可编辑源文件：[Agent Loop](assets/diagrams/agt-002-agent-loop.png)、[Function Calling](assets/diagrams/tol-001-function-calling.png)、[RAG](assets/diagrams/rag-001-pipeline.png)、[完整图解索引](assets/diagrams/README.md)。

<a name="质量怎么保证"></a>

## 质量与更新

题目以可核查的规范、官方文档及论文为依据，作者推断单独标注。CI 检查双语结构、索引、内部链接及 Linux、macOS、Windows 上的本地实验。实验结论不代表真实模型或生产环境的效果。

[全库验收报告](docs/RELEASE-AUDIT.md) · [质量规范](docs/QUALITY-GATE.md) · [英译进度](docs/TRANSLATION.md) · [更新日志](CHANGELOG.md)

<a name="面经怎么回流"></a>
<a name="参与贡献"></a>
<a name="路线图"></a>

## 面经与贡献

欢迎 [提交真实面经](interviews/README.md)、[修正题目或补充实验](CONTRIBUTING.md)。[国内高频调研](interviews/china-hot/README.md) 与读者提交的面经分开统计，不将公开转述计作本仓库真实面试记录。

D01–D30 的本地实战已可用；下一步是验证真实模型接入，收集实际读者的学习与面试反馈。

## License

[MIT](LICENSE)
