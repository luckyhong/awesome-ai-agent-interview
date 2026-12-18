<div align="center">

# Awesome AI Agent Interview

### 不是题库，是训练系统。

**为软件工程师转型 AI / Agent 而生的可验证面试训练系统**
**每道题都能跑、能追问、能溯源、不过期。**

[English](README.en.md) · [设计总纲](docs/DESIGN.md) · [转型分流路径](docs/LEARNING-PATHS.md) · [贡献指南](CONTRIBUTING.md) · [更新日志](CHANGELOG.md)

<!-- STATS_START -->
![Questions](https://img.shields.io/badge/题目总数-120-blueviolet)
![Categories](https://img.shields.io/badge/分类-20-blue)
![Last Update](https://img.shields.io/badge/最近更新-2026-12-18-green)
<!-- STATS_END -->
![Labs](https://img.shields.io/badge/可运行_Lab-10-teal)
![License](https://img.shields.io/badge/License-MIT-lightgrey)
![Stars](https://img.shields.io/github/stars/luckyhong/awesome-ai-agent-interview?style=flat&color=yellow)

![架构图](assets/architecture.svg)

</div>

---

## 目录

- [为什么又一个面试题库](#为什么又一个面试题库)
- [你从哪来，就从哪进](#你从哪来就从哪进)
- [五卷地图](#五卷地图)
- [一道题长什么样](#一道题长什么样)
- [题库导航](#题库导航)
- [怎么用](#怎么用)
- [质量与保鲜](#质量与保鲜)
- [常见问题](#常见问题)
- [路线图](#路线图)
- [参与贡献](#参与贡献)

## 为什么又一个面试题库

因为全网题库都在拼题量——一万题、五千题，堆到没人吃得透。答案对不对没人验，代码跑不跑没人管，去年写的框架用法今年已经过期，还在那儿挂着。你背了一肚子，面试官追问两句就露馅：题库只给了答案，没给追问。

这个项目反着来：**核心路径 120 题，封顶 150**。一场面试真正考的独立知识点就一百出头，再加题加的只是变体。吃透 120 题，比收藏一万题有用。

| | 万题库 | 这个项目 |
|---|---|---|
| 题量 | 5000–15000，刷不完 | **120 题核心路径**，封顶 150 |
| 答案 | 对不对靠作者自觉 | 一手源链接 + 证据等级标注 |
| 代码 | 贴出来没人跑 | **10 个可运行 Lab**，自检脚本验证 |
| 追问 | 没有，背完就完 | **L1–L3 追问链**，预演连环追问 |
| 过期 | 写完就不管了 | **每题保质期**，过期扫描标红 |
| 转型路径 | 按知识点堆 | **按出身分流**，六条迁移路线 |

每道题是一个训练单元，五件套齐备：

| 件 | 干什么 |
|---|---|
| **30 秒速答** | 面试现场脱口而出的版本，先结论后理由 |
| **原理图解** | 讲清「为什么这么设计」，晦涩概念配图，不背定义 |
| **可运行 Lab** | 代码能跑、自检验证；先预测再运行，落差就是教学点 |
| **追问链 L1–L3** | 概念层 → 工程层 → 验真层，预演面试官连环追问 |
| **证据与来源** | 一手源链接 + 证据等级标注，知道哪句能放心背 |

> 不承诺包过，谁承诺谁骗你。能承诺的是：吃透这 120 题，你对 AI / Agent 面试有体系、有证据、有手感，够打一场硬仗。

## 你从哪来，就从哪进

不管你是 iOS、Android、前端、后端、测试、运维还是数据，主干只有一条：**地基卷 → 区分卷 → 分轨卷 → 验真卷**。区别在存量资产怎么迁移、暗坑在哪、面试官从哪个角度验你。

👉 先读 [转型分流路径](docs/LEARNING-PATHS.md)，找到你的出身那一节（5 分钟），再进主干。转型卷里每种出身还有一整道题，带 90 天补齐清单。

## 五卷地图

| 卷 | 回答的问题 | 过关标准 |
|---|---|---|
| **地基卷** | 必考地基扎不扎实（LLM 直觉、RAG、工具调用、后端地基） | 闭卷口述速答 + 手写题限时跑通 |
| **区分卷** | 能不能拉开差距（Eval 深水区、上下文工程、Harness、成本工程） | 为真实系统写评测方案并算清成本账 |
| **分轨卷** | 目标岗位专属深度（应用 / Agent / FDE / 平台 / 端侧，选一轨） | JD 逐条映射到题目，无盲区 |
| **转型卷** | 我的出身怎么迁移、叙事怎么讲 | 写出转型叙事 + 证据链清单 |
| **验真卷** | 项目经不经得起连环追问 | 一次全真模拟面试录音复盘通过 |

## 一道题长什么样

先看旗舰样板：[EVL-001 怎么评估一个 Agent 系统的效果？](questions/11-evaluation-observability/01-how-to-evaluate-agents.md)

- **30 秒速答**：三层指标一句话收尾——「没有评测集的 Agent 优化都是玄学」
- **可运行 Lab**：[labs/evl-001](labs/evl-001/lab.py) 亲手算 pass@k 与 pass^k——单次成功率 80% 的 Agent，连续 5 次全对只有 33%
- **交互式学习页**：[点开直接玩](https://raw.githack.com/luckyhong/awesome-ai-agent-interview/main/interactive/evl-001-pass-k.html) 先预测再揭晓，滑杆实时探索
- **追问链 L3**：「你简历上准确率提升 15%，分母是什么？」——答不出，前面概念分清零

## 题库导航

<!-- INDEX_START -->
| 分类 | 题目数 |
| --- | --- |
| [LLM 基础必备](questions/01-llm-fundamentals/) | 8 |
| [Prompt 工程](questions/02-prompt-engineering/) | 6 |
| [Agent 核心架构](questions/03-agent-fundamentals/) | 7 |
| [Agent 记忆机制](questions/04-agent-memory/) | 5 |
| [工具调用 / Function Calling](questions/05-tool-use-function-calling/) | 5 |
| [多智能体协作系统](questions/06-multi-agent-systems/) | 5 |
| [检索增强生成 RAG](questions/07-rag/) | 6 |
| [MCP 协议与生态](questions/08-mcp-protocol/) | 5 |
| [主流 Agent 框架](questions/09-agent-frameworks/) | 5 |
| [上下文工程 Context Engineering](questions/10-context-engineering/) | 5 |
| [评估与可观测性](questions/11-evaluation-observability/) | 5 |
| [向量数据库与 Embedding](questions/12-vector-db-embedding/) | 5 |
| [微调与对齐](questions/13-fine-tuning-alignment/) | 5 |
| [开放性系统设计题](questions/14-system-design/) | 5 |
| [Agent 安全与红队](questions/15-safety-security/) | 5 |
| [手写代码题](questions/16-coding-challenges/) | 5 |
| [后端地基](questions/17-backend-foundations/) | 12 |
| [转型卷](questions/18-transition/) | 8 |
| [验真卷](questions/19-verification/) | 7 |
| [分轨卷](questions/20-role-tracks/) | 6 |
<!-- INDEX_END -->

## 怎么用

| 你的情况 | 怎么走 |
|---|---|
| **系统转型**（推荐） | 按五卷顺序走，每卷过门禁再推进；转型卷与地基卷并行读 |
| **临场突击** | 只看「30 秒速答」+ 追问链 L1；但 L3 验真躲不掉，项目数字提前备好 |
| **查漏补缺** | 按分类刷薄弱项，Lab 必须亲手跑——看懂和跑通之间隔着一场面试 |

分三档说人话：**60 题**（地基 + 区分核心）够投简历过初筛；**100 题**（走完自己的完整路径）够和科班候选人同台；**120 题**吃透，够打硬仗。按每天晚上吃透 1 题算，约四个月。

## 质量与保鲜

- **先调研后出题**：官方一手源（Anthropic / OpenAI / 框架官方）、真实 JD 与面经、社区一线实践，交叉核对后才动笔。
- **证据分级**：`official` 官方一手 / `interview` 真实面经 / `inference` 作者推断，逐题标注；无来源的「真题」不收。
- **保质期**：每题 `verified_at` + 概念半衰期（原理 365 天 / 协议 180 天 / 框架 90 天），[保质期检查脚本](scripts/check_freshness.py) 扫描过期题。首跑就抓出 5 道框架题过期——AutoGen 都归档了，旧题还在教人选它。
- **持续更新**：信息源追踪见 [sources/SOURCES.md](sources/SOURCES.md)，每次修订记入 [CHANGELOG.md](CHANGELOG.md)。

## 常见问题

**120 题真的够吗？**
一场完整面试 4–6 轮，独立考点去重后一百出头。120 题覆盖地基、区分、分轨、转型、验真全链路。再往上是变体和框架细节，边际收益断崖式下跌。

**我的出身不在列表里，能用吗？**
能。主干对所有软件工程师一样，转型卷按六种出身分流，找到最接近你的那条即可。

**题目会过期吗？**
会，所以每题有保质期。框架题 90 天一复核，原理题一年。过期未复核的题会被扫描标出，不装新鲜。

**为什么有些题证据等级是「作者推断」？**
因为那部分确实是经验判断，没有一手源背书。标出来，你才知道哪句能放心背、哪句要自己验证。

## 路线图

- [x] 五卷架构与 120 题核心路径
- [x] 存量题追问链与证据升级
- [x] 10 个可运行 Lab + 交互式学习页
- [ ] 核心题 Lab 继续补（目标 30 个）
- [ ] 面经回流专区与真实频率统计
- [ ] 英文版题目

## 项目结构

```
awesome-ai-agent-interview/
├── questions/          # 核心题库（五卷编组，20 分类）
├── labs/               # 可运行 Lab，自检脚本验证
├── interactive/        # 交互式 HTML 学习页（晦涩概念专用）
├── docs/               # 设计总纲 · 转型分流路径 · 写作规范
├── assets/             # 架构图（手绘 SVG 源文件）
├── templates/          # 新题模板（五件套）
├── scripts/            # 索引生成 / 格式校验 / 保质期检查
└── sources/            # 一手信息源追踪清单
```

## 参与贡献

欢迎三种贡献，价值从高到低：**面经回流**（你真实被问到的题）、**纠错与保鲜**（发现过期答案）、**新题与 Lab**（按五件套模板）。流程见 [CONTRIBUTING.md](CONTRIBUTING.md)。

如果这个项目帮到了你，点个 Star 就是最好的支持——也是让我知道该继续更新下去的信号。

## License

[MIT](LICENSE) · 作者 [luckyhong](https://github.com/luckyhong)——正在亲身走这条转型路，这个仓库就是我的训练记录与证据链。
