<!-- question-metadata
---
id: BKE-002
volume: 地基卷
chapter: 后端地基
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
---
-->

# Q2. 鉴权怎么做：Session、JWT、OAuth、API Key 怎么选？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/17-backend-foundations/02-auth-and-security-basics.md)

## 30 秒速答

> 先认证身份，再逐资源授权。Session 常用服务端状态和会话 ID；JWT 是令牌格式，需验证签名、签发者、受众与期限，可以配撤销机制；OAuth 是委托授权，OIDC 才增加身份认证。API Key 识别调用凭证。Agent 的凭证和审批由执行层持有。

## 原理图解

一个用户要读取自己的学习进度。应用从可信认证中取得 user_id，不能用模型参数的 user_id 代替。课程资源服务再次校验归属。

| 机制 | 取舍 |
|---|---|
| Session | 易集中撤销；跨实例需共享状态/策略 |
| JWT | 本地验签可减少查 session；撤销仍需短期令牌、状态检查或撤销表 |
| OAuth | 代表用户访问第三方资源；限定 scope、受众及期限；按 RFC 9700 选择安全流程 |
| OIDC | 身份认证层，ID token 不等同 API access token |
| API Key | 服务/项目凭证，轮换、最小权限、秘密存储；不一定代表人 |

用应用内可信状态绑定工具、用户、资源、业务动作与批准。令牌不得进入模型提示、错误堆栈或公开日志；只传必要引用。Cookie 会话需 CSRF 防护，浏览器令牌存储考虑 XSS，服务间密钥不能复用为个人身份。

## 追问链

**L1 (概念层)**：JWT 是否自带权限？
→ 不。声明必须来自可信签发者，服务端验证并执行业务授权。

**L2 (工程层)**：撤权以后缓存还在怎么办？
→ 请求前重新核验关键权限，隔离缓存版本并阻断已撤销的读取。

**L3 (验真层)**：怎么证明不串用户？
→ 固定 A/B 两身份，对对象 ID、令牌受众、过期、权限和批准变更做拒绝测试；观察数据泄露和副作用为零。

## 常见踩坑

- 把 OAuth 当身份认证。
- 仅解码 JWT 不验签。
- 让模型选择真正凭据或身份。

## 证据与来源

- [RFC 9700 — OAuth 2.0 Security BCP](https://www.rfc-editor.org/rfc/rfc9700.html) — OAuth 安全最佳实践。
- [RFC 8725 — JWT BCP](https://www.rfc-editor.org/rfc/rfc8725.html) — JWT 验证实践。
- [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html) — 身份层与 OAuth 区分。

## 过关标准（掌握门禁）

- [ ] 画登录身份与业务资源授权的分离。
- [ ] 说出四种机制的适用范围。
- [ ] 列出跨租户、过期及错误权限验证。
