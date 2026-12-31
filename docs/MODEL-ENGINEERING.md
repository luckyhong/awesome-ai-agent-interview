# 从模型原理到可验证的 Agent 行为

[English](MODEL-ENGINEERING.en.md) · [总学习路线](../README.md#学习路线)

三章 19 道题覆盖大模型基础、提示工程、微调与对齐。数学不是门槛：先从数值和工程例子建立直觉，应用岗能说清边界就可以继续，算法及平台岗再推导和性能实测。所有 Lab 可在 Python 标准库运行，无需 GPU、账户或付费模型。

## 分层入口

| 出发点 | 建议顺序 | 最小可验证产物 |
|---|---|---|
| 学生 / 非算法开发者 | LLM-004、002、003、006 → PRM-002/003 | 解释 token、概率、上下文与证据，预测并运行拒答/格式失败用例 |
| 客户端 / 应用工程师 | LLM-007/008 → PRM-003/004/006 | 估算端侧模型裸权重和 KV，验证流式输出、结构和业务门禁 |
| 数据 / QA / 产品转开发 | PRM-002/005/006 → LLM-006 → FTN-001/005 | 按来源分组测试集、保留集、关键失败和回归指标 |
| 算法 / 模型工程师 | LLM-001/005/007 → FTN-002/003/004/005 | 手算 attention、量化、DPO 和 LoRA；用真实可授权模型验证 |
| SRE / 推理平台 | LLM-002/003/007/008 → FTN-004 | 区分 prefill、decode、裸模型内存、KV 与实际负载性能 |

## 核心原理

| 学习目标 | 题目 |
|---|---|
| tokenizer、采样与证据 | [LLM-004](../questions/01-llm-fundamentals/04-tokenization-bpe.md)、[002](../questions/01-llm-fundamentals/02-sampling-parameters.md)、[006](../questions/01-llm-fundamentals/06-hallucination.md) |
| 注意力、窗口、推理资源 | [LLM-001](../questions/01-llm-fundamentals/01-self-attention-mechanism.md)、[003](../questions/01-llm-fundamentals/03-context-window-and-long-text.md)、[008](../questions/01-llm-fundamentals/08-kv-cache.md)、[007](../questions/01-llm-fundamentals/07-quantization.md) |
| 训练目标 | [LLM-005](../questions/01-llm-fundamentals/05-pretrain-sft-alignment.md) |
| 可控提示与输出 | [PRM-004](../questions/02-prompt-engineering/04-system-prompt-design.md)、[002](../questions/02-prompt-engineering/02-few-shot-vs-zero-shot.md)、[003](../questions/02-prompt-engineering/03-structured-output.md)、[001](../questions/02-prompt-engineering/01-chain-of-thought.md)、[005](../questions/02-prompt-engineering/05-self-consistency.md)、[006](../questions/02-prompt-engineering/06-prompt-iteration-workflow.md) |
| 微调决策、适配与回归 | [FTN-001](../questions/13-fine-tuning-alignment/01-when-to-fine-tune.md)、[003](../questions/13-fine-tuning-alignment/03-lora.md)、[004](../questions/13-fine-tuning-alignment/04-full-finetune-vs-lora-vs-qlora.md)、[002](../questions/13-fine-tuning-alignment/02-rlhf-vs-dpo.md)、[005](../questions/13-fine-tuning-alignment/05-catastrophic-forgetting.md) |

## 综合练习：课程助手的模型和提示选型

与前面 [持久任务平台](SYSTEM-ENGINEERING.md) 衔接。设想课程助手从授权知识库提供证书规则与进度，返回带引用的预览。模型先提议结果，应用验证证据、类型、身份及状态。不要用模型隐藏推理作审批或正确性的依据。

| 步骤 | 预测与证据 |
|---|---|
| 分词 | [llm-004](../labs/llm-004/lab.py) 训练小型 byte-BPE；多语言与 emoji 往返无损，不说明真实模型中文开销 |
| 数值 | [llm-001](../labs/llm-001/lab.py) 手算两位置 attention；屏蔽第二位置后输出 [2,0] |
| 窗口与 KV | [llm-003](../labs/llm-003/lab.py) 算超限 156；[llm-008](../labs/llm-008/lab.py) 计算裸 KV 4 GiB 与 1 GiB |
| 输出门禁 | [prm-003](../labs/prm-003/lab.py)：拒绝、截断、重复键、类型、他人课程均阻断，合法只产出预览 |
| 质量回归 | [prm-005](../labs/prm-005/lab.py) 观察系统性错误赢多数；[prm-006](../labs/prm-006/lab.py) 准确率 +5pp、出现未经授权效果仍拒绝发布 |
| 适配 | [llm-007](../labs/llm-007/lab.py) 量化误差；[ftn-003](../labs/ftn-003/lab.py) 矩阵合并与参数比；[ftn-002](../labs/ftn-002/lab.py) 数值损失与梯度对照；[ftn-001](../labs/ftn-001/lab.py) 回本前提 |

在本地写出一个比较表：不同模型/提示版本、任务类型、实际成功、必要证据、拒答、关键失败、输入/输出 token、每成功任务成本。没有使用模型 API 时填「未测」，不可将固定夹具当模型实测数据。

## 自己把实验变成项目

1. **无模型也可做**：运行全部相关 Lab，改一个输入前先预测；编写 schema、业务门禁和固定评估集。
2. **有目标 tokenizer 或模型时**：记录锁定版本和处理器、实际输入封装及 usage；选多组语义相近的中文/英文、代码、emoji，报告真实 token 分布。用同一任务集对照采样参数、zero/few-shot、结构化输出。
3. **有本地模型与设备时**：在相同上下文/并发下测 prefill、decode、峰值内存、TTFT、实际质量；有条件才在合法开放模型和自有/授权数据上跑 adapter 小规模实验，设独立目标任务、通用任务和关键失败门槛。训练后发布/回滚单独验收。
4. **面试验收**：抽一道机制题先用直觉解释，再现场手算；抽一道选型题时改变数据时效、硬件、负载或准确性目标，重新选择 RAG、Prompt 或微调。没有生产训练经历就如实说出数值实验和未测部分。

参考论文的实验是研究证据，不是本仓库的实测。量化、LoRA、DPO 的 Lab 计算了实际简化数值；没有训练大语言模型。真实模型质量、设备性能、价格与数据授权需额外核验。
