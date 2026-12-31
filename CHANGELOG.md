# 更新日志

本项目按天更新，记录每次新增/修订的内容。格式：`YYYY-MM-DD`。

## 2026-12-31 · 手绘图适配手机阅读

- 全部 33 张手绘图收窄画布、放大文字并调整排版，手机上不放大也能看清；图中文字、颜色和手绘风格不变

## 2026-12-31 · 合入后的整体复查

- 中英文 README 的手绘图数量改成 33，和 `assets/diagrams/` 里的实际张数一致
- 学习路线第 5 段补上 VER-008。国内高频页把它列在前面，首页原先只链到现场轮的 VER-005
- AGT-002 把图放到原理图解开头，并解释 Observation
- EVL-001、TOL-005 的 30 秒速答里，补上 golden set、CI 门禁、Checkpointer 的一句解释

## 2026-12-31 · 手绘图框高贴合文字

- 重渲 [assets/diagrams/](assets/diagrams/) 里全部 33 张白板图：框高按文字收紧，正文字号加大，画布去掉多余空白
- 图里的标题、说明和题目引用路径没有改

## 2026-12-31 · 国内高频板块

- 新增 [interviews/china-hot/](interviews/china-hot/README.md)：按考频和面试流程整理国内常见问法，并链回已有题
- 题目可加可选字段 `china_hot`。`asked_in_interviews` 仍只统计读者回流
- 补深 Harness、Skill 边界、bad case 回流、断点续跑、非 AI 校验、半截 JSON
- 新开意图识别、日常 AI Coding、Java/Go 框架选型三题，并补两个 Lab

## 2026-12-31 · 第十轮：三类 Lab、两道英译，并复核前两段的读法

- 多智能体、MCP、微调各补一个零依赖 Lab
- 英译 RAG 切块和混合检索，进度到 16 道
- 学习路线前两段里，token、LLM、Embedding、BM25 这类词改成第一次出现时先解释
- 抽查了一批已有链接和数字，这轮打开的页面与题里的说法一致

## 2026-12-30 · 第九轮：转型验真分轨补踩坑，Prompt 和框架补 Lab

- 转型、验真、分轨 21 题按题补上常见踩坑，并标明是准备建议
- Prompt 补结构化输出、多数投票两个 Lab；框架补状态图、步数上限两个 Lab
- 手写代码五题的参考实现收进折叠块，讲解和追问仍留在外面

## 2026-12-30 · 第八轮：质量体检，并补三类题的踩坑

- 重写 [docs/ANALYSIS.md](docs/ANALYSIS.md)：按八个维度给 20 个分类打分，列出最弱的一批题
- 系统设计后四题、手写代码五题、后端十二题补上常见踩坑
- 高并发题的 vLLM 链接改到现行文档路径

## 2026-12-30 · 第七轮：学习路线以外的高频题补踩坑

- Prompt、RAG 后半、向量库、框架、上下文、评估、微调、安全，以及 LLM 里还没审的三题，补上常见踩坑；缺过关标准的补上
- Few-shot 和 CoT 的出处改到 Claude 的 prompting best practices，示例数量写在那一页
- MCP 安全题补上 Postmark 对冒名包的官方声明
- HNSW 配白板图，并加一个玩具分层检索 Lab
- 英译补到 14 道：自注意力、Token

## 2026-12-30 · 第六轮：核心题补深、踩坑和过关标准

- 上下文窗口拆开平方账和 KV Cache 线性账，补图和玩具 Lab
- 工具 Schema 补图和常见踩坑
- 学习路线上的核心题补「常见踩坑」；缺过关标准的补上
- LangGraph 题的追问改回统一追问链
- 英译补到 12 道：上下文窗口、幻觉、采样

## 2026-12-29 · 第五轮：通读修补、模拟面试、配图和英译

- 按学习路线通读合并后的 main，修了路线漏题、README 过长、题头格式不统一、Agent Loop 图文步数不一致、MCP `server/discover` 说法不完整
- 模拟面试补了 AI 辅助全栈 / Agent 岗的一轮时间表，并写明这不是某家公司的真实流程
- 再补 2 张手绘图：A2A 和 MCP 的分工、微调还是 RAG
- 英译补到 9 道：Agent Loop、记忆分层、MCP 架构

## 2026-12-29 · 第四轮：配图、面经回流、英文入口

- 再补 5 张手绘图：多 Agent 失败传递、向量库选型、MCP 和 Function Calling、Agentic RAG、KV Cache
- 面经回流：Issue 模板、`interviews/` 目录和映射规则。`reports/` 保持为空，不收录编造的公司面经
- 英文入口：完整 README 和学习路线；`README_EN.md` 指向 `README.en.md`
- 英译 6 道旗舰题，进度记在 `docs/TRANSLATION.md`

## 2026-12-29 · 第三轮：Lab 到 30、继续配图、RAG 两题不合并

- Lab 从 22 个补到 30 个，新增记忆冲突、Computer Use 循环、相似度、裁判位置偏差、工具筛选、玩具分词、注入隔离、按需取上下文
- 再补 5 张手绘图：记忆写入冲突、混合检索、Computer Use 循环、RAG 评估拆分、Skills 三层加载
- RAG 排查和 RAG 评估不合并：前者管错题怎么查，后者管指标怎么算。两边互相加了指向
- 复核 RAGAS 指标清单链接仍可用

## 2026-12-29 · 第二轮：配图、Lab、合并重复题

- 再补 8 张手绘白板图：上下文压缩、评测三层、注入路径、Coding Agent 沙箱、缓存命中、Workflow 边界、RAG 二分、护栏
- 新增 12 个零依赖 Lab，总数从 10 到 22，优先手写代码题和 RAG
- 把「什么时候不该用 Agent」并进「Agent 和 Workflow 的边界」，旧链接改到合并后的题
- CI 改为所有 PR 都跑，并执行全部 Lab 自检

## 2026-12-29 · 校对、补题、重写入口、核心题配图

- 通读全库，分析写在 [docs/ANALYSIS.md](docs/ANALYSIS.md)
- 修正采样参数顺序、Plan-and-Execute 溯源、RAG 失败率分层、KV Cache 表述、MCP 安全断链与握手残留、OpenAI 微调已关停、Agents SDK 版本号，以及若干外链
- 索引脚本改为读取 frontmatter，分类目录重新显示难度和核验日期
- 过渡题正文标题统一为「原理图解」
- 新增 Prompt Caching、Agent Skills、Guardrails、Computer Use 四题，题量 124
- 为 ReAct、Agent Loop、Function Calling、RAG、MCP、记忆、多 Agent 补手绘白板图（PNG + `.excalidraw`）
- README 改成按学习路线进入：零基础、核心原理、工程实战、系统设计、模拟面试
- CONTRIBUTING 同步到 20 个分类和现行题目结构

## 2026-12-18 · v2 训练系统升级

- 定位升级：从题库改为「可验证面试训练系统」——五卷架构（地基/区分/分轨/转型/验真）、题目五件套标准、核心精选封顶约 150 题，设计总纲见 docs/DESIGN.md
- 新增转型分流路径 docs/LEARNING-PATHS.md：iOS/Android/前端/后端/测试/运维/数据六种出身的迁移路线、暗坑与叙事
- README 中英文双版重写：手绘架构图、五卷地图、出身分流入口、质量与保鲜机制
- 87 题全量 frontmatter 迁移（卷/轨道/难度/证据等级/保质期）；新增保质期检查脚本与每周 CI，首跑即抓出 5 道框架题过期
- 旗舰样板题 EVL-001 升级为五件套：原理图解 + 可运行 Lab（labs/evl-001，CI 自检）+ 追问链 L1–L3 + 证据分级
- 新增交互式学习页 interactive/evl-001-pass-k.html：pass@k vs pass^k 先预测再揭晓、滑杆实时探索
- 题目模板升级为 v2 五件套
- P1 补地基：新增后端地基分类 12 题（HTTP/鉴权/数据库/缓存/队列/限流/部署/可观测/流式/对象存储/成本估算/系统设计实战），配 3 个可运行 Lab；题库共 99 题
- 5 道框架题按 2026 年 12 月现状复核更新（AutoGen 已归档、LangChain/LangGraph 双 1.0、Agents SDK 0.x 提醒），保质期过期清零
- 分轨卷补强 6 题（FDE/端侧/平台），核心路径凑满 120 题
- 新增 6 个可运行 Lab（KV Cache 显存/上下文预算/RAG 分块/成本三杠杆/重试退避/采样参数），Lab 总数 10 个
- P2 补齐转型卷 8 题与验真卷 7 题，五卷完整，题库共 114 题
- 存量 81 题全部升级：追问链 L1–L3、证据与来源补一手源（94 题证据等级 official）、按 2026 年 12 月现状修正过时内容（MCP 2026-07-28 无状态版、推理模型时代 prompt 技巧衰减、OpenAI 微调平台关停等），代码题代码全部实跑修 bug

## 2026-09-02

- 项目初始化：搭建整体架构（16 个分类、模板、贡献指南、自动索引脚本）
- 首批种子题目上线，覆盖 Agent 核心架构、Prompt 工程、RAG、多智能体系统、Context Engineering 等重点分类
- 新增题解图（Mermaid）：ReAct 循环、Plan-and-Execute、多智能体 Supervisor 模式、RAG 全链路、记忆分层架构
- 补充 11 道国内大中厂高频基础题，覆盖 LLM 基础（Tokenization/BPE、预训练三阶段、幻觉、模型量化、KV Cache）、Agent 定义辨析、微调（LoRA/QLoRA/灾难性遗忘）、传统评测指标（BLEU/ROUGE/Perplexity）、向量相似度计算
- 再补充 20 道经典高频题，16 个分类全部达到 5 题以上：Prompt（Self-Consistency、调优方法论）、记忆（多轮历史管理、个性化记忆）、工具调用（长耗时异步）、RAG（效果排查定位）、MCP（Server 开发）、框架（LangChain vs LlamaIndex）、上下文（指令衰减）、评估（RAG 评估指标）、向量库（索引增量更新）、系统设计（企业知识库问答、成本延迟优化、高并发服务）、安全（越狱防御、内容合规审核、隐私保护）、代码题（简易 RAG、历史裁剪、重试封装）
- 修正 `01-llm-fundamentals` 下 4 个文件的跨分类相对链接错误（`../../` 越级到了仓库根目录）
