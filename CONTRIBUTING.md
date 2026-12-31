# 贡献指南

[English](CONTRIBUTING.en.md)

这份仓库收的是能拿去面试、也能讲清楚的题。欢迎改错、补题、补图、补 Lab。

## 先看这三份

- 题目长什么样：[templates/question-template.md](templates/question-template.md)
- 文字怎么写：[docs/WRITING-STYLE.md](docs/WRITING-STYLE.md)
- 分类和难度从哪来：各题文件头的 YAML（在 `<!-- question-metadata ... -->` 注释中，需从源码查看）

现在一共 20 个分类，目录在 [questions/](questions/)。

## 改一道已有的题

1. 直接改对应的 markdown。
2. 从源码编辑隐藏元数据中的 `verified_at`，仅在实际复核内容后更新。保留注释起止标记，GitHub 预览直接展示题目标题。
3. 如果是框架或协议变了，在 PR 里写上来源链接。
4. 如果动了题目数量或标题，运行 `python3 scripts/build_index.py`。

## 新增一道题

1. 选一个最贴的分类。都不合适，先开 Issue 商量，不要擅自加第 21 个目录。
2. 复制模板，文件名用 `NN-kebab-case-slug.md`，序号接着该分类现有最大号。
3. 按这个顺序写：30 秒速答、原理图解、追问链、常见踩坑、证据与来源、过关标准。有 Lab 再加 Lab。
4. 运行：

```bash
python3 scripts/build_index.py
python3 scripts/validate_format.py
python3 scripts/check_pilot.py
python3 scripts/check_release.py
python3 scripts/test_quality_checks.py
python3 scripts/run_labs.py --smoke
```

5. 同时补齐英文题目，并将配对注册到 `scripts/check_pilot.py`；提 PR。

核心路径希望保持精。新题最好能说出：它补的是哪一个现有题目讲不清的考点。

## 补一张手绘图

复杂流程优先画白板图，不要只丢一张精致流程图。

1. 改 [scripts/render_diagrams.py](scripts/render_diagrams.py)，或直接改 `assets/diagrams/*.excalidraw`。
2. 导出 PNG，保证中文是画进图片里的。
3. 在题目里按步骤引用这张图。
4. 源文件和 PNG 一起提交。

## 交一份面经

面经是频率信号，不是答案。规则写在 [interviews/README.md](interviews/README.md)。

1. 用 Issue 模板「面经回流」，或按 [interviews/TEMPLATE.md](interviews/TEMPLATE.md) 写进 `interviews/reports/`。
2. 写原题、年月、岗位方向。公司名可以不写。
3. 不要编造任何公司问过什么，也不要整段粘贴无法核对的「真题合集」。
4. 维护者对上已有题之后，才把该题两种语言的 `asked_in_interviews` 加 1。对不上就先讨论要不要新开题。

## 更新国内高频

国内高频页在 [interviews/china-hot/](interviews/china-hot/README.md)。外部统计和读者回流分开，不要把外部作者数写进 `asked_in_interviews`。

1. 平时每 4 周更新一次。春招、秋招可以改成每 2 周。
2. 每次从 main 开分支，开一个 PR。变化记进 [interviews/china-hot/CHANGELOG.md](interviews/china-hot/CHANGELOG.md)，分成新增、升温、降温、来源失效。
3. 新问法先标「观察」。至少两个独立来源，或者连续两次更新都看到，再升到「低」以上。
4. 引用统计数字时写清来源、样本区间和作者数。没有依据的只写「有面经提到」。
5. 别人的题解和配图不复制。面经问法改写后再写。
6. 仓库里不新建定时 workflow。已有的工作日提醒可以顺带看是否到了更新时间。

## 只发现问题、暂时不想改

开 Issue，用「内容纠错」「新题目建议」或「面经回流」。写清文件路径、哪一句有问题、你依据的链接。

## 英译

中英题目同等维护。英译放在 `questions-en/`，文件名和中文原题对齐，并在文首链回原文。进度记在 [docs/TRANSLATION.md](docs/TRANSLATION.md)。新题须同时提交两种语言，证据和实验应一致。

## 质量要求

- 不确定就写不确定，不要编论文、链接或分数。
- 代码要能跑。框架题写明你核对时的版本或日期。
- 外链用还能打开的官方地址。
- 图只给真正绕的题。三句话能讲清的，不必配图。

## 分类速查

| 目录 | 放什么 |
|---|---|
| `01-llm-fundamentals` | 注意力、采样、上下文、幻觉、量化、KV Cache |
| `02-prompt-engineering` | CoT、示例、结构化输出、系统提示 |
| `03-agent-fundamentals` | Agent 定义、循环、ReAct、和 Workflow 的边界 |
| `04-agent-memory` | 工作记忆、短期、长期、遗忘 |
| `05-tool-use-function-calling` | 工具调用、Schema、重试、长任务 |
| `06-multi-agent-systems` | 多 Agent 模式、失败、A2A |
| `07-rag` | 切块、混合检索、重排、排查 |
| `08-mcp-protocol` | MCP 架构、安全、怎么写 Server |
| `09-agent-frameworks` | LangGraph、框架选型、Skills |
| `10-context-engineering` | 上下文管理、按需检索、缓存 |
| `11-evaluation-observability` | 评测、Judge、Trace |
| `12-vector-db-embedding` | 向量库、Embedding、索引 |
| `13-fine-tuning-alignment` | 何时微调、LoRA、对齐 |
| `14-system-design` | 开放设计题 |
| `15-safety-security` | 注入、越权、护栏、隐私 |
| `16-coding-challenges` | 手写循环、校验、裁剪、重试 |
| `17-backend-foundations` | 做 Agent 也要会的后端基础 |
| `18-transition` | 不同出身怎么转 |
| `19-verification` | 项目追问和模拟面试 |
| `20-role-tracks` | FDE、端侧、平台 |
