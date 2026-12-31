# 第一周 · 从 0 到可运行的问答程序

[English](START.en.md) · [项目总设计](README.md) · [30 个单元](CURRICULUM.md)

**当前可学 D01–D05。** 本周构建本地 CLI，模拟响应可完全离线运行；D04 提供可选的模型 REST 接口。它还没有 RAG、业务工具或持久化状态，不能称作已完成的端到端 Agent。


<div align="center">

![D05 第一周收尾架构：CLI、应用校验、固定模型或可选 REST、严格解析及未核验结果](diagrams/week-one.svg)

</div>

这张图是 D05 完成时的实际范围。D01 仅回显，之后逐步加入模型接口、校验和预算。D05 的评测是单独的离线命令，不会在每次问答时自动运行。

## Day 0：准备环境

只需要 [Python 3.11 或更高版本](https://www.python.org/downloads/)；建议安装 [Git](https://git-scm.com/) 记录自己的改动。无需 GPU、模型密钥、付费 IDE、Docker 或额外 Python 依赖。

先在终端检查：

```bash
python --version
git --version
```

如果 macOS/Linux 找不到 python，使用 `python3`；Windows 使用 `py -3`。**下面每条 python 命令都可统一替换为对应解释器**。若使用 Windows，安装后重新打开终端再检查 PATH；不要混用不同 Python 环境。

先试一个小函数：输入字符串，返回包含字符串长度的字典；用标准库 json 序列化它，拒绝空白输入。能自己写、运行并修改后再进入 D01。有编程经验者可直接开始，不会就先了解函数、字典、异常、JSON 和终端目录，不必硬赶进度。

## 创建自己的工程

下载仓库（无 Git 时可在 GitHub 下载 ZIP、解压，再进入相应目录）：

```bash
git clone https://github.com/luckyhong/awesome-ai-agent-interview.git
cd awesome-ai-agent-interview/projects/knowledge-action-agent
python course.py start ../../../my-academy-agent
cd ../../../my-academy-agent
```

目录 `my-academy-agent` 应出现在仓库旁边。它包含独立的 `academy_agent/`、`tests/`、`fixtures/`、`check.py` 和本地进度文件。创建工具拒绝非空目录，绝不会覆盖已有代码。如果提示目录非空，请换新目录名，不要删除原练习。

在自己的目录里运行：

```bash
python check.py D01
```

第一次失败是预期的：starter 故意留下 TODO，这是编程任务而不是安装问题。打开编辑器，跟着 D01 完成函数，重新检查直到 PASS。建议使用 Git 记录独立进度：

```bash
git init
git add .
git commit -m "Start week one"
```

可以在项目目录打开 `progress.md`，记录每天的提交、真实测试结果、错误案例和复习计划；该文件默认被 Git 忽略。

## 五个单元

| 单元 | 实现目标 | 你亲手交付什么 |
| --- | --- | --- |
| [D01](curriculum/D01.md) | 命令行入口 | 输入、回显和错误状态 |
| [D02](curriculum/D02.md) | 可替换模型 | 固定模型接口、成功和失败 |
| [D03](curriculum/D03.md) | 严格解析 | JSON 契约及负例 |
| [D04](curriculum/D04.md) | 有界传输 | 预算、明确拒绝后的重试与未知超时 |
| [D05](curriculum/D05.md) | 第一份评测 | 基线报告、反例和独立挑战 |

每天先实现当天 TODO，再按照教程更新自己工程中 `academy_agent/stage.txt` 中的单个数字，运行 `python check.py D01` 到 `D05` 中相应的命令。验证会累计重跑之前的测试，不修改代码。若有失败，先修复再继续。不要直接跳到 第 5 单元 或用空报告冒充通过。

## 只想看运行结果？

这是与学习路线分开的参考版本，**不记为独立完成**。从仓库的 `projects/knowledge-action-agent/` 目录执行：

```bash
python course.py checkpoint D05 ../../../academy-reference
cd ../../../academy-reference
python -m academy_agent ask --json "课程 A 的证书规则是什么？"
python -m academy_agent evaluate
python check.py D05
```

正常模仿问答为 fixture、verified=false、attempts=1，报告展示固定数据的 8/8 验收而非真实模型能力。D04 真实模型选项不需要开启即可完成本周。

每个 D01–D05 也可以用同样命令创建对应参考 checkpoint，将 D05 换成所需单元，目录名换成一个独立新目录。早期 checkpoint 没有后续功能模块，不会覆盖自己的工作目录；复制代码会失去独立完成的证据，应在进度中标记。

## 排查和学习纪律

| 现象 | 首先检查 |
| --- | --- |
| No module named academy_agent | 当前目录是否为自己的 workspace，而非仓库根目录 |
| Python/py 找不到 | 版本、安装路径和终端是否已重启 |
| NOT YET / NotImplementedError | 当天指定的 TODO 是否实现，是否已正确更新单元数字 |
| JSON 或汉字乱码 | 选 UTF-8 编辑器，验证所用 Python 版本；CLI 自己设置 UTF-8 输出 |
| model_error / invalid_response | 看固定错误分类与测试断言；不要把原始异常、密钥贴到公共 Issue |
| live 模型失败 | 先查账户模型权限、网络、凭证与预算；保留未通过结果，不改为假成功 |

每天先闭卷回忆，读对应面试题，自己实现任务，跑测试，记录关键失败与复盘。遇到困难先展开一级提示，仍不会才看下一级；参考不等于自己的作品。AI 可以协助解释、诊断和审阅；每周独立挑战先不用 AI，再记录帮助层级。

可复现证据见 [本周验收记录](VERIFICATION.md)。当前尚未组织真实读者试学，也未调用付费 API；欢迎提供经脱敏的真实反馈，不提交凭证或个人学习资料。

D05 通过后，在自己的工程继续 [第二周：检索与证据](WEEK2.md)。
