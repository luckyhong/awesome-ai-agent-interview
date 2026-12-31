<!-- question-metadata
---
id: LLM-003
volume: 地基卷
chapter: LLM 基础必备
tracks: [agent, 应用]
difficulty: 2
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/llm-003/lab.py
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：上下文太长 49 位作者 / 64 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q3. LLM 的上下文窗口是什么？为什么不能无限大？

`地基卷` · `难度` ⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/01-llm-fundamentals/03-context-window-and-long-text.md)

国内高频 高 · 国内常见问法：文档超过窗口怎么办？一两百页的材料怎么处理？

## 30 秒速答

> 上下文窗口限定一次推理可处理的 token 数量，具体接口还可能有独立输出上限和推理 token 计量。窗口受计算、显存及模型训练长度约束；装得下也不保证正确使用中间信息。先留输出预算，再组织必要输入，超限明确停或拆分。

## 原理图解

假设模型总窗口 8192 token，留 2048 输出，输入预算 6144。可信指令 500、任务和必要状态 400、历史 1500、检索证据 3000、工具结果 900：共 6300，超 156。先剪非关键历史或外部化大结果，不丢批准、身份、必要证据。如果不可压缩内容本身超预算，应拆任务或报告限制。

标准稠密注意力随序列变长计算增长，KV Cache 也随保留长度增长。模型的有效利用范围取决于训练、任务、位置与干扰；Lost in the Middle 的实验说明某些情景存在位置敏感性，不证明所有模型都偏好首尾。设计对照时将同一证据置首/中/尾，保持 token 总长、其他文本和任务一致，测实际回答与必要证据。

长窗口、RAG 和摘要互补：检索缩小不相关材料，摘要有损，关键状态独立持久化。API 限制和 tokenizer 以版本文档及真实计量为准。

![Q3. LLM 的上下文窗口是什么？为什么不能无限大？](../../assets/diagrams/llm-003-context-window.png)

[可编辑源文件](../../assets/diagrams/llm-003-context-window.excalidraw)

## 可运行 Lab

[本地实验](../../labs/llm-003/lab.py)

```bash
python3 labs/llm-003/lab.py
(cd labs/llm-003 && python3 test_lab.py)
```

离线预算及人为位置权重；明确位置偏置是构造假设，不代表模型。

## 追问链

**L1 (概念层)**：100 万窗口可以把数据库全塞进去？
→ 即使装得下，成本、权限、噪声与证据利用仍需评估。

**L2 (工程层)**：怎么处理超限？
→ 预留生成预算，保留必要状态，剪历史或拆分；不能通过删关键约束凑长度。

**L3 (验真层)**：如何测试位置影响？
→ 固定同一语料、长度及问题，仅移动关键证据位置；记录不同位置成功率。

## 常见踩坑

- 把窗口大小理解为记忆数据库。
- 玩具位置函数当真实模型测量。
- 忽略输出或推理预算。

## 证据与来源

- [Liu et al. — Lost in the Middle](https://arxiv.org/abs/2307.03172) — 特定模型与任务的位置实验。
- [Vaswani et al. — Attention Is All You Need](https://arxiv.org/abs/1706.03762) — 缩放点积、多头与 mask。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本不是本仓库真实面经。

## 过关标准（掌握门禁）

- [ ] 手算 156 token 超限。
- [ ] 运行预算实验；区分假设位置偏置与实测。
- [ ] 设计真实模型的首中尾公平对照。
