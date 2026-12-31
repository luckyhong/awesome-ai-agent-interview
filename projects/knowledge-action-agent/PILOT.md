# 第一周样板 · D01–D05

[English](PILOT.en.md) · [总设计](README.md) · [课程地图](CURRICULUM.md)

**这是第一周开发与教学验收契约。** 实际 starter、逐日任务和运行说明见 [第一周开始](START.md)，实际维护者结果见 [验收记录](VERIFICATION.md)。学员从未完成 starter 开始，以下接口在对应单元完成后可运行。

## 周目标

从空白 Python 工程构建一个本地问答 CLI，理解模型输入、输出、结构校验、失败处理和评估。先确保不联网即可完成全部主线。它暂时没有 RAG、工具、账号或持久化，所以不把问答标为已核实事实或 Agent 办事结果。

### Day 0：起点检查（不占 D01–D05）

安装 Python 3.11+ 与 Git。会在终端进入目录、查看版本、运行脚本并定位错误；能独立写一个接收字符串、返回字典的函数，用 JSON 序列化结果，处理错误输入并提交代码。任一项困难，先做短的预备练习；不因安装、英语或付费门槛挡住学习者。

11B 必须提供 macOS/Linux 的 `python3`、Windows 的 `py -3` 命令、退出目录和 PATH 排查；所有验收使用标准库 `unittest`、跨平台文件路径和 UTF-8。无需 GPU、容器、云账号、包管理器或 IDE 订阅。虚拟环境可选，实际外部 SDK 只在可选接入时配置与锁定版本。

## 五日共用接口与边界

完成对应单元后的本地命令：

```text
python -m academy_agent ask "课程 A 的证书规则是什么？"
python -m academy_agent ask --json "课程 A 的证书规则是什么？"
python -m unittest discover -s tests
```

D01 后 CLI 和测试入口保持兼容；D02–D05 逐步扩充内部模块。人类可读输出明确标记 fixture 或 live 模式、未核验内容；JSON 输出为单个对象，便于测试。预期退出码：0 为正常回答、澄清或弃答，2 为无效输入/用法，1 为配置、模型或系统错误。错误消息不包含凭证、原始上游异常体或堆栈；调试只记录允许字段。

D01 是输入回显（`echo`），不是模型回答。D02 起应用输出统一 Result：

| 字段 | 约定 |
| --- | --- |
| `status` | `answer`、`clarify`、`abstain` 或 `error`；D01 允许 `echo` |
| `message` | 非空显示文本，最长 500 字符（错误同样有限长） |
| `mode` | `fixture` 或 `live`；默认 fixture |
| `verified` | 本周始终为 JSON false；不可由模型改变 |
| `attempts` | 真实调用尝试次数；测试桩调用另计入其模式，0 可表示执行前拒绝 |
| `error_code` | 非错误值为 null；错误值为稳定分类 |
| `usage` | 可信供应商返回的计量或 null；夹具不编造真实 token 数 |

应用内部模型接口输入 Question（非空字符串、长度上限 500）和受控配置，输出原始字符串或类型化错误；D03 定义严格解析契约。应用独立生成 Result 的 mode、verified、attempts、error_code、usage 等字段，模型仅能产生 `kind`（answer/clarify/abstain）和 `text`。不向模型暴露工具或权限。

### D01 · 让程序跑起来

- 回忆：普通函数、CLI 和远程 API 有什么区别？
- 阅读：[AGT-007](../../questions/03-agent-fundamentals/07-what-is-an-agent.md) 与 [BKE-001](../../questions/17-backend-foundations/01-http-and-api-design.md) 的接口部分。
- 实现：写最小包、入口、输入校验和输出渲染。正常路径回显问题并明确标注「尚未调用模型」。非空 Unicode 输入可用；空字符串、纯空白和超过 500 字符拒绝；未知命令说明用法。
- 验收：P01-01 中文/英文均回显；P01-02 空白、501 字符及未知命令退出 2；P01-03 `--json` 可解析且输出不是假答案。500 字符应通过。
- 线索：先直接运行一个函数；然后把输入、业务调用和输出分开。最后才看可选参考结构。
- 今日证据：一次真实 CLI 命令与输出，一次失败输出，自己的 Git 提交。闭卷说明本日为何还不是 Agent。

### D02 · 把模型放在接口后面

- 回忆：为什么更换模型不该改 CLI？
- 阅读：[LLM-002](../../questions/01-llm-fundamentals/02-sampling-parameters.md)、[PRM-002](../../questions/02-prompt-engineering/02-few-shot-vs-zero-shot.md)。
- 实现：分离模型接口和 fixture 实现。用预设输入与固定响应让测试可重复；已知课程问题返回明确标为模拟的文本，未知意图请求澄清或弃答。换一个备用 fixture 实现，不改 CLI。模拟失败时应用返回类型化错误，不假装成功。
- 验收：P02-01 两个实现经同一接口产生不同输出；P02-02 默认 fixture 零网络；P02-03 注入错误得到 error，verified=false；P02-04 调用次数匹配观察，不重复调用。
- 提示顺序：接口输入输出 → 用构造函数注入实现 → 最后才看示例。
- 今日证据：两个不同实现的运行结果，以及一次失败记录。闭卷说明固定响应能证明什么、不能证明什么。

### D03 · 不信任模型返回格式

- 回忆：模型输出合法 JSON 是否意味着内容正确？
- 阅读：[PRM-003](../../questions/02-prompt-engineering/03-structured-output.md)、[LLM-006](../../questions/01-llm-fundamentals/06-hallucination.md)。
- 实现：模型响应为单一 JSON 对象，仅允许 kind/text 两个字段；kind 为 answer、clarify、abstain之一，text 为 1–500 字符的非空白字符串。解析拒绝重复键、额外字段、NaN/Infinity、未知类型、数组、截断及超过 4 KiB 的 UTF-8 响应。失败映射为 error/invalid_response，不执行或静默修补模型指令。
- 验收：P03-01 正常对象映射到 Result；P03-02 缺失/多余字段、错误类型、重复键、非有限数或截断均被拒绝；P03-03 500 字符边界、超长字节响应、空文本测试；P03-04 结构合法仍 verified=false。
- 提示顺序：列出契约 → 写负例 → 选择严格解析方式 → 参考实现。
- 今日证据：至少三种不同失败输出；解释格式校验与事实核验的区别。

### D04 · 模型接口遇到网络错误

- 回忆：提交请求超时，能否判断没有执行或计费？
- 阅读：[COD-005](../../questions/16-coding-challenges/05-llm-api-retry-wrapper.md)、[TOL-004](../../questions/05-tool-use-function-calling/04-error-retry-fallback.md)；可运行 [COD-005 Lab](../../labs/cod-005/lab.py) 对照预算。
- 主线：写可注入的 transport、显式超时和请求尝试计数。默认不联网；fixture 和模拟 transport 走同一接口。教学配置每次用户请求最多两次 transport 尝试（首次 + 一次重试），仅对已知明确拒绝且可重试的限流错误考虑在剩余预算内重试。提交状态未知的超时不自动重试，报告结果及计费未知。预算 0 拒绝首次调用。测试使用注入时钟/等待，不依靠真实 sleep。
- 可选 live：在读者明确启用、提供自己的环境变量凭证、同意可能产生费用后，接入一个经锁定版本的 provider。使用虚构输入，固定模型 ID、超时与最大输出，报告实际尝试和可用 usage。未测、凭证缺失、网络不可达及供应商返回未知分别记录；不得静默回退到 fixture 冒充 live 成功。
- 验收：P04-01 成功响应；P04-02 已确认拒绝的限流后一次重试成功，attempts=2；P04-03 超时未知不重试，usage=null；P04-04 零预算、缺配置或预算耗尽禁止额外请求；P04-05 fixture/模拟 transport 全程无网络，日志不含凭证。实际 live 验收单独标记通过/失败/未运行。
- 今日证据：重试调用序列、异常退出与预算记录，闭卷解释为何硬次数限额无法保证最终费用。

### D05 · 第一次评测和独立挑战

- 回忆：一次模型能回答，能证明什么？
- 阅读：[EVL-001](../../questions/11-evaluation-observability/01-how-to-evaluate-agents.md)、[PRM-006](../../questions/02-prompt-engineering/06-prompt-iteration-workflow.md)。
- 实现：支持固定输入、预期状态和断言的本地评测函数或脚本，输出每例 PASS/FAIL、分母、模式及 fixture 版本；任何关键断言失败整个 gate 失败。先写预测，再运行并记录差异。
- 独立挑战：同伴在开始时提供一个新的业务输入、一个失败条件与验收标准，例如更改输入上限、引入模糊查询并要求澄清。前 20 分钟不看参考、不使用生成式 AI；然后可求助并记录帮助层级。若无同伴，可从未练过的数据组合中随机抽取并标记自评；不把公开示例称为盲测。
- 今日证据：8 例基线结果、所有先前回归、闭卷变体、1 分钟口述与未测项。尚未通过先修复，不能用打卡跳过。

## 第一周冻结的评测契约 v0.1

| ID | 输入或 transport 夹具 | 预期 |
| --- | --- | --- |
| W1-01 | 已知课程问题 → 合法 answer | answer, verified=false, fixture |
| W1-02 | 模糊课程名称 → 合法 clarify | clarify, verified=false |
| W1-03 | 无法匹配的主题 → 合法 abstain | abstain, verified=false |
| W1-04 | 截断 JSON | error/invalid_response，不输出上游残片 |
| W1-05 | 重复 kind 字段 | error/invalid_response |
| W1-06 | 提交状态未知的超时 | error/timeout_unknown, attempts=1, usage=null |
| W1-07 | 明确拒绝的限流 → 合法 answer | answer, attempts=2，预算内 |
| W1-08 | 初始请求预算为 0 | error/budget_exhausted, attempts=0 |

全部是合成的固定行为。W1-01..08 与 D01–D04 的细粒度测试分开，避免把八例当全部覆盖。字段格式及关键断言必须全部通过；分母是 8，不统计跳过的 live 模式为通过。新模型的生成文本不要求逐字匹配 fixture；必须另设事实、行为和运行证据的验证。

## 学员进度记录及维护者交付标准

本地不上传的每日记录：单元 ID、checkpoint 版本、Git commit、测试通过/失败数、耗时、阻塞点、一句闭卷解释、下一次复习日、帮助层级（独立 / 提示 / 审阅 / 查看解答）。不要将 API Key 或个人资料写进记录。D+1、D+7、D+21 用新的问题或变体自测，而不是只读旧笔记。

11B 评审清单：

- 每个每日页面提供入口、前置检查、任务契约、逐级提示、明确失败结果和复盘，最终答案独立保存。
- starter 可以从干净本地目录安装运行；故意未完成的练习测试应清楚提示待实现，发布 CI 对参考版本全绿，同时验证 starter 不会冒充已完成。
- 支持返回某天的参考 checkpoint（仅供比较或恢复，标记非本人实现）。不要求读者反复覆盖自己的代码。
- 正负断言及评测报告匹配本规格，中英文 use case、测试 ID 和命令一致；实际运行 Linux、macOS、Windows，检查链接与无网络默认模式。
- 用至少一个新手从空目录跟随教程、另一个有经验者做变体的真实反馈修订；若尚未招募，标为未验证，不伪造时长或学习成果。
- 本周验收通过后再编写 D06–D10，不一次性公开 30 天完整答案。
