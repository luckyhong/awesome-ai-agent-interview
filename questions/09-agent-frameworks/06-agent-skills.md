<!-- question-metadata
---
id: FRM-006
volume: 分轨卷
chapter: 主流 Agent 框架
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
asked_in_interviews: 0
china_hot:
  tier: 高
  basis: "牛客 2026-08-18 至 10-18 统计：边界 47 位作者 / 59 场；Skill 怎么设计 45 位作者 / 52 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q6. Agent Skills 是什么？和 MCP、一段很长的系统提示有什么区别？

`分轨卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

国内高频 高 · 国内常见问法：有了 MCP 为什么还要 Skill？Skill 怎么按需加载？

## 30 秒速答

> Skill 是一个文件夹，里面至少有一份 `SKILL.md`。启动时只把名字和一句描述放进上下文；真用到了，再把正文读进来；脚本跑完只把输出给模型看。它解决的是「这类活该怎么干」。MCP 解决的是「怎么连上外部工具和数据」。Function Calling 是模型提出调用的格式。Workflow 是路径写在代码里。SubAgent 是另开一个有自己上下文的执行者。国内面试常把这五个放在一起问，先分层，再讲项目里怎么叠。

## 原理图解

先看三层加载：名字一直在，正文用到才读，附件更晚。

![Agent Skills 的三层加载](../../assets/diagrams/frm-006-skills.png)

源文件：[frm-006-skills.excalidraw](../../assets/diagrams/frm-006-skills.excalidraw)。

Anthropic 把加载拆成三层，这个设计值得讲清楚：

1. **元数据一直在**。`name` 和 `description` 启动就进系统提示。描述必须写清做什么、什么时候用，否则模型不会去翻这个文件夹。
2. **正文用到才读**。任务对上了，模型才去读 `SKILL.md`。
3. **附件按需拿**。参考文档读进上下文；脚本直接跑，代码本身不必塞进窗口。

所以 Skill 适合放流程、口径、检查清单。不适合把所有工具定义都塞进去——那是 MCP 或 Function Calling 的活。也不适合把公司全部制度写成一篇超长系统提示：每轮都付这笔 token，而且模型未必找得到那一句。

五个词不要答成同义词：

| 词 | 它解决的问题 |
|---|---|
| Function Calling | 模型怎么说出「调哪个、参数是什么」 |
| MCP | 外部工具和数据怎么按同一套约定接进来 |
| Skill | 这类活的步骤、口径、检查清单，用到才读 |
| Workflow | 步骤和分支事先写在代码里，模型不决定下一步走哪 |
| SubAgent | 把一块独立任务交给另一个执行者，通常带着自己的上下文窗口 |

CLI 是另一种接法：把已有命令行工具直接给 Agent 用。适合本地、已经有稳定命令的能力。要跨应用复用、要统一发现和权限时，再考虑 MCP。同一项能力三种都能接时，先问要不要出这台机器、要不要给别的应用复用。

安全上按装软件来对待。Skill 能指挥模型跑代码、读文件。来路不明的 Skill 先审计，尤其看有没有让它去访问不该访问的地址。

## 追问链

**L1（概念层）**：已经有 MCP 了，为什么还要 Skill？什么时候拆 SubAgent，什么时候一份 Skill 就够？
→ MCP 让模型够得着工具。Skill 告诉它这类活的做法。一个报销 Skill 可以写「先核对发票字段，再调财务 MCP」，两层叠在一起。步骤还能写在一份说明里、又不需要单独的上下文窗口，就先别拆 SubAgent。要隔离上下文、要并行、或者失败不能污染主对话，再拆。

**L2（工程层）**：Skill 越写越长，怎么办？
→ 拆文件。主文件只留主路径，填表、对账这种分支放到旁边的 markdown，用到再读。描述写含糊，模型要么不用，要么乱用。

**L3（验真层）**：你写过的 Skill，描述改过几版？改完之后误触发是变多还是变少？
→ 报出一个具体 Skill 的名字、它替代了哪段旧提示。再说描述怎么改的：原来怎么写、模型在什么情况下误触发或没触发、改了哪句话、改完用多少条测试问题验证、误触发从几次变成几次。只说「我们上了 Skills」不够。

## 常见踩坑

下面是准备建议，不是面试统计。

- 把 Skill 和 MCP 说成同一件事。Skill 管这类活怎么干，MCP 管怎么连上外部工具。试着用一个例子说明两者怎么叠在一起。
- 一上来就把 Skill 全文塞进系统提示，失去按需加载。回想一下，启动时进入上下文的是哪两部分？
- 脚本跑出来的长输出全部进上下文。合上文档，看看自己能不能说出脚本输出太长时怎么截断或只保留摘要。
- 把 Skill、MCP、Function Calling、Workflow、SubAgent 说成五种并列的「插件」。它们不在同一层。五个词各用一句话说清它解决什么问题，说不出来就还没分清。

## 证据与来源

- [Anthropic — Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) — 三层加载、目录结构、安全提醒
- [Agent Skills 格式规范](https://agentskills.io/specification) — 目录结构、SKILL.md 前置字段、按需披露。2026-12-31 打开核对
- [Anthropic — Equipping agents for the real world with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills) — 2025-10 的设计说明：按需披露，而不是一次塞满上下文
- 证据等级说明：机制为官方一手；「Skill 管做法、MCP 管连接」是我对两份文档的对照，面试时可以这么讲，但别说成官方原句

## 过关标准（掌握门禁）

- [ ] 闭卷说清 Skill、MCP、Function Calling、Workflow、SubAgent 各管什么
- [ ] 能讲出三层加载，以及为什么描述决定会不会被触发
- [ ] L3 能讲一次自己写过或审过的 Skill
