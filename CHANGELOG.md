# 更新日志

本项目按天更新，记录每次新增/修订的内容。格式：`YYYY-MM-DD`。

## 2026-09-02

- 项目初始化：搭建整体架构（16 个分类、模板、贡献指南、自动索引脚本）
- 首批种子题目上线，覆盖 Agent 核心架构、Prompt 工程、RAG、多智能体系统、Context Engineering 等重点分类
- 新增题解图（Mermaid）：ReAct 循环、Plan-and-Execute、多智能体 Supervisor 模式、RAG 全链路、记忆分层架构
- 补充 11 道国内大中厂高频基础题，覆盖 LLM 基础（Tokenization/BPE、预训练三阶段、幻觉、模型量化、KV Cache）、Agent 定义辨析、微调（LoRA/QLoRA/灾难性遗忘）、传统评测指标（BLEU/ROUGE/Perplexity）、向量相似度计算
- 再补充 20 道经典高频题，16 个分类全部达到 5 题以上：Prompt（Self-Consistency、调优方法论）、记忆（多轮历史管理、个性化记忆）、工具调用（长耗时异步）、RAG（效果排查定位）、MCP（Server 开发）、框架（LangChain vs LlamaIndex）、上下文（指令衰减）、评估（RAG 评估指标）、向量库（索引增量更新）、系统设计（企业知识库问答、成本延迟优化、高并发服务）、安全（越狱防御、内容合规审核、隐私保护）、代码题（简易 RAG、历史裁剪、重试封装）
- 修正 `01-llm-fundamentals` 下 4 个文件的跨分类相对链接错误（`../../` 越级到了仓库根目录）
