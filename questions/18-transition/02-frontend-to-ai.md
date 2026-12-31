<!-- question-metadata
---
id: TRN-002
volume: 转型卷
chapter: 转型卷
tracks: [应用]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
---
-->

# Q2. 前端如何转向 AI 应用工程？

`转型卷` · `难度` ⭐⭐⭐ · `轨道` 应用 · `证据` 作者推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/18-transition/02-frontend-to-ai.md)

## 30 秒速答

> 前端的价值不止聊天框，而是让不确定的多步执行可理解、可取消、可恢复。先补服务端鉴权、状态持久化和评测，再用一个真实的端到端演示证明用户看到的状态与系统事实一致。

## 原理图解

练习做一个文件问答页面：服务端每条事件分配单调序号，流中断后按任务与最后确认序号重放。收到相同事件只处理一次，审批按钮绑定动作 ID 和参数摘要，取消后迟到的内容不应复活任务。WHATWG SSE 支持 Last-Event-ID，但事件存储与授权重放仍是应用责任。

后端最小实现应有会话、身份、任务状态与固定数据集。把延迟拆成首字时间和完成时间，记录检索命中与回答质量，不以动画流畅证明模型更快。

## 追问链

**L1（概念）**：为什么不是直接渲染 token？
→ 状态和证据比文本更重要。

**L2（工程）**：重连是否自动补齐？
→ 需服务端持久事件和授权。

**L3（验真）**：怎样验？
→ 注入断线、重复、乱序、伪造任务 ID，核对界面和服务端状态。

## 常见踩坑

- 把客户端按钮当真正授权
- 用乐观 UI 冒充工具完成
- 只展示顺利的一条录屏。

## 证据与来源

- [WHATWG Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html)
- [MDN Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)
- [Anthropic agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

上面的练习方法与案例为编辑建议，不代表招聘统计或个人真实生产经历。

## 过关标准（掌握门禁）

完成 [流式输出](../17-backend-foundations/09-websocket-and-streaming.md) 与 [评估](../../docs/RELIABILITY.md) 练习，再独立做三种断线测试。
