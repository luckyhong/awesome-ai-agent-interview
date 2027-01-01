# 第六周 · 从可运行到可交付

[English](WEEK6.en.md) · [第五周](WEEK5.md) · [课程地图](CURRICULUM.md) · [实际验收](VERIFICATION-W6.md)

现在已经有一个本地可交互应用。最后一周不再追求多加框架，而是把接口契约、证据、运行环境和交接说明做完整。维护者的绿灯只是工程基线；自己的开发和答辩必须另行完成。

| 单元 | 今日交付 | 自己需要证明 |
| --- | --- | --- |
| [D26](curriculum/D26.md) | 只读协议边界 | 同一个业务契约经本地调用与可选 MCP 调用仍有相同权限 |
| [D27](curriculum/D27.md) | 版本化评估及 Trace | 固定分母、真实耗时、失败归因；未知模型费用不猜 |
| [D28](curriculum/D28.md) | 本地部署 | 无原开发目录也能运行，重启保留回执 |
| [D29](curriculum/D29.md) | 跨业务独立迁移 | 不看参考代码完成 IT 访问申请场景，验证授权和恢复 |
| [D30](curriculum/D30.md) | 发布证据与答辩 | 八个 E2E 合同、成功/拒绝 Trace、独立演示 |

## 继续自己的学习目录

先在自己的工程运行 `python check.py D25`，提交现有代码。更新课程仓库后从本课程目录执行：

```bash
python course.py upgrade ../../../my-academy-agent
```

换成自己的路径。D25 增量升级保留源码、数据库和 progress.md；新增练习、可选 requirements-mcp.txt、容器配置、夹具和测试。D26 手动将 cli.py、knowledge.py、action.py、report.py 的阶段上限 25 改为 30，不改其余逻辑。沿用已安装的 requirements-web.txt；主线不需要 MCP 或 Docker。

若只想先体验完成版，新建独立参考目录（不是自己的作品）：

```bash
python course.py checkpoint D30 ../../../academy-reference-w6
cd ../../../academy-reference-w6
python -m pip install -r requirements-web.txt
python check.py D30
python -m academy_agent.graduation
```

按 [第五周](WEEK5.md) 的双终端方式启动 Web 与 worker。可选协议实验见 D26，实际模型函数调用适配见 D27（维护者未调用付费模型）；容器方式见 D28。两种方式不要同时占用 8765 端口。

## 毕业交付物

- 一份从空目录复现的运行说明，包含 Python 版本、依赖、启动、停止、数据位置；不提交令牌、真实数据或可识别的用户记录。
- 一张自己能画出来的现状架构图。把事实文档、模型提议、审批、事务、队列、观察分开；标明未接入的生产部件。
- 20 个公开开发例与 10 个冻结发布例的实际结果、fixture SHA-256、两条 Trace、失败回归、实际行数。发布集公开且复用了之前的案例，不是未知盲测。耗时只代表本机本次运行。
- D29 独立迁移的代码、测试、演示；公共读取契约仅是起点，写入与故障测试必须自己提交。
- [答辩清单](portfolio/DEFENSE.md) 和 D+1 / D+7 / D+21 复测记录。真实模型/Embedding 未运行就写未运行，不填虚构 token 或费用。

## 按背景选择加练

初学者先从浏览器和一次空库启动讲清状态；移动端/前端尝试用自己的客户端恢复游标；后端复盘事务、容器数据卷及并发；QA/数据方向增设陌生案例和评估分母；资深/平台方向设计真实认证、分布式队列、日志脱敏和故障演练方案，不把这些计划当成本地系统已实现能力。

无论背景，D29 不跳过。可以延长节奏，但不要以复制参考实现代替自己解释和修改。三十个单元完成后，请同伴复核实际证据，而不是给自己一个百分制录用概率。
