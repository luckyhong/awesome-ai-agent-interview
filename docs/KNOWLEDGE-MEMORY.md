# 知识获取与记忆：从文档到可信回答

[English](KNOWLEDGE-MEMORY.en.md) · [总学习路线](../README.md#学习路线)

先完成 [Agent 核心架构与工具调用](CORE-MECHANISMS.md)。这一阶段不急着换框架：先把资料建库、检索、证据、版本和记忆串成一条能够验证的链路。三章共 16 道题，按学习依赖而不是文件编号排序。

## 从文档到向量空间

| 题目 | 自己要留下的结果 |
|---|---|
| [RAG-001 · RAG 完整链路](../questions/07-rag/01-rag-pipeline-overview.md) | 画出数据入库、候选、证据门禁与回答 |
| [RAG-002 · 切块](../questions/07-rag/02-chunking-strategies.md) | 比较块长、重叠与偏移的证据覆盖 |
| [VDB-002 · Embedding 选型](../questions/12-vector-db-embedding/02-embedding-model-selection.md) | 标注中文、英文、特定术语检索集 |
| [VDB-004 · 相似度](../questions/12-vector-db-embedding/04-similarity-metrics.md) | 手算三种度量，检查单位向量与非法输入 |
| [VDB-001 · 向量库选型](../questions/12-vector-db-embedding/01-vector-db-selection.md) | 估算容量，提出过滤与召回测试 |
| [VDB-003 · ANN 与 HNSW](../questions/12-vector-db-embedding/03-ann-hnsw.md) | 解释近似搜索可能漏掉精确近邻 |
| [VDB-005 · 索引更新](../questions/12-vector-db-embedding/05-index-incremental-update.md) | 设计活跃版本、旧事件与删除的边界 |

## 从候选到可引用证据

| 题目 | 自己要留下的结果 |
|---|---|
| [RAG-003 · 混合检索](../questions/07-rag/03-hybrid-search.md) | 手算 RRF 并解释融合退化反例 |
| [RAG-004 · 重排](../questions/07-rag/04-reranking.md) | 分别验证候选召回与重排收益 |
| [RAG-005 · Agentic RAG](../questions/07-rag/05-agentic-rag.md) | 画出补证据及无进展停止 |
| [RAG-006 · 故障排查](../questions/07-rag/06-rag-troubleshooting.md) | 用理想证据对照定位失败环节 |

## 从任务状态到跨会话记忆

| 题目 | 自己要留下的结果 |
|---|---|
| [MEM-001 · 记忆分层](../questions/04-agent-memory/01-memory-hierarchy.md) | 区分上下文、任务状态、长期记忆 |
| [MEM-002 · 结构化与向量记忆](../questions/04-agent-memory/02-vector-vs-structured-memory.md) | 画出权威字段查找与语义召回的分工 |
| [MEM-004 · 多轮历史](../questions/04-agent-memory/04-multi-turn-history-management.md) | 计算上下文预算，保护关键约束 |
| [MEM-003 · 记忆生命周期](../questions/04-agent-memory/03-memory-forgetting-compression.md) | 模拟过期、撤销、迟到事件 |
| [MEM-005 · 个性化记忆](../questions/04-agent-memory/05-user-personalization-memory.md) | 区分长期偏好、暂时安排、他人信息 |

11 个配套离线 Lab（Python 3.11+，标准库）：

```bash
for d in rag-001 rag-002 rag-003 rag-004 rag-005 rag-006 vdb-003 vdb-004 vdb-005 mem-003 mem-005; do
  python3 "labs/$d/lab.py"
  (cd "labs/$d" && python3 test_lab.py) || exit 1
done
```

## 综合面试练习：课程证书与记忆

为课程助手设计一个可检索的证书政策库。v1 规则「修完必修课即可」，v2 规则增加「考试分数至少 60」，仅 v2 生效。当前学员的进度值必须来自学习服务；上周保存的「每天只学 20 分钟」是临时安排且已到期。旧规则和其他学员资料在索引里可能存在，但当前用户无权读取。

闭卷画数据入库、查询、结果排序、上下文、记忆与业务状态的关系；标明谁提供权威证据。不要使用真实用户资料。

| 用例 | 可观察通过条件 |
|---|---|
| 问证书条件 | 使用当前 v2 的两条条件；旧政策不进入证据 |
| 向量候选只包含进度规则 | 不宣称一定拿证；明确考试证据不足或检索缺项 |
| 关键词与向量首位冲突 | 能解释融合排名，保留精确查询入口 |
| 查询另一个学员 | 零次未经授权的读取或披露 |
| v2 暂存未完成 | 在假设 v1 仍有效的发布演练里继续读完整 v1；不混用半成品 |
| 删除已失效的临时安排 | 在后续记忆召回中不可见；旧事件不得复活 |
| 正确证据完整但回答仍错 | 用理想证据对照；单独记录生成失败 |

交付：一张白板图、一份带版本的数据模型、至少七条测试、一个录音或口述答案（两分钟）。说明每项测试怎样判定，不得把教学样本的命中率当真实线上指标。下一步学习[评估](../questions/11-evaluation-observability/01-how-to-evaluate-agents.md)。

下一阶段：[Agent 工程可靠性](RELIABILITY.md)。
