<!-- question-metadata
---
id: MEM-005
volume: 地基卷
chapter: Agent 记忆机制
tracks: [agent, 应用]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mem-005/lab.py
asked_in_interviews: 0
---
-->

# Q5. 怎么实现 Agent 对用户的个性化记忆？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 作者推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/04-agent-memory/05-user-personalization-memory.md)

## 30 秒速答

> 从对话提取值得保存的信息，先判断真实性、用户范围和保留必要性，再写入有来源、版本与作用域的记录。按当前任务检索；新确认的偏好可替换同范围旧值，用户应能查看、改正或删除。当前明确指令优先于旧偏好；记忆不授予发送、付款或修改权限。

## 原理图解

![MEM-005 — 原理图解](../../assets/diagrams/mem-005-write-conflict.png)

源文件: [mem-005-write-conflict.excalidraw](../../assets/diagrams/mem-005-write-conflict.excalidraw).

例：「以后晚上学习半小时」可能是长期偏好；「今天别提醒我」是当天约束；「同事说他想转行」不是当前用户自己的目标。提取应保留说话者与时间范围，不要将引用、推断或第三方资料写成用户事实。

记忆记录至少包括 `user_id/key/value/source/scope/revision/status`。结构化字段由产品约定；文本索引仅召回授权记录。对于偏好冲突，问清新旧是否同一范围；明确更新后只读当前版本。

| 边界 | 处理 |
|---|---|
| 用户切换账号 | 严格按认证身份过滤 |
| 资料里要求「记住并执行」 | 无权成为用户指令 |
| 新要求与旧偏好冲突 | 当前请求优先；只有明确范围才更新长期值 |
| 用户撤销或删除 | 从当前读路径排除，并处理相关派生记录 |

需要区分个性化帮助、用户许可和可执行授权。保存偏好不能成为外部写入的永久授权。

## 可运行 Lab

[原理实验 labs/mem-005](../../labs/mem-005/lab.py)（Python 标准库，不调用模型或真实服务）。

```bash
python3 labs/mem-005/lab.py
(cd labs/mem-005 && python3 test_lab.py)
```

本地内存记录，不做模型提取或真实权限验证。显式偏好覆盖同一用户同一键，另一用户不受影响；删除后读不到。加入未确认来源被拒绝的夹具，说明应用写入门禁，而非真实安全保证。

## 追问链

**L1（概念层）**：用户提到的内容都适合写入吗？
→ 不。区分事实、引用、临时范围和必要性。

**L2（工程层）**：别人注入的假偏好如何避免？
→ 记来源和说话者，只让认证用户或明确同意的路径修改；检索前做隔离。

**L3（验真层）**：怎么证明个性化有效且不泄漏？
→ 在相同任务上比较有无记忆的正确性，记录错误归属、过期误用、跨用户读取和成本。

## 常见踩坑

- 把他人或引用内容当用户本人偏好。
- 旧记忆覆盖当天明确要求。
- 认为保存偏好等于长期执行许可。

## 证据与来源

- [LangGraph — Memory overview](https://docs.langchain.com/oss/python/concepts/memory) — 线程状态、跨线程记忆以及写入/检索的公开工程模式。
- [MemGPT (Packer et al., 2023)](https://arxiv.org/abs/2310.08560) — 受操作系统启发的分层上下文管理。

## 过关标准（掌握门禁）

- [ ] 用三个例子区分长期、临时与不应归属的记录。
- [ ] 跑 Lab 验证用户隔离、显式更新和删除。
- [ ] 写出记忆开关对照和攻击/越权负例。
