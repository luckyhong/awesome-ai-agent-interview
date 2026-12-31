# From model fundamentals to verifiable agent behavior

[中文](MODEL-ENGINEERING.md) · [Learning path](../README.en.md#learning-path)

These 19 questions cover LLM fundamentals, prompt engineering, fine-tuning and alignment. Begin with intuition, concrete numbers and engineering boundaries; application engineers can move forward without advanced derivations, while model/platform engineers can extend into math and real performance checks. All labs use the Python standard library without GPUs, accounts or paid models.

## Choose an entry point

| Background | Suggested route | Minimum evidence of learning |
|---|---|---|
| Student / non-ML developer | LLM-004, 002, 003, 006 → PRM-002/003 | Explain tokens, probability, context and evidence; predict and run refusal/format failures |
| Mobile / application engineer | LLM-007/008 → PRM-003/004/006 | Estimate raw model and KV sizes, verify streamed structure and business gates |
| Data / QA / product-to-engineering | PRM-002/005/006 → LLM-006 → FTN-001/005 | Grouped evaluation, holdout, critical gates and regression metrics |
| Applied ML / model engineer | LLM-001/005/007 → FTN-002/003/004/005 | Calculate attention, quantization, DPO and LoRA; validate with a permitted model |
| SRE / inference platform | LLM-002/003/007/008 → FTN-004 | Separate prefill, decode, raw weights, KV and measured workload performance |

## Mechanisms

| Goal | Questions |
|---|---|
| Tokenizer, sampling, evidence | [LLM-004](../questions-en/01-llm-fundamentals/04-tokenization-bpe.md), [002](../questions-en/01-llm-fundamentals/02-sampling-parameters.md), [006](../questions-en/01-llm-fundamentals/06-hallucination.md) |
| Attention, context, inference resources | [LLM-001](../questions-en/01-llm-fundamentals/01-self-attention-mechanism.md), [003](../questions-en/01-llm-fundamentals/03-context-window-and-long-text.md), [008](../questions-en/01-llm-fundamentals/08-kv-cache.md), [007](../questions-en/01-llm-fundamentals/07-quantization.md) |
| Training objectives | [LLM-005](../questions-en/01-llm-fundamentals/05-pretrain-sft-alignment.md) |
| Controlled prompts and outputs | [PRM-004](../questions-en/02-prompt-engineering/04-system-prompt-design.md), [002](../questions-en/02-prompt-engineering/02-few-shot-vs-zero-shot.md), [003](../questions-en/02-prompt-engineering/03-structured-output.md), [001](../questions-en/02-prompt-engineering/01-chain-of-thought.md), [005](../questions-en/02-prompt-engineering/05-self-consistency.md), [006](../questions-en/02-prompt-engineering/06-prompt-iteration-workflow.md) |
| Fine-tuning decisions, adaptation and regression | [FTN-001](../questions-en/13-fine-tuning-alignment/01-when-to-fine-tune.md), [003](../questions-en/13-fine-tuning-alignment/03-lora.md), [004](../questions-en/13-fine-tuning-alignment/04-full-finetune-vs-lora-vs-qlora.md), [002](../questions-en/13-fine-tuning-alignment/02-rlhf-vs-dpo.md), [005](../questions-en/13-fine-tuning-alignment/05-catastrophic-forgetting.md) |

## Integration exercise: course-assistant model and prompt selection

Build on the [durable task platform](SYSTEM-ENGINEERING.en.md). A course assistant provides certificate rules and progress using authorized evidence, returning a referenced preview. The model proposes a result; application verifies evidence, type, identity and state. Private internal reasoning is not an authorization or correctness signal.

| Step | Prediction and evidence |
|---|---|
| Tokenization | [llm-004](../labs/llm-004/lab.py): train small byte-BPE, losslessly round-trip languages and emoji; not real model token counts |
| Numerics | [llm-001](../labs/llm-001/lab.py): compute two-position attention; mask second → [2,0] |
| Context & KV | [llm-003](../labs/llm-003/lab.py): overflow 156; [llm-008](../labs/llm-008/lab.py): raw KV 4 GiB vs 1 GiB |
| Output gate | [prm-003](../labs/prm-003/lab.py): refusal, truncation, duplicate keys, type mismatch and cross-owner course fail; valid result is preview only |
| Regression | [prm-005](../labs/prm-005/lab.py): systematic error wins vote; [prm-006](../labs/prm-006/lab.py): +5pp accuracy still rejects unauthorized effect |
| Adaptation | [llm-007](../labs/llm-007/lab.py): quantization error; [ftn-003](../labs/ftn-003/lab.py): matrix merge and parameter ratio; [ftn-002](../labs/ftn-002/lab.py): loss and gradient check; [ftn-001](../labs/ftn-001/lab.py): break-even assumptions |

Build a comparison table with model/prompt revision, task class, actual success, required evidence, abstention, critical failures, input/output tokens and cost per success. Mark unmeasured real-model fields as untested, not fixture results.

## Extend to an actual project

1. **No model required:** run the labs, predict before changing inputs, implement schema/business gates and fixed evaluation sets.
2. **Tokenizer/model available:** pin versions, processor, framing and usage. Compare semantically matched Chinese/English snippets, code and emoji with actual token distributions. Use the same tasks to compare sampling, zero/few-shot and structure.
3. **Local model/device available:** measure prefill, decode, peak memory, TTFT and task quality on matched context/concurrency. Only if feasible, train a small adapter on a licensed open model with authorized data; use independent target, general and critical gates plus rollback.
4. **Interview:** explain a randomly selected mechanism, compute its example, then change a design assumption (data freshness, hardware, workload or quality) and choose RAG, prompt or fine-tuning again. State what was reproduced locally and what remains untested.

Paper results are evidence from original studies, not this repository's measurements. Quantization, LoRA and DPO labs compute simplified numerical operations; no LLM was trained. Actual model quality, device performance, price and data rights require separate validation.
