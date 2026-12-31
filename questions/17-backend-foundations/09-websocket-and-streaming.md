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

# Q9. LLM 流式输出该用 SSE 还是 WebSocket？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

国内高频 中 · 国内常见问法：流式输出断了怎么办？只收到半截 JSON，要不要执行？

## 30 秒速答

> 默认选 SSE。流式输出是单向的：服务端往客户端推 token，客户端中途不说话。SSE（Server-Sent Events，服务器推送事件）就是一条不关的 HTTP 响应，`text/event-stream` 格式。浏览器用 `EventSource` 接收时，断线会自动重连，还能带 `Last-Event-ID` 续传；走普通 HTTP，鉴权、日志、网关全不用改。WebSocket 是全双工（两边可以同时发消息）的长连接，适合双向高频消息，比如实时协作、语音通话、游戏。为单向推流上 WebSocket，等于白养一堆长连接状态。

## 原理图解

很多客户端背景的人第一反应是「实时推送当然 WebSocket」。后来对着协议看了一遍，选型其实只问一句话：**客户端要不要在同一条连接上随时说话？**

```mermaid
flowchart TD
    subgraph SSE["SSE：一条不关的 HTTP 响应"]
        A1[客户端] -->|POST 提问| B1[服务端]
        B1 -->|"event: delta<br/>data: {...}"| A1
        B1 -->|event: done| A1
    end
    subgraph WS["WebSocket：升级后的双向通道"]
        A2[客户端] <-->|帧：文本/二进制<br/>双向随时发| B2[服务端]
    end
    SSE ~~~ WS
```

两者摆在一起看：

- **方向**
  - SSE：单向，服务端 → 客户端
  - WebSocket：双向
- **协议**
  - SSE：普通 HTTP，响应体是事件流
  - WebSocket：HTTP 握手后升级（101），之后是帧协议
- **数据**
  - SSE：只有 UTF-8 文本
  - WebSocket：文本 + 二进制
- **断线重连**
  - SSE：浏览器 `EventSource` 自带，带 `Last-Event-ID`
  - WebSocket：自己写重连、心跳、续传
- **鉴权**
  - SSE：普通 HTTP 头、Cookie 照用（`EventSource` 不能加自定义头，见下）
  - WebSocket：握手时带，之后连接即身份
- **运维成本**
  - SSE：网关、CDN、日志按 HTTP 走
  - WebSocket：长连接要管心跳、连接数、发布时排空

**为什么主流模型 API 都用 SSE**：OpenAI 的流式响应文档写明走 SSE（`stream=true`），事件有类型，`response.output_text.delta` 带文本增量，`response.completed` 才算真完成。Anthropic 的 Messages API 同样是 SSE 事件序列。道理不复杂：生成是单向的，没必要为它维护双向通道。

**SSE 的三个坑，我都踩过或见人踩过：**

1. **代理缓冲**。Nginx 之类的反向代理默认可能把响应攒够一块再发，流式就变成「憋十秒，一次性吐完」。要关缓冲（比如 `X-Accel-Buffering: no`），响应头带 `Cache-Control: no-cache`。
2. **`EventSource` 加不了 `Authorization` 头**。浏览器原生 API 只收 URL 和 `withCredentials`。要带 token，要么用 Cookie 鉴权，要么自己用 `fetch` 读流手动解析，要么把短期票据放 query（注意别进日志）。移动端没这个限制，可以自己解析事件流。
3. **断线续传要服务端配合**。每个事件带 `id`，客户端重连时自动带上 `Last-Event-ID`，服务端从那个序号接着推。没给事件编号，断了就只能从头来，token 还得重新付费生成。WHATWG 的写法是：事件带了 `id`，浏览器把最后看到的 id 记下来，重连时放进 `Last-Event-ID` 请求头。

**半截 JSON 不要执行。** 工具调用的参数经常是一段 JSON，流式到达时可能只收到前一半。TCP 是字节流，一个网络包不等于一条完整事件。做法是先把增量放进缓冲，确认这条工具调用已经结束、JSON 能解析、字段通过校验，再执行。半截就执行，轻则参数缺字段，重则按残缺参数改了数据。重连之后还要去重：同一个事件 id 或同一个工具调用 id 只执行一次，否则续传会把已经做过的操作再做一遍。

**什么时候真该上 WebSocket**：语音对话（音频帧双向流）、多人协作编辑、需要服务端随时打断客户端的场景。还有一种：Agent 任务跑几分钟，中间要用户确认、要取消——但这也能用「SSE 推状态 + 普通 POST 发指令」拆开做，我更倾向拆开，每条通道职责单一，好排查。

**心跳别忘**。SSE 长时间没事件，中间的代理和负载均衡会把空闲连接掐掉。服务端每 15–30 秒发一行注释（`: ping`）保活，这是协议里留好的口子。

## 可运行 Lab

`labs/bke-009/lab.py` 零依赖。它把一段工具参数拆成几次到达的碎片，演示两件事：没收齐之前不执行；重连后同一个事件 id 不再执行第二次。先猜「半截 JSON 会不会被执行」，再跑。

## 动手

不用写服务端，拿任意模型 API 的流式接口练解析：

1. 用 `curl -N` 打一次流式请求（`-N` 关掉 curl 自己的缓冲），看原始事件长什么样：`event:` 行、`data:` 行、空行分隔。
2. 写个 30 行的解析器：按空行切事件，拼 `data` 里的文本增量，打印出来。注意一个网络包不等于一个事件，半截 JSON 是常态——先攒缓冲，见到空行再解析。
3. 中途断网再恢复，看客户端怎么重连、服务端有没有从断点续上。

第 2 步是面试常问的手写点：**TCP 是字节流，事件边界靠协议自己切**，这句话能说出口，说明你真写过。

## 追问链

**L1（概念层）**：SSE 和长轮询有什么区别？
→ 长轮询是「请求挂着，有消息就返回，客户端马上再发一个」，每条消息一次完整的 HTTP 往返，头开销大，延迟还抖。SSE 是一条响应一直开着，事件连着推。长轮询只剩兼容性这一个理由，现在基本不用。

**L2（工程层）**：流式只返回了半截 JSON，要不要先把工具跑起来？
→ 不要。等这条调用结束，JSON 能解析，并且通过参数校验，再执行。半截参数执行出去，错了很难撤回。

**L2（工程层）**：一万个用户同时看流式输出，服务端要注意什么？
→ 先算连接：每个流占一条连接、一个协程或线程槽，生成 60 秒就占 60 秒。线程池模型扛不住，要异步 IO。然后是背压（backpressure，下游读得慢时，上游不能一直往缓冲里塞数据）：客户端读得慢，服务端不能无限攒缓冲，攒到上限就断开或降速。最后是取消传播：用户关页面，服务端要感知断开，立刻停掉上游模型调用——不停，token 钱照烧。这三件答全，说明你上过线。

**L3（验真层）**：你说你做过流式输出，首 token 延迟多少？断线率多少？怎么测的？
→ 拿真实数字答：首 token 延迟的 P50/P95、流中断率、重连成功率，并说清每个比例的分母是请求数还是会话数、统计了多长时间。再说一次出过的问题，比如代理缓冲导致输出一次性到达，怎么发现、怎么改。没有就老实说没测过，并说清打算怎么埋点：在哪里记录首个 token 的时间，怎么判断一次流是中途断开。

## 常见踩坑

下面是准备建议，不是面试统计。

- 反向代理把响应攒成一块再发。流式会变成停很久然后一次吐完。不妨现在就试：用 `curl -N` 经过代理请求一次，看内容是逐段到达还是最后一起到达。
- 用浏览器的 `EventSource`，又想加 `Authorization` 头。这个 API 加不了自定义头。试着说出需要带 token 时的两种替代做法。
- 事件没有 id。断线之后只能从头再生成一遍。动手验证一下：看一眼自己的事件流，每条事件有没有 `id` 字段。
- 模型输出是单向的，却先上 WebSocket。多数对话场景 SSE 就够。合上文档，看看自己能不能说出你的场景里客户端是否需要在同一条连接上随时发消息。
- 半截 JSON 就执行工具。先缓冲，解析成功并通过校验再执行。检查办法是跑一遍 Lab，看没收齐的参数有没有被执行。
- 重连后续传，却没有按事件 id 去重，同一操作做了两次。不妨现在就试：模拟一次断线重连，看同一个事件 id 是否只处理一次。

## 证据与来源

- [WHATWG HTML Standard — Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html) — 官方一手：`EventSource` 接口、`text/event-stream` 格式、`Last-Event-ID` 重连语义
- [OpenAI — Streaming API responses](https://developers.openai.com/api/docs/guides/streaming-responses?api-mode=responses) — 官方一手：流式走 SSE、语义化事件类型、完成事件才算数
- [RFC 6455 — The WebSocket Protocol](https://www.rfc-editor.org/rfc/rfc6455.html) — 官方一手：握手升级与帧协议
- [Nginx 文档：ngx_http_proxy_module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) — `proxy_buffering` 默认开启，代理会先缓冲上游响应。2026-12-31 打开核对
- [MDN：EventSource](https://developer.mozilla.org/en-US/docs/Web/API/EventSource) — 构造参数只有 URL 和是否携带凭证，没有设置自定义请求头的参数。2026-12-31 打开核对
- 证据等级说明：协议事实为官方一手；「默认选 SSE」的选型判断是我的推断，依据是单向推流不需要双向通道

## 过关标准（掌握门禁）

- [ ] 闭卷口述 30 秒速答，并能说出选 WebSocket 的两个真场景
- [ ] 手写过 SSE 事件解析（缓冲 + 按空行切分），知道为什么不能按包解析
- [ ] 能讲清半截 JSON 为什么不能执行，以及重连后怎么避免做两次
- [ ] 跑通 Lab，并能解释没收齐和重复事件这两种情况
- [ ] 能讲清代理缓冲、`EventSource` 鉴权、断线续传三个坑
- [ ] L3 追问能用自己的项目数字回答，或老实说清埋点方案
