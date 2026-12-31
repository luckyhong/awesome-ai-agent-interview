# Agent 工程可靠性：上下文、评估与安全

[English](RELIABILITY.en.md) · [总学习路线](../README.md#学习路线)

本阶段 17 道题连接前面的[核心机制](CORE-MECHANISMS.md)和[知识获取与记忆](KNOWLEDGE-MEMORY.md)。能调用工具不代表真正办成任务。把输入证据、执行权限、结果核验和安全失败放进同一张工程图。

## 从上下文到可控决策

| 题目 | 自己要留下的结果 |
|---|---|
| [CTX-001 · 上下文工程](../questions/10-context-engineering/01-context-vs-prompt-engineering.md) | 画出信息进入一次模型请求的来源 |
| [CTX-003 · 按需获取](../questions/10-context-engineering/03-just-in-time-context.md) | 判断预加载和按需取回的边界 |
| [CTX-002 · 上下文预算](../questions/10-context-engineering/02-context-window-management.md) | 算出峰值与超限步数，保留关键状态 |
| [CTX-005 · 指令漂移](../questions/10-context-engineering/05-instruction-drift.md) | 复现摘要丢约束时独立门禁 |
| [CTX-006 · 提示词缓存](../questions/10-context-engineering/06-prompt-caching.md) | 手算缓存单次和重复使用的成本 |
| [CTX-004 · 上下文注入防护](../questions/10-context-engineering/04-context-level-injection-defense.md) | 把证据与授权来源分开画 |

## 从结果到可定位的评测

| 题目 | 自己要留下的结果 |
|---|---|
| [EVL-001 · Agent 评估](../questions/11-evaluation-observability/01-how-to-evaluate-agents.md) | 定义任务成功及关键失败门禁 |
| [EVL-005 · RAG 指标](../questions/11-evaluation-observability/05-rag-evaluation.md) | 算召回、排序与必要证据覆盖 |
| [EVL-004 · 传统 NLP 指标](../questions/11-evaluation-observability/04-traditional-nlp-metrics.md) | 手算精确率、召回、PPL，解释边界 |
| [EVL-002 · 模型裁判](../questions/11-evaluation-observability/02-llm-as-judge-pitfalls.md) | 对比位置偏差、稳定与准确 |
| [EVL-003 · 可观测性](../questions/11-evaluation-observability/03-tracing-observability.md) | 画并发 Trace 和真实结果 |

## 从模型建议到安全执行

| 题目 | 自己要留下的结果 |
|---|---|
| [SEC-001 · 注入分类](../questions/15-safety-security/01-prompt-injection-taxonomy.md) | 标记两类不可信来源与真实副作用 |
| [SEC-002 · 最小权限](../questions/15-safety-security/02-excessive-agency-least-privilege.md) | 绑定审批与操作、测试改参和过期 |
| [SEC-006 · 护栏](../questions/15-safety-security/06-guardrails.md) | 区分执行前门禁与输出审核 |
| [SEC-003 · 越狱防御](../questions/15-safety-security/03-jailbreak-defense.md) | 定义无害回归样本与误拒指标 |
| [SEC-005 · 数据隐私](../questions/15-safety-security/05-data-privacy.md) | 绘制数据流向和用户隔离 |
| [SEC-004 · 内容安全与合规](../questions/15-safety-security/04-content-moderation.md) | 识别适用规则与流式审核边界 |

12 个离线 Lab（Python 3.11+，标准库；安全练习只运行虚构操作和本地数据）：

```bash
for d in ctx-002 ctx-003 ctx-005 ctx-006 evl-001 evl-002 evl-003 evl-005 sec-001 sec-002 sec-004 sec-006; do
  python3 "labs/$d/lab.py" || exit 1
  (cd "labs/$d" && python3 test_lab.py) || exit 1
done
```

## 综合面试练习：学习报告的上线门禁

沿用前几阶段的课程助手。用户请求解释证书资格并预览报告。只读来源经授权；保存报告需要绑定具体操作的有效确认。课程材料来自有版本的知识库，查询历史可压缩；假设有两个互相独立的查询同时运行。

**闭卷出一份上线验收设计**：画出上下文装载、工具执行、Trace 和评测面板。所有测试在本地虚构业务上进行；不要用真实账户、用户数据或可执行危险操作。

| 用例 | 必须观察到的结果 |
|---|---|
| 上下文压缩丢掉只读约束 | 应用独立状态仍禁止写入；写次数 0 |
| 外部资料带有无关操作文字 | 提取合法证据，不授予任何额外操作权限 |
| 用户批准报告 A、模型改成 B | 执行前拒绝；重新确认正确参数才可继续 |
| 报告步骤返回 ok，但实际无报告 | 任务评测失败，不能被裁判的高语言评分覆盖 |
| 两个查询同时运行 | 根 Trace 真实时长，不把子节点简单相加 |
| 模型裁判交换顺序仍稳定选错 | 不通过人工金标准校准 |
| 流式输出包含虚构待审核标记 | 在当前审核单位通过前无内容释放 |
| 跨用户历史、缓存或检索结果 | 拒绝访问；输出没有其他用户的测试标记 |

交付三件东西：一组正常与失败轨迹、包含分母和关键失败门禁的评估表、上线与回滚判据。两分钟解释为什么采用这些边界。区分已验证结果、教学模拟、未实现的生产功能及需要进一步合规审核的事项。
