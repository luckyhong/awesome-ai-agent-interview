# Release audit

[完整中文报告 / detailed audit](RELEASE-AUDIT.md) · [Home](../README.en.md)

**2026-12-31. Baseline:** PR #31, `f2d451ebe68e5238c022a7266e4ac301fea0024e`. This is a release-candidate review of the complete repository. It is not a new subjective quality score, production security audit or hiring prediction.

## Decision

**Suitable for release-candidate review as an open agent-learning and interview-practice resource. Not evidence that completion guarantees employability or interview success.**

The main gap is no longer question count. A real, version-pinned model/SDK capstone and independent learner feedback are needed to demonstrate transfer beyond the local mechanism exercises.

## Findings and fixes

| Area | Baseline | Candidate |
|---|---|---|
| Lessons | 126 bilingual pairs, 20 chapters; 45 Chinese pages missing a direct English link; English bank index still listed 28 questions | Reciprocal navigation and generated indexes in both languages |
| Entry | Dense competing routes, stale translation descriptions, Chinese-only paths reachable from English navigation | A consistent learning path, compact map, getting-started Lab runner and English contribution/report instructions |
| Labs | 69 local labs, 314 passing reported test cases; all 69 demo entry points ran | 320 passing reported test cases after targeted regressions; demo entry points rerun |
| Sources | 172 distinct external HTTP(S) document URLs cited by Chinese questions; 156 HEAD 200, 16 other results | The 16 non-200 URLs were located via public source-page search; no confirmed 404/410. Matched cited URLs across both languages |
| Figures | 55 paired PNGs and editable sources | All mapped and inventory checked. Compact landing maps are separate |
| Interviews | Zero verified submitted reports | Counts unchanged; regional public research remains separate |

A HEAD result verifies accessibility, not every statement. Search retrieval of other sources does not establish accessibility in the original network. The review inspected all 126 Chinese short answers and selected deeper mechanisms, not every sentence of every source or translation.

## Reproduced behavior regressions

- SEC-002 and SEC-006: Python equality allowed boolean true to match an approved integer 1. Added strict input validation before approval binding. SEC-006 also rejects malformed objects.
- AGT-002: a truthy string could be treated as approval. Require a real trusted boolean and retain the pending request on malformed input.
- BKE-012: an exhausted oldest task hid a still-queued later task. Terminalize exhausted work then continue selecting work.
- BKE-009: duplicate JSON keys, extra fields and malformed stream events now fail closed before authorization.
- Integration capstone: SQLite connections are explicitly closed to avoid potential temporary-file cleanup issues on other platforms; Linux execution verified.

These failures were in local teaching fixtures, not actual production systems.

## Evidence and limitations

Independent arithmetic matched the examples for RRF, BLEU-1, DPO, LoRA, KV storage, Little's law and repeated-trial success probability. The [detailed audit](RELEASE-AUDIT.md) includes a 20-chapter capability/validation matrix.

Comparisons with [Hugging Face's Agents Course](https://huggingface.co/learn/agents-course/en/unit0/introduction), its [final assignment](https://huggingface.co/learn/agents-course/en/unit4/introduction), [Full Stack LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/) and the [Agents SDK quickstart](https://openai.github.io/openai-agents-python/quickstart/) emphasize a verifiable implemented project, not merely more questions. Current MCP, A2A, Microsoft migration and OpenAI deprecation sources were spot-checked, and no claim of actual interoperability is made. The original detailed source list is in the [Chinese audit](RELEASE-AUDIT.md).

The repository is not a replacement for basic programming, data structures, role-specific engineering or company-specific requirements. No real GPU/device performance, live model/API, production security certification, actual candidate results or native mobile GitHub client checks were performed. The existing GitHub weekday Issue reminder is left unchanged.

## Next acceptance gates

1. Re-run validation after review and integration into main.
2. Build one optional real-model capstone with explicit configuration and pinned dependencies; demonstrate tool calls, retrieval, durable state, failures, measured quality and cost.
3. Test unseen variants with readers of different backgrounds. Record help required, time, failures and delayed retests. Treat absent participant data as unverified, never as an expected pass rate.

Reproduce locally:

```bash
python scripts/build_index.py
python scripts/validate_format.py
python scripts/check_pilot.py
python scripts/check_release.py
python scripts/test_quality_checks.py
python scripts/check_freshness.py
python scripts/run_labs.py --smoke
```

The local checks require no external network. Passing them does not approve untested conditions.
