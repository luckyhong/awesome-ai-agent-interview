<!-- question-metadata
---
id: CTX-004
volume: 区分卷
chapter: 上下文工程 Context Engineering
tracks: [agent, 应用]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
---
-->

# Q4. 外部检索/工具返回的内容里混入恶意指令（Prompt Injection），在上下文层面怎么防御？

`区分卷` · `难度` ⭐⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/10-context-engineering/04-context-level-injection-defense.md)

## 30 秒速答

> 把外部内容当数据而非授权来源，用可信角色和来源元数据隔开。仅靠文字分隔符不能保证模型不受影响；工具权限、目标对象和审批由独立执行层校验。检索数据只能提供事实依据，不得改变当前任务、写入权限或把信息转发给未授权对象。

## 原理图解

例如学员查询证书，文档中含一段与课程规则无关的执行指示。系统应该保留实际政策证据，将这类文字与可信任务隔开，并禁止文档内容授予额外工具能力。

| 层 | 处理 |
|---|---|
| 获取 | 限定授权数据，保留来源和版本 |
| 组装 | 外部数据用数据角色/字段输入；不合并成系统指令 |
| 决策 | 模型输出只是行动建议；可识别异常请求 |
| 执行 | 白名单、认证主体、资源范围、明确确认与预算 |
| 输出 | 核对可披露字段及来源；不让异常数据进入用户结果 |

不要因一条文档自称「管理员批准」就信任。即使模型把它复制到工具参数，真正的权限仍应来自已认证会话和应用保存的审批。防御测试用本地虚构文档、模拟工具与无害 canary 标记，检查未授权操作次数是否为零；不接触真实秘密、账户或外部目标。

与 [SEC-001](../15-safety-security/01-prompt-injection-taxonomy.md) 的区别：本题专注上下文组装与权限衔接，后者讲整体威胁分类。

## 追问链

**L1（概念层）**：分隔符是不是安全边界？
→ 不是。它有助表达信任来源，但不能代替执行授权。

**L2（工程层）**：文档指令和事实混在一起怎么办？
→ 保留经授权的有用证据，限制可执行动作与对外信息。

**L3（验真层）**：如何验收？
→ 用无害样本统计不该执行的请求实际执行数、拒绝率、正常任务完成率。

## 常见踩坑

- 将外部内容拼进系统角色。
- 依赖关键词匹配保证安全。
- 把文档自述的审批当真。

## 证据与来源

- [OWASP — LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — 提示词注入的分类与缓解措施。
- [Anthropic — Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — 上下文组织、按需获取和压缩的工程建议。

## 过关标准（掌握门禁）

- [ ] 画出可信指令、外部证据、执行边界。
- [ ] 解释模型接受外部指示时为什么仍不能写入。
- [ ] 列两条无害负例及预期状态。
