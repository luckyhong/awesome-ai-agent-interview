# 第四周 · 写入之前，先确定能不能写

[English](WEEK4.en.md) · [第三周](WEEK3.md) · [课程地图](CURRICULUM.md)

Alice 问完证书资格，希望把这份学习报告保存下来。一旦从查询变成写入，问题就不只是答案对不对了：是谁授权的、确认的是哪份报告、如果确认后课程数据变了怎么办、保存成功但客户端没收到回执怎么办？

这周把前三周的只读 Agent 接到一个本地报告交付模块。报告仍由 D13 的真实观察生成，模型不持有写工具。操作链路由应用控制。

| 单元 | 今天实现 | 必须亲手验证 |
| --- | --- | --- |
| [D16](curriculum/D16.md) | 可信主体、资源范围 | Alice 与 Bob 相互越权；无权和不存在同样拒绝 |
| [D17](curriculum/D17.md) | SQLite、事务与关联约束 | 中途异常回滚；重新打开数据库也不恢复已撤销权限 |
| [D18](curriculum/D18.md) | 报告预览、人工审批 | 预览零写；确认绑定内容、主体、课程和任务，有有效期 |
| [D19](curriculum/D19.md) | 原子写入、回执与幂等 | 真正退出子进程；提交前无副作用、提交后可找回回执 |
| [D20](curriculum/D20.md) | 安全验收 | 文档/工具结果/模型的假审批不能写；取消有明确边界 |

## 从自己的 D15 继续

先在自己的学习目录运行 `python check.py D15`，备份或提交改动。更新本仓库后，在课程目录执行：

```bash
python course.py upgrade ../../../my-academy-agent
```

Git 与 ZIP 读者均可按 [升级说明](START.md#后续每周如何继续) 更新课程源；命令指向原学习目录。

如果路径不同，替换命令中的路径。增量升级只复制第四周 TODO、测试与夹具，并升级未被修改的检查器；原有源码和 progress.md 不会被覆盖。D16 按教程检查旧入口的阶段上限。若有文件冲突，先比较，不要清空工程。原有 .gitignore 不会被改写；若缺少 `*.sqlite3` 和 `*.sqlite3-*`，请自行加入。

## 先用一份参考工程看完整路径

以下用于观察，不代替独立练习。新建一个空参考目录（需要 Python 3.11+，不需要 API Key）：

```bash
python course.py checkpoint D20 ../../../academy-reference-w4
cd ../../../academy-reference-w4
python -m academy_agent.report init
python -m academy_agent.report preview A report-1
```

输出中有结构化报告和 64 位十六进制 digest。先读报告：Alice 已完成 4/6 节，考试 85 分，但仍不符合证书规则。确认确实要保存的是这份报告，再将下面命令的 `DIGEST` 替换成刚看到的完整值（有效期从审批开始算 300 秒）：

```bash
python -m academy_agent.report approve A report-1 DIGEST
python -m academy_agent.report execute A report-1 DIGEST
python -m academy_agent.report receipt A report-1 DIGEST
python -m academy_agent.report execute A report-1 DIGEST
python -m academy_agent.report evaluate
python check.py D20
```

两次 execute 返回同一回执；本地 `academy-demo.sqlite3` 中只有一份报告和一条回执。也可以在 execute 之前运行 `cancel A report-1 DIGEST`，此后该任务不能执行。要重新确认，请另起任务。

## D20 后按自己的背景加练一项

- 开发基础较少：画出四张表和三种状态，不看提示复现一次拒绝。
- iOS、Android 或前端：草拟确认页面应展示哪些字段，以及响应丢失后如何恢复而不重复提交。
- 后端：核查回滚后的实际数据行，增加一个并发修改请求摘要的测试。
- QA、数据和平台：给故障矩阵补一个陌生场景，记录前置条件、数据库行数与复现结果。

所有人都走同一套主线验收；这里只是按背景加练，不需要分成四套课程。

## 实现边界

这是合成 Alice/Bob 的本地 SQLite 练习。可信调用方固定身份，不是登录系统；任何能编辑本地数据库或源码的人都能绕过应用边界。文件夹没有多租户隐私保护。预览不写数据库，审批只写意图元数据，真正业务效果仅是保存本地结构化报告；没有发邮件、发证书、外部支付或生产服务。哈希用于比对内容，不是签名或身份凭证。幂等保证限于同一数据库事务，不代表外部 API 的 exactly-once。以后 D21–D30 才加入 HTTP、异步任务、租约、恢复游标、部署与答辩。

[验收记录](VERIFICATION-W4.md) · 用自己的实现跑通拒绝和失败情形后，再读参考代码。

下一步：[第五周 / D21](WEEK5.md)。
