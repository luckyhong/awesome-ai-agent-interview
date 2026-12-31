<!-- question-metadata
---
id: CTX-003
volume: 区分卷
chapter: 上下文工程 Context Engineering
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/ctx-003/lab.py
asked_in_interviews: 0
---
-->

# Q3. "提前把所有信息塞进上下文" 和 "按需实时检索" 这两种范式怎么选？

`区分卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/10-context-engineering/03-just-in-time-context.md)

## 30 秒速答

> 核心且稳定的规则适合预加载；体积大、变化快或任务开始时不确定要用哪部分的信息适合按需取回。混合方案最自然，但不是自动优势：取回会增加延迟，也会漏证据。要用实际检索覆盖、token、延迟和任务成功率做同条件对照。

## 原理图解

课程助手需要稳定的服务约束，但不必每次请求塞入所有课程目录、证书规则和进度记录。

| 预加载 | 按需获取 |
|---|---|
| 一页服务边界、工具契约 | 当前课程信息、考试规则、实时进度 |
| 开销可预估、无额外查找 | 更小初始上下文、可适应不同任务 |
| 容易过期，内容过多影响效果 | 取回可能失败，需要回退和权限检查 |

模型只拿到索引 ID 与简短描述，必须真的调用合法读取工具才获得证据。取回失败要显式标记，不把旧摘要自动当作最新资料。论文 Lost in the Middle 在特定任务和模型上观察到信息位置影响表现；不能据此说所有关键内容都该重复放在两端，也不能改变指令层级。

对同一批请求比较全量、小固定前缀+检索和窄检索；记录缺证据、实际 token、查询次数及 P95。

## 可运行 Lab

[原理实验 labs/ctx-003](../../labs/ctx-003/lab.py)（Python 标准库，固定教学样本，不调用模型或真实服务）。

```bash
python3 labs/ctx-003/lab.py
(cd labs/ctx-003 && python3 test_lab.py)
```

固定文档表，len() 是字符数而非 token。正确主题能少读内容，但遇到未知标签或多主题不完整必须报告缺项；这不是语义检索器。

## 追问链

**L1（概念层）**：全量放入一定质量高吗？
→ 不。还要看证据是否有效、干扰与窗口。

**L2（工程层）**：取回失败如何处理？
→ 区分未知类别、权限拒绝和源不可用；缺必要事实则停止或澄清。

**L3（验真层）**：怎样证明省钱？
→ 真实计量 token 和查询开销，同时验证覆盖率不退化。

## 常见踩坑

- 把字符数当 token。
- 检索不到还是继续回答。
- 预加载过期业务状态。

## 证据与来源

- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — 上下文组织、按需获取和压缩的工程建议。
- [Lost in the Middle (Liu et al., 2023)](https://arxiv.org/abs/2307.03172) — 在论文任务与模型中的位置效应，不代表所有模型的指令规律。

## 过关标准（掌握门禁）

- [ ] 为课程助手选出预加载与按需内容。
- [ ] 跑 Lab 的完整、缺项与多证据请求。
- [ ] 设计等预算对照。
