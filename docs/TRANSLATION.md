# 英译进度

原则：先把入口和学习路线译完，题目少译、译准。没译的题继续链到中文原文，不放机翻草稿。

核验日期：2026-12-31。

## 已完成

| 内容 | 英文文件 |
|---|---|
| 仓库入口 README | [README.en.md](../README.en.md)，[README_EN.md](../README_EN.md) 指向同一页 |
| 按出身分流的学习路径 | [LEARNING-PATHS.en.md](LEARNING-PATHS.en.md) |
| AGT-007 什么是 AI Agent | [questions-en/03-agent-fundamentals/07-what-is-an-agent.md](../questions-en/03-agent-fundamentals/07-what-is-an-agent.md) |
| AGT-001 ReAct 和 Plan-and-Execute | [questions-en/03-agent-fundamentals/01-react-vs-plan-and-execute.md](../questions-en/03-agent-fundamentals/01-react-vs-plan-and-execute.md) |
| TOL-001 Function Calling | [questions-en/05-tool-use-function-calling/01-function-calling-mechanism.md](../questions-en/05-tool-use-function-calling/01-function-calling-mechanism.md) |
| RAG-001 RAG 完整链路 | [questions-en/07-rag/01-rag-pipeline-overview.md](../questions-en/07-rag/01-rag-pipeline-overview.md) |
| MCP-001 MCP 是什么 | [questions-en/08-mcp-protocol/01-what-is-mcp.md](../questions-en/08-mcp-protocol/01-what-is-mcp.md) |
| EVL-001 怎么评估 Agent | [questions-en/11-evaluation-observability/01-how-to-evaluate-agents.md](../questions-en/11-evaluation-observability/01-how-to-evaluate-agents.md) |
| AGT-002 Agent Loop | [questions-en/03-agent-fundamentals/02-agent-loop-state-machine.md](../questions-en/03-agent-fundamentals/02-agent-loop-state-machine.md) |
| MEM-001 记忆分层 | [questions-en/04-agent-memory/01-memory-hierarchy.md](../questions-en/04-agent-memory/01-memory-hierarchy.md) |
| MCP-002 MCP 架构 | [questions-en/08-mcp-protocol/02-mcp-architecture.md](../questions-en/08-mcp-protocol/02-mcp-architecture.md) |
| LLM-003 上下文窗口 | [questions-en/01-llm-fundamentals/03-context-window-and-long-text.md](../questions-en/01-llm-fundamentals/03-context-window-and-long-text.md) |
| LLM-006 幻觉 | [questions-en/01-llm-fundamentals/06-hallucination.md](../questions-en/01-llm-fundamentals/06-hallucination.md) |
| LLM-002 采样参数 | [questions-en/01-llm-fundamentals/02-sampling-parameters.md](../questions-en/01-llm-fundamentals/02-sampling-parameters.md) |
| LLM-001 自注意力 | [questions-en/01-llm-fundamentals/01-self-attention-mechanism.md](../questions-en/01-llm-fundamentals/01-self-attention-mechanism.md) |
| LLM-004 Token 怎么切 | [questions-en/01-llm-fundamentals/04-tokenization-bpe.md](../questions-en/01-llm-fundamentals/04-tokenization-bpe.md) |
| RAG-002 切块 | [questions-en/07-rag/02-chunking-strategies.md](../questions-en/07-rag/02-chunking-strategies.md) |
| RAG-003 混合检索 | [questions-en/07-rag/03-hybrid-search.md](../questions-en/07-rag/03-hybrid-search.md) |
| TOL-002 工具 Schema | [questions-en/05-tool-use-function-calling/02-tool-schema-design.md](../questions-en/05-tool-use-function-calling/02-tool-schema-design.md) |
| RAG-006 RAG 排查 | [questions-en/07-rag/06-rag-troubleshooting.md](../questions-en/07-rag/06-rag-troubleshooting.md) |
| CTX-002 上下文管理 | [questions-en/10-context-engineering/02-context-window-management.md](../questions-en/10-context-engineering/02-context-window-management.md) |
| CTX-006 Prompt Caching | [questions-en/10-context-engineering/06-prompt-caching.md](../questions-en/10-context-engineering/06-prompt-caching.md) |
| LLM-005 训练阶段 | [questions-en/01-llm-fundamentals/05-pretrain-sft-alignment.md](../questions-en/01-llm-fundamentals/05-pretrain-sft-alignment.md) |
| LLM-008 KV Cache | [questions-en/01-llm-fundamentals/08-kv-cache.md](../questions-en/01-llm-fundamentals/08-kv-cache.md) |
| AGT-004 Agent 和 Workflow 的边界 | [questions-en/03-agent-fundamentals/04-agent-vs-workflow.md](../questions-en/03-agent-fundamentals/04-agent-vs-workflow.md) |
| AGT-008 意图识别和路由 | [questions-en/03-agent-fundamentals/08-intent-recognition-and-routing.md](../questions-en/03-agent-fundamentals/08-intent-recognition-and-routing.md) |
| RAG-004 重排序 | [questions-en/07-rag/04-reranking.md](../questions-en/07-rag/04-reranking.md) |
| MCP-003 MCP 和 Function Calling | [questions-en/08-mcp-protocol/03-mcp-vs-function-calling.md](../questions-en/08-mcp-protocol/03-mcp-vs-function-calling.md) |
| CTX-001 上下文工程和提示词工程 | [questions-en/10-context-engineering/01-context-vs-prompt-engineering.md](../questions-en/10-context-engineering/01-context-vs-prompt-engineering.md) |
| EVL-002 LLM-as-Judge 的坑 | [questions-en/11-evaluation-observability/02-llm-as-judge-pitfalls.md](../questions-en/11-evaluation-observability/02-llm-as-judge-pitfalls.md) |

题目：28 / 126。

核心五题 AGT-007、AGT-002、TOL-001、RAG-001、EVL-001 已按新版同步；其中四张 PNG 和可编辑源图已有英文版本（assets/diagrams/en）。未增加英译题数。

已有译文按 2026-12-31 的中文原题核对过：13 篇补上了国内高频标注、后来新增的常见踩坑，以及重写后的原理段；LLM-002、LLM-004、RAG-003 与中文一致，未改。

## 还没译

其余 98 道题、各分类 README、CONTRIBUTING、CHANGELOG、题目里的白板图文字。学习路线第 1 段和第 2 段已经译完，第 3 段的前四题也已译完。尚未英译的步骤，英文 README 直接链到中文原题。

下一轮优先补 LLM 基础剩下的量化（LLM-007）、Agent 基础剩下的 Reflexion 和防死循环（AGT-003、AGT-006），再看工具调用、RAG、MCP、记忆和上下文工程的其余题。
