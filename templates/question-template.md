<!-- question-metadata
---
id: XXX-000
volume: 地基卷          # 地基卷 / 区分卷 / 分轨卷 / 转型卷 / 验真卷
chapter: 分类中文名
tracks: [agent, 应用]   # agent / 应用 / fde / 平台 / 端侧
difficulty: 3           # 1-5
evidence_level: inference  # official=官方一手 / interview=真实面经 / inference=作者推断
verified_at: YYYY-MM-DD
half_life_days: 180     # 原理 365 / 协议 180 / 框架 90
lab: labs/xxx-000/lab.py  # 无 Lab 时删掉本行，按知识点选择独立实践任务
asked_in_interviews: 0
# 可选。外部考频，不写入 asked_in_interviews
# china_hot:
#   tier: 高            # 高 / 中 / 低 / 观察
#   basis: "来源、样本区间、作者数 / 场次"
#   source: interviews/china-hot/SOURCES.md#s1
#   checked_at: YYYY-MM-DD
---
-->

# Q{{NN}}. {{题目标题}}

`卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 作者推断 · `保质期` YYYY-MM-DD 核验

## 30 秒速答

> 面试现场脱口而出的版本：先结论，再给一个关键理由，最后一句点睛。

## 原理图解

讲清「为什么这么设计」：先类比后术语，先结论后推导。
晦涩概念配 Mermaid 图或表格；对比替代方案时说清取舍。

## 可运行 Lab

`labs/xxx-000/lab.py` 零依赖直接跑。设计「先预测再跑」的落差点：
先让读者猜一个数字，再运行揭晓。`test_lab.py` 是 CI 自检。

## 追问链

**L1（概念层）**：……
→ 回答要点。

**L2（工程层）**：……
→ 回答要点，带数字与取舍。

**L3（验真层）**：面试官验真三连（分母是什么？基线是谁？谁标注的？）
→ 读者该用什么真实项目数字回答。

## 常见踩坑

- 写出具体误解、触发条件或失败路径，并说明如何检查。

## 证据与来源

- [一手源标题](https://example.com) — 说明它支撑文中哪部分
- 证据等级说明：哪部分是官方、哪部分是推断，如实标注

## 过关标准（掌握门禁）

- [ ] 闭卷口述 30 秒速答，不卡壳
- [ ] 跑通 Lab 并能解释核心数字
- [ ] L3 追问能用自己的项目数字回答

<!--
新增题目请复制本模板到对应 questions/<分类>/ 目录下，
文件名格式：NN-kebab-case-slug.md（NN 为该分类下的两位数序号）
按 docs/DESIGN.md 和 docs/QUALITY-GATE.md 检查内容。写完运行：
  python3 scripts/build_index.py && python3 scripts/validate_format.py
-->
