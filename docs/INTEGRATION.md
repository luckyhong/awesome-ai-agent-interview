# 从工具到完整 Agent 系统

[English](INTEGRATION.en.md) · [总学习路线](../README.md#学习路线) · [前一阶段：工程可靠性](RELIABILITY.md)

这三章共 17 道题。学习目标不是背框架名单，而是在面试白板上讲明白：谁决策、谁执行、谁保存状态、谁能授权、失败后如何恢复，以及用什么证明任务完成。

## 你现在处在哪一步？

| 出发点 | 从哪里读 | 自己要能做到 |
|---|---|---|
| 刚学编程、学生、非开发转入 | [后端地基](../questions/17-backend-foundations/README.md) → [五道样板](CORE-PILOT.md) → MCP-001/003 | 不看代码先口述一次请求；能改一个参数跑 Lab。不会编程时先补变量、函数、JSON 与 HTTP |
| 客户端 / 前端 / 全栈 | MCP-002/005、FRM-003/007 | 把流式 UI、取消与真实任务状态分开；画端云边界 |
| Java / Go / Python 后端 | FRM-001/004/007、MAS-004 | 设计持久化状态、跨服务契约、恢复和幂等 |
| QA / 数据 / 算法 | MAS-002/003、MCP-004、FRM-005 | 构造独立金标准、权限反例和公平基线 |
| SRE / 平台 / 资深架构 | MAS-001/004/005、FRM-002 | 写出成本、故障域、灰度、隔离、迁移和回滚方案 |

阅读资源有限也可以先跑标准库实验，不需要显卡、账户、付费 API 或云服务。路径是建议，不以年龄、学历或原岗位限定你的目标；已经会的基础可以闭卷验收后跳过。

## 17 题学习顺序

| 模块 | 顺序与结果 |
|---|---|
| 连接能力 | [MCP-001](../questions/08-mcp-protocol/01-what-is-mcp.md) → [003](../questions/08-mcp-protocol/03-mcp-vs-function-calling.md) → [002](../questions/08-mcp-protocol/02-mcp-architecture.md) → [005](../questions/08-mcp-protocol/05-build-mcp-server.md) → [004](../questions/08-mcp-protocol/04-mcp-security-risks.md)：解释接口、身份、版本、执行路径 |
| 选编排技术 | [FRM-004](../questions/09-agent-frameworks/04-build-vs-use-framework.md) → [001](../questions/09-agent-frameworks/01-langgraph-core-concepts.md) → [003](../questions/09-agent-frameworks/03-openai-agents-sdk.md) → [006](../questions/09-agent-frameworks/06-agent-skills.md) → [005](../questions/09-agent-frameworks/05-langchain-vs-llamaindex.md) → [002](../questions/09-agent-frameworks/02-framework-comparison.md) → [007](../questions/09-agent-frameworks/07-java-go-agent-frameworks.md)：看状态和责任，而非品牌 |
| 多 Agent | [MAS-002](../questions/06-multi-agent-systems/02-when-to-use-multi-agent.md) → [001](../questions/06-multi-agent-systems/01-multi-agent-architecture-patterns.md) → [004](../questions/06-multi-agent-systems/04-agent-communication.md) → [003](../questions/06-multi-agent-systems/03-common-failure-modes.md) → [005](../questions/06-multi-agent-systems/05-a2a-protocol.md)：以可测收益决定是否拆分 |

## 综合练习：一个课程报告助手

不要增加角色凑数量。先写两个只读目录，把结果变成同一份预览；用户确认具体内容后才保存本地报告。用相同任务比较直接调用、单 Agent 并发工具、主管带专员三种设计；只有第二或第三种降低实际关键路径或提高质量，才保留复杂度。

```bash
python3 labs/integration-capstone/lab.py
(cd labs/integration-capstone && python3 test_lab.py)
```

[完整源码](../labs/integration-capstone/lab.py) · [自检](../labs/integration-capstone/test_lab.py)

| 场景 | 应得到什么 |
|---|---|
| 两个查询乱序或完全重复 | 相同预览，不能重复汇总 |
| 缺证据、旧版本、其他身份、冲突结果 | 不生成可保存的预览 |
| 无批准/身份不同/报告改字/操作 ID 不同 | 数据库报告数 0 |
| 已保存，更新任务检查点前崩溃 | 重新打开数据库，核对同一回执，只保存 1 份 |
| 同操作 ID 修改内容 | 冲突，不覆盖旧报告 |

这里用标准库、虚构输入与 SQLite 模拟本地业务；没有模型或网络，不能证明 MCP/A2A 互操作、模型质量或生产审批。SQLite 事务只是本地报告与回执的原子边界，实际外部服务可能需要另一个幂等协议、对账或人工处理。

## 分层验收，不只背答案

- **入门**：两分钟用自己的话讲述完整流程，能预测上述失败场景；运行测试并改一个 fixture。
- **能开发**：自己实现一个只读工具与错误处理；按锁定版本选任一官方 MCP SDK、实际 Host 验证发现、调用、失败。再选择图编排或手写 Loop，替换本地业务适配，保留测试。记录版本、脱敏轨迹和未验证项。可用本地或付费模型，也可先做确定性桩；必须明确区别。
- **进阶**：画组件与信任边界；在相同评测集下比较 3 种架构，给出实际成功率、P95、每成功任务成本、权限失败和恢复结果。加入并发和真实重启，验证外部服务的幂等语义，而非仅模拟。
- **面试表达**：如果没有线上经历，说「我在本地复现了 X，观察到 Y，尚未验证 Z」，不把模拟称为生产业绩。面试者可随机改变一个约束，观察你是否能推导新设计。

准备项目 README、架构图、回归报告和真实运行记录。进入下一阶段前，先能讲清一条完整链路，再开始更复杂的系统设计。
