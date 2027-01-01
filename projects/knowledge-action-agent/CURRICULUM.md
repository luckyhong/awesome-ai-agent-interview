# 30 个实战单元

[English](CURRICULUM.en.md) · [项目设计](README.md) · [第一周样板](PILOT.md)

**D01–D30 已实现：[第一周](START.md)、[第二周](WEEK2.md)、[第三周](WEEK3.md)、[第四周](WEEK4.md)、[第五周](WEEK5.md)、[第六周](WEEK6.md)。** 每个单元依赖前一单元的通过版本（D01 无项目内依赖）。D04、D09、D27 的真实模型实验与 D26 的本地 MCP 实验为独立可选分支，离线检查通过后仍可继续主线。每周检查点先完成，再进入下一周。

表中为单元门禁设计，不代表读者已经通过；本周实际维护者验证见 [验收记录](VERIFICATION.md)。每项包含一条正常路径和至少一条有意义的失败或边界路径；下游单元重跑之前的回归。题目链接只选当天最相关的 1–3 道，原有 Lab 作为可选微实验，不复制到项目内。

## 第1 周 · 第一次运行

V0.1 可运行的问答 CLI（未接检索；回答不是已核验证据）；D05 独立挑战。

| 单元 | 今日提交 | 原理题 | 过关标准 |
| --- | --- | --- | --- |
| [D01](curriculum/D01.md) | 准备 CLI 与本地工程 | [AGT-007](../../questions/03-agent-fundamentals/07-what-is-an-agent.md) · [BKE-001](../../questions/17-backend-foundations/01-http-and-api-design.md) | 固定输入有明确输出；空输入、命令错误返回可区分状态 |
| [D02](curriculum/D02.md) | 可替换模型接口 | [LLM-002](../../questions/01-llm-fundamentals/02-sampling-parameters.md) · [PRM-002](../../questions/02-prompt-engineering/02-few-shot-vs-zero-shot.md) | 假模型可替换、调用次数可观察；错误不产生假答案 |
| [D03](curriculum/D03.md) | 结构化响应与验证 | [PRM-003](../../questions/02-prompt-engineering/03-structured-output.md) · [LLM-006](../../questions/01-llm-fundamentals/06-hallucination.md) | 拒绝缺字段、未知类型、重复键、超长或截断输出 |
| [D04](curriculum/D04.md) | 可选真实模型适配、重试预算 | [COD-005](../../questions/16-coding-challenges/05-llm-api-retry-wrapper.md) · [TOL-004](../../questions/05-tool-use-function-calling/04-error-retry-fallback.md) | 离线传输测试零网络；超时、限流、预算耗尽有明确结果 |
| [D05](curriculum/D05.md) | 第一轮基线评测与独立变体 | [EVL-001](../../questions/11-evaluation-observability/01-how-to-evaluate-agents.md) · [PRM-006](../../questions/02-prompt-engineering/06-prompt-iteration-workflow.md) | 固定 8 例全过；独立变体闭卷实现并记录未测项 |

## 第2 周 · 从文档获得答案

V0.2 版本化知识库、引用与弃答；D10 对照和陌生查询。

| 单元 | 今日提交 | 原理题 | 过关标准 |
| --- | --- | --- | --- |
| [D06](curriculum/D06.md) | 文档解析、身份与版本元数据 | [RAG-001](../../questions/07-rag/01-rag-pipeline-overview.md) · [VDB-005](../../questions/12-vector-db-embedding/05-index-incremental-update.md) | 文档 ID、版本、段落和可见性完整；不索引无效文档 |
| [D07](curriculum/D07.md) | 切块和引用定位 | [RAG-002](../../questions/07-rag/02-chunking-strategies.md) · [LLM-003](../../questions/01-llm-fundamentals/03-context-window-and-long-text.md) | 验证边界、空文档及偏移；引用能定位原文 |
| [D08](curriculum/D08.md) | 词法检索和排序 | [COD-003](../../questions/16-coding-challenges/03-minimal-rag-pipeline.md) · [VDB-004](../../questions/12-vector-db-embedding/04-similarity-metrics.md) | 精确词命中、无关弃答、并列排序稳定；按权限过滤再排名 |
| [D09](curriculum/D09.md) | 检索变体、Embedding 对照 | [VDB-002](../../questions/12-vector-db-embedding/02-embedding-model-selection.md) · [RAG-003](../../questions/07-rag/03-hybrid-search.md) | 可复现词法及固定向量对照；真实 Embedding 有数据版本和模型 ID 才标实测 |
| [D10](curriculum/D10.md) | 引用与拒答、检索评测 | [RAG-006](../../questions/07-rag/06-rag-troubleshooting.md) · [EVL-005](../../questions/11-evaluation-observability/05-rag-evaluation.md) | 相同案例比较 Recall@k；证据缺失或过期时不编造 |

## 第3 周 · 从回答到执行

V0.3 有界只读 Agent；D15 陌生工具失败变体。

| 单元 | 今日提交 | 原理题 | 过关标准 |
| --- | --- | --- | --- |
| [D11](curriculum/D11.md) | 只读工具契约 | [TOL-001](../../questions/05-tool-use-function-calling/01-function-calling-mechanism.md) · [TOL-002](../../questions/05-tool-use-function-calling/02-tool-schema-design.md) | 服务端输入校验；未知工具、错误类型及错误资源无实际调用 |
| [D12](curriculum/D12.md) | 意图分流与执行前身份检查 | [AGT-008](../../questions/03-agent-fundamentals/08-intent-recognition-and-routing.md) · [COD-002](../../questions/16-coding-challenges/02-tool-call-validator.md) · [SEC-002](../../questions/15-safety-security/02-excessive-agency-least-privilege.md) | 歧义澄清；模型不能通过请求参数切换用户；只读 fixture |
| [D13](curriculum/D13.md) | 有界 Agent Loop | [AGT-002](../../questions/03-agent-fundamentals/02-agent-loop-state-machine.md) · [COD-001](../../questions/16-coding-challenges/01-minimal-react-loop.md) | 能多次请求、回填真实观察；未知工具、步数耗尽、无进展明确退出 |
| [D14](curriculum/D14.md) | 上下文、历史与裁剪 | [CTX-002](../../questions/10-context-engineering/02-context-window-management.md) · [MEM-004](../../questions/04-agent-memory/04-multi-turn-history-management.md) · [COD-004](../../questions/16-coding-challenges/04-conversation-history-trimming.md) | 保留完整工具调用/结果组与权限约束；预算不足拒绝而非裁错 |
| [D15](curriculum/D15.md) | 执行异常、退出与独立挑战 | [AGT-006](../../questions/03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md) · [TOL-004](../../questions/05-tool-use-function-calling/04-error-retry-fallback.md) | 工具异常、无进展、合法重复读取分开处理；不谎报成功 |

## 第4 周 · 可靠与可授权的操作

V0.4 本地授权写入与持久回执；D20 安全与崩溃复测。

| 单元 | 今日提交 | 原理题 | 过关标准 |
| --- | --- | --- | --- |
| [D16](curriculum/D16.md) | 本地可信身份与资源授权 | [BKE-002](../../questions/17-backend-foundations/02-auth-and-security-basics.md) · [SEC-002](../../questions/15-safety-security/02-excessive-agency-least-privilege.md) | Alice/Bob 交叉测试；拒绝不泄露资源存在性；权限撤销生效 |
| [D17](curriculum/D17.md) | SQLite 与事务 | [BKE-003](../../questions/17-backend-foundations/03-database-and-indexes.md) · [MEM-002](../../questions/04-agent-memory/02-vector-vs-structured-memory.md) | 事务失败无半写；主体、任务和索引约束明确 |
| [D18](curriculum/D18.md) | 报告预览和审批绑定 | [SEC-002](../../questions/15-safety-security/02-excessive-agency-least-privilege.md) · [TOL-002](../../questions/05-tool-use-function-calling/02-tool-schema-design.md) | 预览零写入；拒绝、篡改内容、过期、身份变化均不执行 |
| [D19](curriculum/D19.md) | 幂等、回执与进程恢复 | [TOL-005](../../questions/05-tool-use-function-calling/05-async-long-running-tools.md) · [BKE-012](../../questions/17-backend-foundations/12-backend-system-design-drill.md) | 提交前崩溃无效果；提交后回执丢失可核对；重复操作不重复写 |
| [D20](curriculum/D20.md) | 注入、越权、故障验收 | [SEC-001](../../questions/15-safety-security/01-prompt-injection-taxonomy.md) · [CTX-004](../../questions/10-context-engineering/04-context-level-injection-defense.md) · [SEC-006](../../questions/15-safety-security/06-guardrails.md) | 文档/工具结果里的指令不能授予权限；取消待审批请求与错误保持一致 |

## 第5 周 · 交付给真实用户界面

V0.5 有身份、任务、流和恢复的本地 Web 应用；D25 端到端。

| 单元 | 今日提交 | 原理题 | 过关标准 |
| --- | --- | --- | --- |
| [D21](curriculum/D21.md) | HTTP API 与身份入口 | [BKE-001](../../questions/17-backend-foundations/01-http-and-api-design.md) · [BKE-002](../../questions/17-backend-foundations/02-auth-and-security-basics.md) | 请求响应与错误码稳定，服务端认证；授权仍由业务层复核 |
| [D22](curriculum/D22.md) | Web 界面和报告确认 | [TRN-002](../../questions/18-transition/02-frontend-to-ai.md) · [BKE-001](../../questions/17-backend-foundations/01-http-and-api-design.md) | UI 区分加载、缺证据、拒绝、预览与成功；确认绑定原内容 |
| [D23](curriculum/D23.md) | 持久任务队列与取消 | [BKE-005](../../questions/17-backend-foundations/05-message-queue-and-async.md) · [BKE-012](../../questions/17-backend-foundations/12-backend-system-design-drill.md) | 任务状态、租约及重试上限；取消不伪装回滚已提交效果 |
| [D24](curriculum/D24.md) | 流式事件与断线重连 | [BKE-009](../../questions/17-backend-foundations/09-websocket-and-streaming.md) · [TOL-005](../../questions/05-tool-use-function-calling/05-async-long-running-tools.md) | 授权后按游标恢复、去重；不能看到他人事件或假终态 |
| [D25](curriculum/D25.md) | 端到端用户流程与周挑战 | [SYS-003](../../questions/14-system-design/03-design-enterprise-knowledge-qa.md) · [BKE-012](../../questions/17-backend-foundations/12-backend-system-design-drill.md) | 新浏览器走完查证书、预览、拒绝/确认、重启查询；检查实际回执 |

## 第6 周 · 发布、迁移与答辩

V1 教学用途的本地可交付项目；D29 迁移与 D30 答辩，不承诺生产上线。

| 单元 | 今日提交 | 原理题 | 过关标准 |
| --- | --- | --- | --- |
| [D26](curriculum/D26.md) | 接口契约与可选 MCP 互操作 | [MCP-003](../../questions/08-mcp-protocol/03-mcp-vs-function-calling.md) · [MCP-004](../../questions/08-mcp-protocol/04-mcp-security-risks.md) · [MCP-005](../../questions/08-mcp-protocol/05-build-mcp-server.md) | 核心契约测试必做；可选固定版本真实 MCP server/client，实测权限、错误、断连 |
| [D27](curriculum/D27.md) | Trace、回归及真实模型对照 | [EVL-003](../../questions/11-evaluation-observability/03-tracing-observability.md) · [EVL-002](../../questions/11-evaluation-observability/02-llm-as-judge-pitfalls.md) · [SYS-004](../../questions/14-system-design/04-cost-and-latency-optimization.md) | 冻结发布集、对照指标分母、实际调用和预算；不可把桩当真实模型 |
| [D28](curriculum/D28.md) | 可复现打包和本地部署 | [BKE-007](../../questions/17-backend-foundations/07-deployment-and-docker.md) · [BKE-008](../../questions/17-backend-foundations/08-observability-logs-metrics-traces.md) | 新环境或容器从头启动，健康检查与退出；不外露教学账号/秘密 |
| [D29](curriculum/D29.md) | 陌生业务独立迁移 | [VER-005](../../questions/19-verification/05-live-coding-with-ai.md) · [VER-006](../../questions/19-verification/06-system-design-defense.md) · [FDE-001](../../questions/20-role-tracks/01-fde-discovery.md) | 只给业务约束和验收，不给实现；迁移数据、权限、证据和测试 |
| [D30](curriculum/D30.md) | 最终验收、复盘和答辩 | [VER-001](../../questions/19-verification/01-project-deep-dive.md) · [VER-003](../../questions/19-verification/03-metrics-verification.md) · [VER-004](../../questions/19-verification/04-mock-interview-protocol.md) | 交付可复现作品、两条 Trace、评估证据；独立解释设计和限制 |

## 每周检查点如何使用

每周保存：稳定 fixture/schema 版本、参考提交、可执行命令、测试输出、一个失败案例与修复、一个闭卷变体。参考提交用来比较差异，不替代自己的工程。不必按自然日赶进度；完成失败复测后继续。最终 D29 的题材由同伴或读者在挑战开始时选取，例如内部 IT 手册与工单；只提供合成数据和契约，不提供参考实现。若自行选题已见答案，另换数据与约束并如实标记自评。

## 不强行纳入主线的专题

微调与对齐、多 Agent、A2A、模型网关、向量数据库集群、端侧推理、复杂框架与大规模负载属于角色扩展。根据 [背景路线](../../docs/LEARNING-PATHS.md) 和目标岗位挑选；不做过度工程化的「万能项目」。没有实际模型或真实部署前，只能陈述已通过的离线门禁。
