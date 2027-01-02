# 第二周 · 让答案有出处

[English](WEEK2.en.md) · [第一周](START.md) · [课程地图](CURRICULUM.md)

你已经有了模型接口、校验和评测。现在把「模型可能知道」变成「应用能找到这段资料」。本周不用向量数据库或新依赖，先用少量合成资料弄清楚检索系统每一层的职责。

| 单元 | 今天写什么 | 能证明什么 |
| --- | --- | --- |
| [D06](curriculum/D06.md) | 版本化文档 | 过期与不可见资料不进入候选集 |
| [D07](curriculum/D07.md) | 切块与原文定位 | 任意引用能按版本和偏移回到原文 |
| [D08](curriculum/D08.md) | 词法排序 | 观察词面命中、误排与零命中 |
| [D09](curriculum/D09.md) | 固定向量对照 | 余弦计算、排序、漏召与误召 |
| [D10](curriculum/D10.md) | 引用、拒答、评测 | 依据完整证据回答，缺证据不猜 |

这里实现的是检索与抽取式引用基线，不是完整的生成式 RAG。第一周模型问答仍可运行，但尚未把证据交给模型生成回答；没有真实 Embedding、在线服务、业务工具或生产身份认证。CLI 固定使用虚构身份 Alice，不能靠输入切换；保存在本地的合成文件对文件系统用户并不保密。


<div align="center">

![第二周实际架构：当前可见资料、对照检索、限定规则与引用](diagrams/week-two.svg)

</div>

## 继续自己的工程

先在原来的学习目录运行 `python check.py D05`，通过后提交或备份自己的代码。更新课程仓库至包含第二周的版本，在课程目录执行：

```bash
python course.py upgrade ../../../my-academy-agent
```

Git 与 ZIP 读者均可按 [升级说明](START.md#后续每周如何继续) 更新课程源；命令指向原学习目录。

将路径换成你的实际学习目录。升级只加入新单元的 TODO 模块、测试和合成 fixture；只更新原版检查器，任何自定义冲突文件均不覆盖。它不会修改此前的应用代码或 progress.md。重复运行时若新文件已编辑会拒绝，请不要清空自己的工程。D06 还需要你自己检查 `cli.py` 的 stage 上限。原工作进度请继续追加。

第一次运行 D06 检查应失败，和第一周一样，先完成 TODO 再进入下一天。不要从参考目录复制整个工程以冒充自己的实现。

## 参考运行

如果只是想了解第二周的最终运行效果，在课程目录生成另一份参考工程：

```bash
python course.py checkpoint D10 ../../../academy-reference-w2
cd ../../../academy-reference-w2
python -m academy_agent.knowledge documents
python -m academy_agent.knowledge search "Course B certificate rule" --k 1
python -m academy_agent.knowledge search "Course B credential" --method fixed-vector --k 1
python -m academy_agent.knowledge answer "课程 B 证书规则"
python -m academy_agent.knowledge evaluate --k 1
python check.py D10
```

`search` 展示未经业务意图约束的候选，`answer` 则仅处理单个课程的证书规则并引用当前完整段落。不能把检索分数当作事实置信度，也不能用命中他人进度来回答资格问题。

周末请带着一次错误检索、修复前后的对照和一张自己画的流程图复盘。[第二周验收记录](VERIFICATION-W2.md) 记录维护者实际执行结果，独立试学仍需读者完成。

D10 通过后，在同一个工程继续 [第三周：只读 Agent 执行循环](WEEK3.md)。
