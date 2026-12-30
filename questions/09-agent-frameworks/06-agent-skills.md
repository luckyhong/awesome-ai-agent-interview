---
id: FRM-006
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-29
half_life_days: 90
asked_in_interviews: 0
---

# Q6. Agent Skills 是什么？和 MCP、一段很长的系统提示有什么区别？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-29 核验

## 30 秒速答

> Skill 是一个文件夹，里面至少有一份 `SKILL.md`。启动时只把名字和一句描述放进上下文；真用到了，再把正文读进来；脚本跑完只把输出给模型看。它解决的是「这类活该怎么干」。MCP 解决的是「怎么连上外部工具和数据」。系统提示则是每轮都在的固定规矩。三件事别混着答。

## 原理图解

先看三层加载：名字一直在，正文用到才读，附件更晚。

![Agent Skills 的三层加载](../../assets/diagrams/frm-006-skills.png)

源文件：[frm-006-skills.excalidraw](../../assets/diagrams/frm-006-skills.excalidraw)。

Anthropic 把加载拆成三层，这个设计值得讲清楚：

1. **元数据一直在**。`name` 和 `description` 启动就进系统提示。描述必须写清做什么、什么时候用，否则模型不会去翻这个文件夹。
2. **正文用到才读**。任务对上了，模型才去读 `SKILL.md`。
3. **附件按需拿**。参考文档读进上下文；脚本直接跑，代码本身不必塞进窗口。

所以 Skill 适合放流程、口径、检查清单。不适合把所有工具定义都塞进去——那是 MCP 或 Function Calling 的活。也不适合把公司全部制度写成一篇超长系统提示：每轮都付这笔 token，而且模型未必找得到那一句。

安全上按装软件来对待。Skill 能指挥模型跑代码、读文件。来路不明的 Skill 先审计，尤其看有没有让它去访问不该访问的地址。

## 追问链

**L1（概念层）**：已经有 MCP 了，为什么还要 Skill？
→ MCP 让模型够得着工具。Skill 告诉它这类活的做法。一个报销 Skill 可以写「先核对发票字段，再调财务 MCP」，两层叠在一起。

**L2（工程层）**：Skill 越写越长，怎么办？
→ 拆文件。主文件只留主路径，填表、对账这种分支放到旁边的 markdown，用到再读。描述写含糊，模型要么不用，要么乱用。

**L3（验真层）**：你写过的 Skill，描述改过几版？改完之后误触发是变多还是变少？
→ 报得出一个具体 Skill 的名字、它替代了哪段旧提示、以及一次误触发怎么修的，才算写过。只说「我们上了 Skills」不够。

## 常见踩坑

- 把 Skill 和 MCP 说成同一件事。Skill 管这类活怎么干，MCP 管怎么连上外部工具。
- 一上来就把 Skill 全文塞进系统提示，失去按需加载。
- 脚本跑出来的长输出全部进上下文。

## 证据与来源

- [Anthropic — Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) — 三层加载、目录结构、安全提醒
- [Anthropic — Equipping agents for the real world with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills) — 2025-10 的设计说明：按需披露，而不是一次塞满上下文
- 证据等级说明：机制为官方一手；「Skill 管做法、MCP 管连接」是我对两份文档的对照，面试时可以这么讲，但别说成官方原句

## 过关标准（掌握门禁）

- [ ] 闭卷说清 Skill、MCP、系统提示各管什么
- [ ] 能讲出三层加载，以及为什么描述决定会不会被触发
- [ ] L3 能讲一次自己写过或审过的 Skill
