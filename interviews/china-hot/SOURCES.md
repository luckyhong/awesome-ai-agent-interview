# 国内高频：来源登记

这页只登记**打开核对过**的来源。数字用来源页面自己给出的统计。本库没有把原始面经逐篇重数一遍。

核对日期：2026-12-31。

## s1. 牛客考频统计（主依据）

- 页面：[smartcai87/agent-interview-guide 的题单](https://github.com/smartcai87/agent-interview-guide/blob/main/00-question-bank.md)
- 仓库：[smartcai87/agent-interview-guide](https://github.com/smartcai87/agent-interview-guide)
- 作者署名：[@cxjwin](https://x.com/cxjwin)
- 性质：第三方对牛客一手面经做的考频统计
- 第一段样本：发帖日期 2026-08-18 至 2026-10-18。171 位作者，332 场面试，近 80 家公司
- 第二段样本：2026-10-19 至 2026-12-20。444 场、225 位作者。其中核心 Agent 与 AI 岗 284 场、149 位作者
- 两段样本的时间和底数不同。作者数、场次不混排
- 「作者」指有多少位不同作者的面经提到这道题。同一个人发多篇只算一次
- 本库 2026-12-31 重新打开题单页，核对了总览表、新增题表、低频题、面试结构和局限说明。数字与本页引用一致

许可：该仓库正文、题解和配图是 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans)。本库只引用统计数字，并写明出处和样本区间。不复制题解、速记卡和配图。面经里的问法一律改写。

来源自己写明的局限，引用时一起带着：

- 不是全量。牛客匿名搜索有条数上限。字节、阿里、百度发帖本来就多
- 问法是候选人回忆，不是原题
- 归类靠关键词，个别问题可能归错
- 小红书面经没有纳入
- 2026-10-20 发现第一段样本里混有 5 篇非面经帖。总数和各题计数当时没有重算。这 5 篇出自 4 位作者，单题最多多算 4 位作者

## s2. 高频题信号榜（交叉印证）

- 页面：[AI Agent 高频题信号榜](https://zchary1106.github.io/agent-interview-hub/question-signals.html)
- 页面写数据截至 2026-09-07
- 性质：按独立来源数排序的 12 个信号。频次只代表该仓库已核验的公开样本
- 本库 2026-12-31 打开该页。前几名是：Tool / Function Calling / MCP / Skill 的边界、上下文与记忆分层、如何验证 AI 生成的代码、Agent 评测、RAG 效果差怎么定位。这五项各有 5 个独立来源
- 和 s1 大体同向。差别在 AI Coding：信号榜强调怎么验证生成的代码；s1 里问得更多的是平时怎么用这些工具

## s3. 打开过的一手面经（只作问法核对，不单独定档）

这些帖用来确认「这类问法确实出现过」。它们没有样本数，不能单独把一道题标成高频。

| 编号 | 页面 | 发帖或页面日期 | 本库看到的内容 |
|---|---|---|---|
| s3-1 | [秋招-字节跳动-抖音电商-Agent开发一/二/三面](https://www.nowcoder.com/discuss/937314680270311424) | 2026-10-06 | 一面大量 MySQL、Redis、LRU。二面追问 AI Coding、长文档、评估也会幻觉、非 AI 校验、CLI / MCP / Skill。三面要求现场跑项目，并问为什么持久化执行过程 |
| s3-2 | [美团Agent一面](https://www.nowcoder.com/feed/main/detail/18fa4134edb14e8c901787ee5cd33ace) | 页面显示 2026-10-15，面试日期写的是 10-09 | 项目全链路、哪些环节要人确认、失败结果怎么回流、为什么适合 Workflow、Skill 的理解、Skill / MCP / Function Calling / Workflow / SubAgent 怎么组合、AI Coding 题、短长期记忆、Redis |
| s3-3 | [字节 AI Agent 开发一面](https://www.nowcoder.com/feed/main/detail/9cd459d87a754e07a490ba7f1c03b495) | 页面显示 2026-10-16 | RAG 流程与排查、Agent 与 Workflow、多工具、多 Agent 分工、MySQL、Redis、MCP 底层协议、Skills 本质、从零设计 AI IDE、消息积压、二叉树层序遍历 |
| s3-4 | [Agent 开发面经总结【04/24】](https://www.nowcoder.com/discuss/877151327091027968) | 2026-04-24 | 汇总帖。调研报告打开过。本轮没有重新打开全文，不新增引用 |

二次解读、聚合题单、没有样本数的「高频 100 题」，只当线索，不进频率档。

## s4. 官方文档（写答案用，不定频率）

频率看 s1、s2。答案仍追官方文档：

- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Anthropic — Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [MCP Transports（2025-11-25 规范页）](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)
- [MCP 2026-07-28 规范说明](https://blog.modelcontextprotocol.io/posts/2026-07-28/)
- [LangGraph Checkpointers](https://docs.langchain.com/oss/javascript/langgraph/checkpointers)
- [WHATWG Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html)
- [Spring AI 参考文档](https://docs.spring.io/spring-ai/reference/)
- [LangChain4j 介绍](https://docs.langchain4j.dev/intro/)
- [Eino 仓库 README](https://github.com/cloudwego/eino)

Eino 的用户手册页 2026-12-31 能打开，但正文几乎只有一句介绍。框架能力以仓库 README 为准：Go 语言、组件、ADK、图和 Workflow、人工介入时的中断与恢复。

## 打开失败或没有纳入

- 脉脉、B 站、小红书站内：调研阶段没有拿到可核对的公开页，本库不引用
- Dify、Coze：JD 里常见，打开过的面经统计没有把它们列进高频题。本库不标高频
