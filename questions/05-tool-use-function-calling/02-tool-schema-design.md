<!-- question-metadata
---
id: TOL-002
volume: 地基卷
chapter: 工具调用 / Function Calling
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
---
-->

# Q2. 怎么设计好用的工具 Schema，避免模型选错工具/填错参数？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-31 核验

[English](../../questions-en/05-tool-use-function-calling/02-tool-schema-design.md)

## 30 秒速答

> 把工具当成给模型用的 API：名称和描述说明操作及边界，参数用清晰类型、必填项和枚举约束，结果只返回下一步需要的字段。读写权限分开设计。Schema 合法只是第一关，业务范围、对象是否存在、用户权限和确认仍由应用检查。

## 原理图解

![TOL-002 — 原理图解](../../assets/diagrams/tol-002-schema.png)

源文件: [tol-002-schema.excalidraw](../../assets/diagrams/tol-002-schema.excalidraw).

比如课程检索有两个操作：`get_course_progress` 只读进度；`save_study_plan` 修改计划。不要把二者塞进一个 `manage_course(action, ...)` 万能接口，因为读写风险不同。

只读工具可以使用这样一段 JSON Schema（工具定义还需要名称与描述）：

```json
{
  "type": "object",
  "properties": {
    "course_id": {"type": "string", "description": "Current catalog course ID"},
    "detail": {"type": "string", "enum": ["summary", "lessons"]}
  },
  "required": ["course_id", "detail"],
  "additionalProperties": false
}
```

| 层 | 验什么 |
|---|---|
| Schema | `detail="all"` 不合规，缺 course_id 也不合规 |
| 业务规则 | `course_id="C999"` 结构合法，但目录中可能不存在 |
| 权限 | C101 存在，但请求者可能不是该学员 |
| 返回值 | 返回状态、进度、必要字段或明确错误，不交出整个用户记录 |

请求的用户身份取自已认证会话，不由模型传入任意 user_id。修改计划是独立写工具，存意图与版本，在需要确认时先展示参数。strict 模式只约束服务支持的 Schema 子集；不同供应商的可选字段和限制可能不同。应用仍要自行校验。

如何改工具描述：取一批真实、去敏的误调用，标出正确工具和参数；对照改前改后漏选率、误选率、非法参数率以及真正任务成功率。只有 Schema 通过率变高，不能说明业务效果变好。

## 追问链

**L1（概念层）**：Schema 通过了，能直接调工具吗？
→ 不能。先检查业务约束与会话权限；写操作另走审批策略。

**L2（工程层）**：两个工具老选错，先改哪里？
→ 对照真实请求核对两者职责。有相同权限与语义可考虑合并；风险不同就保持隔离，在描述中写清各自适用范围。

**L3（验真层）**：如何验证改描述有用？
→ 固定模型、候选工具和标注请求，比较工具选择、有效参数和完成率；把权限拦截与误选分开。

## 常见踩坑

- 把 Schema 当作访问控制。
- 把用户 ID 和租户 ID 交给模型决定。
- 返回原始响应中的隐私字段。

## 证据与来源

- [OpenAI — Function calling](https://developers.openai.com/api/docs/guides/function-calling) — 工具描述、参数 Schema、strict 与应用执行的约定。
- [Anthropic — Advanced tool use](https://www.anthropic.com/research/advanced-tool-use) — 按需加载工具和给复杂参数提供示例的案例。

## 过关标准（掌握门禁）

- [ ] 现场写一个只读和一个写入工具，并画出权限边界。
- [ ] 解释格式合法但读不到 C999 的原因。
- [ ] 为 Schema 改动设计带负例的评测。
