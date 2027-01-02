# 第三周 · 从回答到执行

[English](WEEK3.en.md) · [第二周](WEEK2.md) · [课程地图](CURRICULUM.md)

第二周已经能找到并引用当前政策，但「我能拿证书吗」还需要自己的完成进度和考试成绩。第三周把这件小事做成一个有边界的 Agent：让模型提出下一步，应用校验并执行只读工具，保存真实观察，依据规则作出结论。

| 单元 | 今天实现 | 实验重点 |
| --- | --- | --- |
| [D11](curriculum/D11.md) | 只读工具契约 | 未知工具、错误参数、错误资源不执行 |
| [D12](curriculum/D12.md) | 意图与任务范围 | 先确定是谁、问哪门课；模型不能切换身份 |
| [D13](curriculum/D13.md) | 有界执行循环 | 调用规则、调用进度、真实观察、显式结束 |
| [D14](curriculum/D14.md) | 上下文预算 | 保住可信约束和完整调用/结果组 |
| [D15](curriculum/D15.md) | 故障与评测 | 区分错误、无进展、合法重读和预算耗尽 |

此处的模型是确定性 planner 或脚本测试替身，工具读取本地合成数据，执行循环是真实代码。读者 CLI 固定为虚构 Alice；Bob 只用于受控的测试，文件系统没有隐私保护。这不是生产身份认证、实际模型工具调用效果、可写 Agent 或完整部署。证书资格由应用根据已观察的规则和进度计算，不由模型生成事实。


<div align="center">

![D15 实际只读执行循环：意图分流、模型预算、工具范围校验、观察账本与终态](diagrams/week-three.svg)

</div>

## 接着自己的工程做

在学习目录先执行 `python check.py D10`，确认通过后备份或提交改动。更新课程仓库后，在本课程目录执行：

```bash
python course.py upgrade ../../../my-academy-agent
```

Git 与 ZIP 读者均可按 [升级说明](START.md#后续每周如何继续) 更新课程源；命令指向原学习目录。

路径改成你的学习工程。D10 阶段只加入第三周 TODO、夹具及测试，更新未修改过的检查器；不会改写第一、二周源码和 progress.md。遇到自定义文件冲突会停止。D11 按教程检查已有 cli.py 与 knowledge.py 中的 stage 上限。不要为了升级清空学习目录。

## 先看看完整参考效果

下面只用于观察，不算独立完成。在本课程目录创建另一份参考工程：

```bash
python course.py checkpoint D15 ../../../academy-reference-w3
cd ../../../academy-reference-w3
python -m academy_agent.action run "我能拿课程 A 证书吗？"
python -m academy_agent.action run "Can I get the Course B certificate?"
python -m academy_agent.action run "Can I get the Course A certificate?" --tool-budget 1
python -m academy_agent.action evaluate
python check.py D15
```

Alice 在 A 完成 4/6 节且考试 85 分，政策要求 6 节和 80 分，所以不满足；B 无考试要求，新的合成进度为 3/3 节，满足。输出 facts 可核对规则引用及进度观测，events 显示真正执行与终态，仍标记 verified=false（不是对现实事实的核验）。

每周独立挑战：先预测一组工具返回，再实现陌生场景的断言，一个人看着状态输出解释「为什么停下」。[验收记录](VERIFICATION-W3.md) 是维护者实测，不是学员通过率。

下一步：[第四周](WEEK4.md)，从只读证据到经授权的本地写入。
