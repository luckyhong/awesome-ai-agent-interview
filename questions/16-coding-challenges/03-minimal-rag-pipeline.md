<!-- question-metadata
---
id: COD-003
volume: 地基卷
chapter: 手写代码题
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/cod-003/lab.py
asked_in_interviews: 0
---
-->

# Q3. 手写最简 RAG 检索流程

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/16-coding-challenges/03-minimal-rag-pipeline.md)

## 30 秒速答

> 离线切块并建立同一特征空间下的索引；在线向量化查询，计算相似度，按分数排序。低分或空结果时弃答而不是强塞 Top-K。生成阶段只基于获授权的证据，并检查引用与答案是否相符。

## 原理图解

练习不用外部模型：中文按单字、其他词按正则切分，统计稀疏词频，用余弦点积除以两个向量范数。窗口按字符而非 token 切，overlap 必须小于 size。查询「退款期限」应返回包含退款的材料；查询 ZXQW 应返回空列表，不要让零分项凑足 K。

这是词面检索，不理解同义句，也不生成答案；不能把它叫作语义 embedding 的效果测评。生产先过滤租户/权限，向量模型及版本一致，保留 chunk ID 与文档版本；阈值应由验证集校准。

## 可运行 Lab

先独立实现，再和本地参考代码及测试对照。

[参考实现](../../labs/cod-003/lab.py)

```bash
python3 labs/cod-003/lab.py
(cd labs/cod-003 && python3 test_lab.py)
```

切块和稀疏余弦实际计算，低分弃答；不生成答案。

## 追问链

**L1（概念）**：为何同一 embedding 版本？
→ 不同空间的距离不可直接比较。

**L2（工程）**：Top-K 如何选？
→ 看召回、噪声、上下文预算，并按查询分组。

**L3（验真）**：无关问题怎样验？
→ 零向量、非空无关词和空索引都应弃答。

## 常见踩坑

- 把词频当语义检索
- 用字符数冒充 token 数
- 把检索命中当回答正确。

## 证据与来源

- [RAG paper](https://arxiv.org/abs/2005.11401v4)
- [LangChain chunking](https://docs.langchain.com/oss/python/langchain/chunking)
- [Recursive splitter](https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter)

## 过关标准（掌握门禁）

手写切块、余弦和 Top-K 过滤；加入同义表达和一条无关长文，记录命中/失败并解释为什么稀疏方法不够。
