# 手绘图解

这里放难题的白板图。每张图有两份文件：

- `.png`：GitHub 上直接看。中文已经画进图片，不依赖读者电脑上的字体。
- `.excalidraw`：源文件。用 [Excalidraw](https://excalidraw.com) 打开就能改。

重新导出：

```bash
pip install pillow
python3 scripts/render_diagrams.py
```

本轮已配图：

| 题 | 图 |
|---|---|
| AGT-001 ReAct vs Plan-and-Execute | `agt-001-react-vs-plan.png` |
| AGT-002 Agent Loop | `agt-002-agent-loop.png` |
| TOL-001 Function Calling | `tol-001-function-calling.png` |
| RAG-001 RAG 链路 | `rag-001-pipeline.png` |
| MCP-002 MCP 架构 | `mcp-002-architecture.png` |
| MEM-001 记忆分层 | `mem-001-hierarchy.png` |
| MAS-001 多 Agent Supervisor | `mas-001-supervisor.png` |

还没配、下一轮优先画的：上下文压缩、评测三层指标、Prompt Injection 传播路径、Coding Agent 沙箱循环、Prompt Caching 命中条件。
