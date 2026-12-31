# 11C · 第二周验收

[English](VERIFICATION-W2.en.md) · [第二周入口](WEEK2.md) · [第一周记录](VERIFICATION.md)

这是 11C 的历史验收记录；最新阶段见 [第三周验收](VERIFICATION-W3.md)。

日期：2027-01-01。基线为 #36 合并提交 `9397d76f6e03300657870939d2cd7fb3c052b7c5`。以下是在 Linux / Python 3.12.16 实际运行的结果，三系统远端验收以对应 PR CI 为准，不是学员试学证据。

| 验收面 | 实际结果 |
| --- | --- |
| D01–D10 clean checkpoint | 每天从独立临时目录累计检查通过 |
| 同一工程逐日演进 | D01–D10 全部通过，D06 初始 TODO 正确失败 |
| 已发布 D05 的实际升级 | 从基线归档创建 D05，添加自定义 service.py 注释和 progress.md，升级、手动调整 CLI、完成 D06；两文件 SHA-256 前后相同，D05、D06 检查通过 |
| 升级保护 | 对自定义冲突文件拒绝写入；未修改旧应用；重复复制相同文件可安全结束 |
| 全量 unittest | 40 个命名方法（原 24 + 新 16）通过，含子用例 |
| W1 行为门禁 | 8/8，原 fixture，live=not_run |
| W2 回答门禁 | k=1 与 k=3 均为 8/8，包含弃答与澄清；故意改错 W2-01 得到 7/8，CLI 退出 1，恢复后退出 0 |
| 安全与边界 | 同分先过滤、过期版本与跨身份排除、同 ID 文本变更导致旧向量失效、偏移可切片、完整政策移除后同一未见查询转为弃答 |
| 图解 | 新增第二周架构和 D07 切块图双语 SVG，深浅配色、680/358px 本地渲染与引用有效性检查；未在实际手机 GitHub 客户端验证 |

## 固定夹具的检索结果

两种检索器共用 `week2-eval-v1` 的 8 个查询、固定 Alice 身份与 `week2-v0.2` 语料。6 个查询有相关块，宏 Recall@k 的分母为 6；另 2 个无相关块，单列误召情况。W2-05 有两个相关块，top-1 只命中一个时召回为 0.5。

| 检索器 | Recall@1 | Recall@3 | 无 gold 仍命中（@1 / @3） |
| --- | ---: | ---: | ---: |
| 词法 | 41.67% (2.5/6) | 83.33% (5/6) | 1/2 · 1/2 |
| 手造固定向量 | 91.67% (5.5/6) | 100% (6/6) | 2/2 · 2/2 |

W2-02/03：词法排序把 B 的规则误排到 A 后面；W2-04：credential 没有词面重合，固定向量能命中，但抽取式回答仍弃答。W2-06：问 Bob 的进度时只能搜索 Alice 可见资料，两个检索器均误召 Alice；W2-07：手造向量误召头像设置。更高召回不代表更可靠的回答。

手造向量不是实际 Embedding，上述结果不能用于判断任何模型优劣或真实数据质量。回答门禁检查狭窄的规则查询、明确拒答及引用一致性，不是开放域答案正确率。

## 复现

```bash
python course.py verify
python course.py checkpoint D10 ../../../academy-audit-w2
cd ../../../academy-audit-w2
python -m unittest discover -s tests
python -m academy_agent evaluate --json
python -m academy_agent.knowledge evaluate --k 1
python -m academy_agent.knowledge evaluate --k 3
```

在参考目录之外完成自己的独立变体。真实 Embedding、生成式回答、生产认证、工具调用、持久化、成本和真正学习者的迁移能力均未验证；不把本地夹具的通过率算作面试通过率。
