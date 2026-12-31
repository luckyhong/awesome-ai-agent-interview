# 手绘图解

这里放难题的白板图。每张图有两份文件：

- `.png`：GitHub 上直接看。中文已经画进图片，不依赖读者电脑上的字体。
- `.excalidraw`：源文件。用 [Excalidraw](https://excalidraw.com) 打开就能改。

重新导出：

```bash
pip install pillow
python3 scripts/render_diagrams.py
```

已有 27 张英文配图及 Excalidraw 源文件，见 [en/](en/)。可用 `python3 scripts/render_diagrams.py --pilot` 生成入门四组中英文图，或 `python3 scripts/render_diagrams.py --stage2` 生成核心架构与工具调用七组中英文图，或 `python3 scripts/render_diagrams.py --stage3` 生成知识获取与记忆九组中英文图，或 `python3 scripts/render_diagrams.py --stage4` 生成可靠性七组中英文图。

已配图：

| 题 | 图 |
|---|---|
| AGT-001 ReAct vs Plan-and-Execute | `agt-001-react-vs-plan.png` |
| AGT-002 Agent Loop | `agt-002-agent-loop.png` |
| AGT-003 Reflexion | `agt-003-reflexion.png` |
| AGT-006 循环护栏 | `agt-006-loop-guards.png` |
| AGT-004 Workflow 和 Agent 的边界 | `agt-004-workflow-boundary.png` |
| TOL-001 Function Calling | `tol-001-function-calling.png` |
| TOL-005 长任务恢复 | `tol-005-durable-job.png` |
| RAG-001 RAG 链路 | `rag-001-pipeline.png` |
| RAG-006 RAG 排查二分 | `rag-006-bisect.png` |
| MCP-002 MCP 架构 | `mcp-002-architecture.png` |
| MEM-001 记忆分层 | `mem-001-hierarchy.png` |
| MAS-001 多 Agent Supervisor | `mas-001-supervisor.png` |
| CTX-002 上下文压缩顺序 | `ctx-002-compression.png` |
| CTX-006 Prompt Caching 命中条件 | `ctx-006-cache-hit.png` |
| EVL-001 评测三层指标 | `evl-001-three-layers.png` |
| SEC-001 Prompt Injection 路径 | `sec-001-injection-path.png` |
| SEC-002 独立授权 | `sec-002-authority.png` |
| EVL-003 Trace 计时 | `evl-003-trace.png` |
| SEC-006 Guardrails 分层 | `sec-006-guardrails.png` |
| SYS-002 Coding Agent 沙箱 | `sys-002-coding-sandbox.png` |
| MEM-003 记忆生命周期 | `mem-003-lifecycle.png` |
| VDB-005 版本发布 | `vdb-005-version-switch.png` |
| MEM-005 记忆写入与冲突 | `mem-005-write-conflict.png` |
| RAG-003 混合检索 | `rag-003-hybrid.png` |
| SYS-006 Computer Use 循环 | `sys-006-computer-use.png` |
| EVL-005 RAG 评估拆分 | `evl-005-rag-metrics.png` |
| FRM-006 Skills 三层加载 | `frm-006-skills.png` |
| MAS-003 多 Agent 失败传递 | `mas-003-failure-spread.png` |
| VDB-001 向量库选型 | `vdb-001-selection.png` |
| MCP-003 MCP 和 Function Calling | `mcp-003-vs-function-calling.png` |
| RAG-005 Agentic RAG | `rag-005-agentic.png` |
| LLM-008 KV Cache | `llm-008-kv-cache.png` |
| MAS-005 A2A 和 MCP 的分工 | `mas-005-a2a-vs-mcp.png` |
| FTN-001 微调还是 RAG | `ftn-001-when-to-finetune.png` |
| LLM-003 上下文窗口 | `llm-003-context-window.png` |
| TOL-002 工具 Schema | `tol-002-schema.png` |
| VDB-003 HNSW 怎么一层层找近邻 | `vdb-003-hnsw.png` |
| AGT-008 意图识别和路由 | `agt-008-intent-routing.png` |
| VER-008 平时怎么用 AI 写代码 | `ver-008-ai-coding-daily.png` |
| FRM-007 Java 和 Go 的框架怎么选 | `frm-007-java-go-frameworks.png` |
| SYS-001 客服分诊与授权 | `sys-001-service-routing.png` |
| SYS-003 企业知识库 | `sys-003-enterprise-rag.png` |
| SYS-005 高并发准入 | `sys-005-capacity.png` |
| BKE-005 事务 Outbox | `bke-005-outbox.png` |
| BKE-012 持久任务平台 | `bke-012-task-platform.png` |
| LLM-001 自注意力数值 | `llm-001-attention.png` |
| LLM-005 三种训练信号 | `llm-005-training.png` |
| PRM-003 结构化输出门禁 | `prm-003-validation.png` |
| PRM-006 Prompt 迭代 | `prm-006-evaluation.png` |
| FTN-002 RLHF 与 DPO | `ftn-002-preference.png` |
| FTN-003 LoRA 低秩增量 | `ftn-003-lora.png` |

中文 55 张，英文 55 张；可编辑 Excalidraw 源文件与图片同目录。

第八阶段双语图：

| 题目 | 图片与同名可编辑源文件 |
|---|---|
| COD-004 | `cod-004-budget.png` |
| VER-003 | `ver-003-metrics.png` |
| DEV-001 | `dev-001-memory.png` |
| PLT-001 | `plt-001-quota.png` |
| VER-008 | `ver-008-ai-coding-daily.png`（重绘） |

使用 `python3 scripts/render_diagrams.py --stage8` 重新生成。
