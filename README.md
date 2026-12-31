<div align="center">

# Awesome AI Agent Interview

**面向 Agent 开发与面试的双语学习路线。理解原理，动手实现，用证据验证。**

[English](README.en.md) · [开始学习](#学习路线) · [题库导航](#题库导航) · [Lab 实验](labs/README.md) · [参与贡献](CONTRIBUTING.md)

<!-- STATS_START -->
![Questions](https://img.shields.io/badge/题目总数-126-blueviolet)
![Categories](https://img.shields.io/badge/分类-20-blue)
![Last Update](https://img.shields.io/badge/最近更新-2026--12--31-green)
<!-- STATS_END -->
![Labs](https://img.shields.io/badge/可运行_Lab-69-teal)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

![Learning map](assets/learning-map.svg)

</div>

适合略懂编程、想学习 Agent 的读者，也适合有客户端、前端、后端经验、需要补齐某个方向的工程师。每道题有速答、原理、追问、出处与过关标准；本地实验不需要模型密钥。

目标不是背出某家公司的答案，而是能独立实现、解释取舍、验证效果。题库不能保证录用。

## 这份仓库里有什么

[学习路线](#学习路线) · [题库导航](#题库导航) · [按岗位分流](docs/LEARNING-PATHS.md) · [实验](labs/README.md)

## 学习路线

**第一次来？** 先做 [五道入门样板](docs/CORE-PILOT.md)，再沿主线学习。如果 Python 字典、函数和异常还不熟，先看 [Lab 环境与第一练](labs/README.md)。

1. **模型地基** · [模型基础、Prompt 与对齐](docs/MODEL-ENGINEERING.md)
   说清 token、采样、注意力、上下文与结构化输出；微调按需深入。
2. **Agent 核心** · [核心架构与工具调用](docs/CORE-MECHANISMS.md)
   画出有界循环、验证调用参数，区分模型建议与执行授权。
3. **检索与记忆** · [知识获取与记忆](docs/KNOWLEDGE-MEMORY.md)
   取有权限的证据、缺证据时弃答、让任务状态可恢复。
4. **可靠执行** · [上下文、评估与安全](docs/RELIABILITY.md)
   建立同题评测、追踪错误，验证权限与失败边界。
5. **系统集成** · [MCP、框架与多 Agent](docs/INTEGRATION.md)
   根据任务和实际收益选协议与框架。
6. **工程与系统设计** · [系统工程与后端](docs/SYSTEM-ENGINEERING.md)
   动手做接口、队列、重试、流式输出和持久恢复。
7. **面试实战** · [独立编码与岗位分轨](docs/INTERVIEW-READINESS.md)
   闭卷写代码、讲真实项目，针对目标岗位模拟追问。

按掌握程度推进，不赶日期。[不同开发背景的补课路径](docs/LEARNING-PATHS.md) 覆盖移动端、前端、后端、QA、数据、运维与初学者。若下周就面试，优先针对目标岗位完成模拟面试，不建议一口气背完 126 题。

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

## 一道题怎么读

1. 先不看解析，用自己的话回答。
2. 看原理，举一个不成立或容易出错的反例。
3. 有 Lab 就先预测结果，再运行、改变一个输入，解释结果为什么变了。
4. 合上答案做追问和过关标准；如使用 AI，记录它帮了什么、哪些由自己验证。

例题：[怎么评估一个 Agent](questions/11-evaluation-observability/01-how-to-evaluate-agents.md)。

## 怎么用

克隆仓库或下载 ZIP。安装 Python 3.11+，在仓库根目录运行：

```bash
python scripts/run_labs.py agt-002 --smoke
```

macOS / Linux 若没有 `python` 命令，改用 `python3`。[全部 Lab 与环境说明](labs/README.md) · [独立编码和模拟面试](docs/INTERVIEW-READINESS.md)。

## 手绘图解

每张题目机制图均有中英文及可编辑源文件。先看 [Agent Loop](assets/diagrams/agt-002-agent-loop.png)、[工具调用](assets/diagrams/tol-001-function-calling.png)、[RAG 链路](assets/diagrams/rag-001-pipeline.png)，或查阅 [完整图解目录](assets/diagrams/README.md)。

## 面经怎么回流

真实读者提交面经与外部公开调研分开统计。目前尚没有读者提交的真实面经，不根据题量推算出现频次。[提交真实面经](interviews/README.md) · [国内高频调研](interviews/china-hot/README.md)。

## 质量怎么保证

- 优先引用官方规范、论文和可核对事实；编辑建议标注边界。核验日期是最近复核，不是永久正确的保证。
- 双语题目、索引、内部链接与本地 Lab 均接受检查；实验通过不等于生产效果或面试通过率。
- [全库发布级验收](docs/RELEASE-AUDIT.md) · [英译进度](docs/TRANSLATION.md) · [更新日志](CHANGELOG.md)。

## 项目结构

`questions` 与 `questions-en`：题目；`labs`：可运行实验；`docs`：完整学习路径与验收；`assets`：图解；`interviews`：面经；`scripts`：校验工具。

## 路线图

- [ ] 完成真实模型与固定版本 SDK 的端到端独立验证。
- [ ] 邀请读者闭卷复测新题，收集真实学习与面试证据。
- [ ] 持续维护来源和国内高频调研。

## 参与贡献

欢迎 [报告错误、提出考点、提交真实面经或完善 Lab](CONTRIBUTING.md)。例子尽量可复现，不发布未经授权的信息。

## License

[MIT](LICENSE) · [luckyhong](https://github.com/luckyhong)
