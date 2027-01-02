# 第一周 · 从 0 到可运行的问答程序

[English](START.en.md) · [项目总设计](README.md) · [30 个单元](CURRICULUM.md)

**第一周：D01–D05。** 本周构建本地 CLI，模拟响应可完全离线运行；D04 提供可选的模型 REST 接口。它还没有 RAG、业务工具或持久化状态，不能称作已完成的端到端 Agent。


<div align="center">

![D05 第一周收尾架构：CLI、应用校验、固定模型或可选 REST、严格解析及未核验结果](diagrams/week-one.svg)

</div>

这张图是 D05 完成时的实际范围。D01 仅回显，之后逐步加入模型接口、校验和预算。D05 的评测是单独的离线命令，不会在每次问答时自动运行。

## Day 0：准备环境

只需要 [Python 3.11 或更高版本](https://www.python.org/downloads/)；建议安装 [Git](https://git-scm.com/) 记录自己的改动。无需 GPU、模型密钥、付费 IDE、Docker 或额外 Python 依赖。

先在终端检查：

```bash
python --version
```

如果 macOS/Linux 找不到 python，使用 `python3`；Windows 使用 `py -3`。**下面每条 python 命令都可统一替换为对应解释器**。若使用 Windows，安装后重新打开终端再检查 PATH；不要混用不同 Python 环境。

Git 是可选的；只有选择克隆或记录提交时才需要运行 `git --version`。

先试一个小函数：输入字符串，返回包含字符串长度的字典；用标准库 json 序列化它，拒绝空白输入。能自己写、运行并修改后再进入 D01。有编程经验者可直接开始，不会就先了解函数、字典、异常、JSON 和终端目录，不必硬赶进度。

## 创建自己的工程

选择一个下载方式。在你有写入权限的文件夹中打开终端（例如自己的 Documents）；如果路径含空格，用引号包住路径。

**Git 方式**

```bash
git clone https://github.com/luckyhong/awesome-ai-agent-interview.git
cd awesome-ai-agent-interview/projects/knowledge-action-agent
```

**ZIP 方式（不需要 Git）**

打开 [仓库主页](https://github.com/luckyhong/awesome-ai-agent-interview)，在 GitHub 选择 Code → Download ZIP，解压。假设终端位于解压目录的上一层：

```bash
cd awesome-ai-agent-interview-main/projects/knowledge-action-agent
```

如果解压后的文件夹名字不同，使用实际名字。从能看到 `course.py` 的课程目录继续，两种方式都运行同样的命令：

```bash
python course.py start ../../../my-academy-agent
cd ../../../my-academy-agent
```

目录 `my-academy-agent` 应出现在仓库旁边。它包含独立的 `academy_agent/`、`tests/`、`fixtures/`、`check.py` 和本地进度文件。创建工具拒绝非空目录，绝不会覆盖已有代码。如果提示目录非空，请换新目录名，不要删除原练习。

在自己的目录里运行：

```bash
python check.py D01
```

第一次应看到 `NotImplementedError: D01: ...` 和最后的 `NOT YET: fix the failed checks ...`（退出码 1）。这是有意保留的 TODO，不是安装失败。打开学习目录下的 `academy_agent/contracts.py`，跟着 [D01](curriculum/D01.md) 完成两个函数，重新检查直到 `PASS: public regression checks`。

可选：使用 Git 记录独立进度（先完成本机 Git 的姓名与邮箱配置，再提交）：

```bash
git init
git add .
git commit -m "Start week one"
```

不使用 Git 也能完成全部课程：保存每次修改的本地快照或 diff，在 `progress.md` 记录实际命令、成功与失败输出、帮助层级和复习计划。不要把自己的记录当成参考版本。该文件默认仅本地保留。

## 后续每周如何继续

始终保留同一个学习目录 `my-academy-agent`。完成上周检查后先备份或提交；如果课程源仓库需要更新，Git 用户可在源仓库执行 `git pull --ff-only`，ZIP 用户则在另一目录解压最新快照，再进入其 `projects/knowledge-action-agent`。从课程源目录执行 `python course.py upgrade "学习目录的实际路径"`，不要在旧课程 ZIP 内练习，也不要对原学习目录重新运行 start。若源目录与学习目录仍在同一父目录，可继续使用各周文档中的相对路径。检查器拒绝文件冲突，保留旧源码、数据库和学习记录。

如果当前 `progress.md` 只有 D01–D25，参照 [完整记录模板](portfolio/PROGRESS.md) 手动追加 D26–D30 的空行，保留自己的记录。

## 五个单元

| 单元 | 实现目标 | 你亲手交付什么 |
| --- | --- | --- |
| [D01](curriculum/D01.md) | 命令行入口 | 输入、回显和错误状态 |
| [D02](curriculum/D02.md) | 可替换模型 | 固定模型接口、成功和失败 |
| [D03](curriculum/D03.md) | 严格解析 | JSON 契约及负例 |
| [D04](curriculum/D04.md) | 有界传输 | 预算、明确拒绝后的重试与未知超时 |
| [D05](curriculum/D05.md) | 第一份评测 | 基线报告、反例和独立挑战 |

每天先实现当天 TODO，再按照教程更新自己工程中 `academy_agent/stage.txt` 中的单个数字，运行 `python check.py D01` 到 `D05` 中相应的命令。验证会累计重跑之前的测试，不修改代码。若有失败，先修复再继续。不要直接跳到第 5 单元或用空报告冒充通过。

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
