# Lab 实验 · Local labs

[中文](#中文) · [English](#english)

## 中文

这里的实验只需要 Python 3.11 或更新版本的标准库。没有 API Key、网络请求或真实外部写入；代码中的固定模型响应、虚构用户和课程数据用于验证机制。

### 第一次运行

1. 安装 [Python](https://www.python.org/downloads/)，确认终端里 `python --version`（Windows 也可以用 `py -3 --version`，macOS/Linux 常用 `python3 --version`）。
2. 从 [仓库](https://github.com/luckyhong/awesome-ai-agent-interview) 克隆或下载 ZIP，进入解压后的根目录（应能看到 `scripts/` 与 `labs/`）。
3. 先预测下面的 Agent 循环：确认前写入次数为零，确认后只写入一次。

```bash
python scripts/run_labs.py agt-002 --smoke
```

如果使用 macOS/Linux，将 `python` 换成 `python3`；Windows 可用 `py -3 scripts/run_labs.py agt-002 --smoke`。脚本使用当前解释器，不依赖 Bash。

- `lab.py`：参考实现与演示。不要先背代码。
- `test_lab.py`：独立检查。绿色通过只说明覆盖的用例满足断言。
- 运行所有实验：`python scripts/run_labs.py --smoke`。不需要在每个目录重复 cd。

若遇到找不到文件，先检查是否位于仓库根目录；找不到 Python，检查安装和 PATH；断言失败时保留命令与原始输出，阅读该题反例再修改。CLI 没有付费依赖。

### 按顺序动手

| 目标 | Lab ID | 预期 |
|---|---|---|
| Agent 状态机 | [agt-002](agt-002/lab.py) | 暂停审批，拒绝零副作用，重复调用不重复写 |
| 工具校验 | [cod-002](cod-002/lab.py) | `true` 不得冒充整数 |
| 检索 | [cod-003](cod-003/lab.py) | 无关词无命中 |
| 评测 | [evl-001](evl-001/lab.py) | 高平均分仍因关键失败被拦截 |
| 安全 | [sec-002](sec-002/lab.py) | 严格类型、资源和审批绑定 |
| 综合 | [integration-capstone](integration-capstone/lab.py) / [bke-012](bke-012/lab.py) | 独立事务回执、进程退出与任务恢复 |

完整题目与对应 Lab 见 [题库导航](../README.md#题库导航)；每题的实操入口直接链接代码。实际接入模型、SDK 或生产服务是另一项验证，不在本地自检结果内。

## English

The local exercises use Python 3.11+ and the standard library. They require no model key, network request or real external write. Fixed model responses and fictional course/user records demonstrate specific mechanisms.

### First run

1. Install [Python](https://www.python.org/downloads/) and check `python --version` (`py -3 --version` on Windows, or `python3 --version` on macOS/Linux).
2. Clone or download a ZIP of the [repository](https://github.com/luckyhong/awesome-ai-agent-interview). Enter the extracted repository root, where both `scripts/` and `labs/` are visible.
3. Predict the loop's outcome before running: zero writes before approval; exactly one after approval.

```bash
python scripts/run_labs.py agt-002 --smoke
```

Use `python3` on macOS/Linux if necessary, or `py -3 scripts/run_labs.py agt-002 --smoke` on Windows. The runner uses the current interpreter and does not require Bash.

- `lab.py`: reference implementation and demo. Attempt the solution independently first.
- `test_lab.py`: assertions. Passing tests establish only the covered behavior.
- Run all: `python scripts/run_labs.py --smoke`.

If a path is missing, check the repository root. If Python is missing, check installation and PATH. If an assertion fails, save the command/output and review the corresponding counterexample. No paid dependency is required.

### Practice sequence

| Goal | Lab ID | Expected |
|---|---|---|
| Agent state machine | [agt-002](agt-002/lab.py) | Pause for approval; denial has no effect; no duplicate write |
| Argument validation | [cod-002](cod-002/lab.py) | `true` cannot act as an integer |
| Retrieval | [cod-003](cod-003/lab.py) | No hit for irrelevant input |
| Evaluation | [evl-001](evl-001/lab.py) | High average still fails with a critical error |
| Security | [sec-002](sec-002/lab.py) | Strict type, resource and approval binding |
| Integration | [integration-capstone](integration-capstone/lab.py) / [bke-012](bke-012/lab.py) | Local receipts, process exit and recovery |

See the [question index](../README.en.md#question-index) for topic-specific links. A real model, SDK or production service needs separate validation; local checks do not measure them.
