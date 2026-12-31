<!-- question-metadata
---
id: BKE-009
volume: 地基卷
chapter: 后端地基
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
lab: labs/bke-009/lab.py
asked_in_interviews: 0
china_hot:
  tier: 中
  basis: "牛客 2026-08-18 至 10-18 统计：26 位作者 / 31 场"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31

---
-->

# Q9. LLM 流式输出该用 SSE 还是 WebSocket？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/17-backend-foundations/09-websocket-and-streaming.md)

国内高频 中 · 国内常见问法：流式输出断了怎么办？只收到半截 JSON，要不要执行？

## 30 秒速答

> 单向任务进度优先评估 SSE：HTTP 事件流可带 ID，重连可按游标补发，但服务端必须持久保存事件。双向连续交互如语音协作可用 WebSocket。流中 JSON 片段不能直接执行工具，完整参数、权限与操作回执另有门禁。

## 原理图解

SSE 使用 text/event-stream，事件由空行分隔，可包含 id、event、data。EventSource 重连带 Last-Event-ID；如果历史已过保留期，应用应提示游标失效并从可信状态快照恢复。浏览器原生 EventSource 不能任意设置自定义请求头；鉴权可用符合安全设计的 Cookie 或 fetch streaming 等方案，网关缓冲、心跳、超时都要测试。

| 路径 | 关注点 |
|---|---|
| SSE | 单向、事件顺序/重连、代理缓冲、断开与任务解耦 |
| WebSocket | 双向协议、心跳、背压、鉴权、重连 |
| 普通 GET | 短任务或状态轮询；不必强制流式 |

模型工具调用的多个增量可能交错，应按 invocation/call ID 独立拼接、按事件 ID 去重；完成信号后解析类型和必填字段，再做授权及幂等执行。重连同一事件不等于新工具调用。前端取消请求并不保证远端动作撤销。

## 可运行 Lab

[本地实验](../../labs/bke-009/lab.py)

```bash
python3 labs/bke-009/lab.py
(cd labs/bke-009 && python3 test_lab.py)
```

标准库模拟按调用 ID 组装及事件去重；不实现 SSE 协议或真实工具副作用。

Lab 对完整 JSON 拒绝重复键、额外字段和非法事件包；即使成功组装，也只是待授权，不执行工具。

## 追问链

**L1 (概念层)**：SSE 保证自动续传吗？
→ 提供重连与游标机制；服务端负责历史保留和授权查询。

**L2 (工程层)**：两条函数参数流交错怎么办？
→ 按调用 ID 分开缓冲；事件 ID 标识片段，不与调用 ID 混用。

**L3 (验真层)**：怎样验收？
→ 中途断网、重连、重复/交错片段、无效 JSON、过期游标、跨租户和完成后重放。

## 常见踩坑

- 把半截 JSON 当工具参数。
- 一份全局 buffer 混合不同调用。
- 把断开连接当取消成功。

## 证据与来源

- [WHATWG — Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html) — SSE 格式、重连及 Last-Event-ID。
- [RFC 6455 — WebSocket](https://www.rfc-editor.org/rfc/rfc6455.html) — 双向帧协议。
- [NGINX — proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) — 代理缓冲配置。
- [国内高频来源](../../interviews/china-hot/SOURCES.md)：调研样本不是本仓库真实面经。

## 过关标准（掌握门禁）

- [ ] 比较 SSE、WebSocket、轮询。
- [ ] 跑交错和重复片段实验。
- [ ] 设计事件游标保留与失效策略。
