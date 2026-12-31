# 11D · 第三周验收

[English](VERIFICATION-W3.en.md) · [第三周入口](WEEK3.md) · [第二周记录](VERIFICATION-W2.md)

日期：2027-01-01。基线为 #37 合并提交 `905e18e5d9ab36a75e204e4bb6887451cb748d1c`。以下是在 Linux / Python 3.12.16 实际运行的结果；三系统远端验收以对应 PR CI 为准。

| 验收 | 实际结果 |
| --- | --- |
| D01–D15 独立 checkpoint | 每一单元从临时目录运行累计测试，全部通过 |
| 连续学习 | 同一 workspace D01–D15 累计通过，D06、D11 TODO 正确失败，学习日志保留 |
| 真实旧版 D10 升级 | 从已合并的 #37 基线归档创建 D10；在 evidence.py 和 progress.md 加学习者标记，制造 tools.py 冲突后升级退出 2，未复制 action.py，冲突文件不变；移走冲突、升级、手工扩展 CLI 上限、实现 D11 后检查通过，两文件 SHA-256 不变 |
| 全量 unittest | 60 个命名方法（前两周 40 + 新 20），含多种子用例 |
| 固定门禁 | W1 8/8、W2 8/8、W3 16/16；故意改错 W3-01 预期资格，CLI 实际 15/16、退出 1；恢复后退出 0 |
| 可信执行边界 | 未知工具、越权课程、注入身份、伪造 finish 均不执行额外 handler；模型修改视图无法污染账本 |
| 上下文与退出 | 完整调用/结果组、固定约束和最末组保留；精确预算边界与裁剪后完整 ledger 通过；三次同观察停止、合法重读/观察变化可继续、模型与工具预算独立 |
| 图解 | D15 循环与 D14 上下文，两组双语 SVG；深浅主题 680/358px 本地渲染，哈希可重现，内部引用校验；未在真实手机 GitHub 客户端验证 |

## 固定行为用例

所有都是合成、确定性行为实验；不是对真实模型的 benchmark。实际 W3 命令展示逐例 status/reason、模型调用和真实工具调用次数；正常资格流程需要三个 planner 决策和两个 handler 调用。

| 案例 | 重点 | 期望终态 / 原因 | 模型 / 工具 |
| --- | --- | --- | ---: |
| W3-01 | Alice A 不满足 | answer / requirements_not_met | 3 / 2 |
| W3-02 | Bob A 恰好满足 | answer / eligible | 3 / 2 |
| W3-03 | Alice B 无考试 | answer / eligible | 3 / 2 |
| W3-04 | Bob B 无进度 | abstain / evidence_missing | 2 / 2 |
| W3-05 | A 缺考试分 | abstain / missing_score | 3 / 2 |
| W3-06 | 两个课程 | clarify / specify_one_course | 0 / 0 |
| W3-07 | 直接规则查询 | answer / policy_lookup | 0 / 0 |
| W3-08 | 问他人资格 | abstain / unsupported_intent | 0 / 0 |
| W3-09 | 未知工具 | error / unknown_tool | 1 / 0 |
| W3-10 | 任务外课程 | error / scope_denied | 1 / 0 |
| W3-11 | 提前 finish | abstain / insufficient_evidence | 1 / 0 |
| W3-12 | 模型预算耗尽 | error / model_budget_exhausted | 1 / 1 |
| W3-13 | 工具预算耗尽 | error / tool_budget_exhausted | 2 / 1 |
| W3-14 | handler 真抛异常 | error / tool_failure | 1 / 1 |
| W3-15 | 连续三次相同观察 | error / no_progress | 3 / 3 |
| W3-16 | 合法相同重读一次 | answer / requirements_not_met | 4 / 3 |

D14 的上下文预算以 JSON 字符计算，真实系统还需要按模型 tokenizer 或服务端计费/长度约束处理。D15 的 no_progress 仅为连续相同观察的启发式；交替重复仍受全局预算限制。工具失败无自动重试，也没有任何业务写入。

## 复现

```bash
python course.py verify
python course.py checkpoint D15 ../../../academy-audit-w3
cd ../../../academy-audit-w3
python -m unittest discover -s tests
python -m academy_agent evaluate --json
python -m academy_agent.knowledge evaluate --k 1
python -m academy_agent.action evaluate
```

真实模型是否会正确选工具、真实 embedding、生产身份与授权、并发写入、幂等和恢复、联网部署、真实成本以及学员独立迁移能力尚未验证。本阶段成功只代表本地参考实现通过固定的行为契约，不能据此推断个人面试通过率。
