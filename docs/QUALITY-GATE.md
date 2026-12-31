# 内容质量门禁

本规范已用于五道核心样板和完整的 Agent 核心架构、工具调用、RAG、Embedding、Memory、Context Engineering、评估与可观测性、Agent 安全、MCP、Agent 框架、多智能体、系统设计、后端地基、LLM 基础、Prompt 工程、微调与对齐十六章，以及手写代码、转型、验真和岗位分轨四章。机器负责结构和可复现检查；技术读者与真实学习者负责判断内容是否讲透。不能因为 CI 通过就声称通过了真实面试。

## 编辑原则

| 检查项 | 通过的表现 | 不通过的例子 |
|---|---|---|
| 正确与边界 | 可追溯事实，声明假设和反例，区分官方机制与建议 | 厂商示例阈值当行业规定 |
| 由浅入深 | 首次出现术语即解释，给出具体任务，再解释实现 | 新手被迫先背框架名 |
| 口述 | 30 秒结论、关键机制、边界；扩展留给追问 | 把完整原理段塞进速答 |
| 图解 | 决策、权限和退出分支与正文一致；移动端清晰 | 审批画到副作用之后 |
| 实践 | 可预测结果、可观察反例、自检、实验局限 | 只有正常路径；把模型桩当实测 |
| 面试迁移 | 给未知场景、代码或设计任务，用自己的数据解释 | 背原题答案就算掌握 |
| 表达 | 用准确自然的语言，技术判断有依据，中英一致 | 虚构个人经历，泛化面试官评价 |

题型可以不同：概念题适合辨析，机制题适合画图，工程题适合小型验证，系统设计题适合约束和取舍。保留一致的导航与 ID，不强求同样字数或每题都有 Lab。

## 实验标识

- **原理实验**：标准库、固定排名、模拟数据或模型桩，展示一个机制。
- **工程练习**：给接口、边界与测试，让读者独立写实现。
- **综合实战**：实际接入可替换的模型、工具或数据，记录环境、版本、评测集、失败与重复运行。测试仍不等于生产使用。

实验应写明预期、实际观察及不能证明什么。复现时不需要外部付费服务，除非单独注明并提供可选适配。

## 验收流程

1. 确认 baseline 提交、核验范围、语言配对、术语与事实清单。
2. 运行格式校验、索引、Lab 自检与样板双语言检查；阅读实际 diff，避免未指定题目改动。
3. 对每题新增至少一个有意义的反例或独立任务，检查权限、失败、空输入等适用边界。
4. 编辑复核：逐条核实关键陈述，图文/代码一致，人工口述计时和离线判断。自检只说明覆盖的用例通过。
5. 邀请真实学习者闭卷做变体，记录误解、求助和复测结果。没有参与者时显式标记「未验证」，不进入面经回流，不创造评分数据。

## 题目首屏

机器元数据放在文件开头的 `<!-- question-metadata ... -->` 注释内，保留原 YAML 分隔符。从 GitHub 的 Code / Raw 视图编辑，Preview 直接展示题目标题、简短标签和速答。中文和英文文件使用同一格式；旧式 YAML 可由 `scripts/migrate_frontmatter.py` 原样迁移。索引和核验日期不得因排版迁移而改变。

## CI 与报告

```bash
python3 scripts/validate_format.py
python3 scripts/check_pilot.py
python3 scripts/check_release.py
python3 scripts/test_quality_checks.py
python3 scripts/build_index.py
python3 scripts/check_freshness.py
python3 scripts/run_labs.py --smoke
```

索引仅根据题目真实的核验日期生成，不应随运行日期或时区变更。每周 freshness workflow 只报告时效问题，并不自动修改题目、开启 PR 或更改面经计数。

PR 说明格式：基线、题目 ID、修正的事实或教学问题、运行命令和实际结果、未通过或未测事项。记录读者反馈的范围；未经确认的面经和通过率一律不得补造。

## 当前样板

入门五道：AGT-007、AGT-002、TOL-001、RAG-001、EVL-001（[中文](CORE-PILOT.md) / [English](CORE-PILOT.en.md)）。进阶两章：Agent 核心架构与工具调用 12 题（[中文](CORE-MECHANISMS.md) / [English](CORE-MECHANISMS.en.md)）。重叠三题，再进阶：[知识获取与记忆](KNOWLEDGE-MEMORY.md) / [English](KNOWLEDGE-MEMORY.en.md)（16 题）。可靠性进阶：[中文](RELIABILITY.md) / [English](RELIABILITY.en.md)（17 题，包含 EVL-001）。系统集成：[中文](INTEGRATION.md) / [English](INTEGRATION.en.md)（17 题，含分层学习与综合 Lab）。系统与后端：[中文](SYSTEM-ENGINEERING.md) / [English](SYSTEM-ENGINEERING.en.md)（18 题，真实本地进程退出恢复实验）。模型工程：[中文](MODEL-ENGINEERING.md) / [English](MODEL-ENGINEERING.en.md)（19 题，数值实验与分层验收）。面试实战与分轨：[中文](INTERVIEW-READINESS.md) / [English](INTERVIEW-READINESS.en.md)（27 题）。合计二十章 126 对纳入双语结构与路径检查。没有真实学习者数据，不能把结构通过当作面试能力评分。

发布级验收见 [RELEASE-AUDIT.md](RELEASE-AUDIT.md)。两套目录与根索引由同一脚本生成，检查全部内链、双向语言跳转、配对引用和 Lab/图解清单；这些不替代真实学习者或真实模型验证。
