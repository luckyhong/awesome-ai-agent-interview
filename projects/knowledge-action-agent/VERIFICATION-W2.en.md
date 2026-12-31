# 11C · Week-two verification

[中文](VERIFICATION-W2.md) · [Week two](WEEK2.en.md) · [Week-one record](VERIFICATION.en.md)

This is the historical 11C record. See [week-three verification](VERIFICATION-W3.en.md).

Date: 2027-01-01. Base: #36 merge commit `9397d76f6e03300657870939d2cd7fb3c052b7c5`. These are observed Linux / Python 3.12.16 results. The corresponding PR CI records remote three-platform acceptance; neither is evidence of human learner outcomes.

| Gate | Observed outcome |
| --- | --- |
| D01–D10 clean checkpoints | Cumulative checks pass from separate temporary directories |
| One continuous workspace | D01–D10 pass; initial D06 TODO correctly fails |
| Actual published D05 upgrade | Create D05 from base archive, add custom service.py comment and progress.md, upgrade, manually adjust CLI, complete D06. Both files retain SHA-256; D05 and D06 checks pass |
| Upgrade protection | Reject conflicting custom files, leave earlier app code intact, safely repeat copying identical files |
| Full unittest | 40 named methods (original 24 + new 16), including subcases |
| W1 behavior gates | 8/8, original fixture, live=not_run |
| W2 answer gates | 8/8 at k=1 and k=3, including abstention and clarification; wrong W2-01 expectation gives 7/8 and exit 1; restored fixture exits 0 |
| Safety and boundaries | Filter before ties, exclude inactive and cross-identity records, invalidate same-ID changed text vectors, exact source slice, same unseen query abstains when current policy removed |
| Diagrams | Two bilingual SVG pairs for actual week-two architecture and D07; rendered in both themes at 680/358px, valid references; not tested in actual mobile GitHub app |

## Frozen retrieval results

Both methods use the same eight `week2-eval-v1` queries, fixed Alice identity and `week2-v0.2` corpus. Six queries have relevant chunks; macro Recall@k uses six as denominator. The two no-gold queries are reported separately for false hits. W2-05 has two relevant chunks; retrieving only one at top-1 earns recall 0.5.

| Retriever | Recall@1 | Recall@3 | No-gold queries with hits (@1 / @3) |
| --- | ---: | ---: | ---: |
| Lexical | 41.67% (2.5/6) | 83.33% (5/6) | 1/2 · 1/2 |
| Hand-authored fixed vectors | 91.67% (5.5/6) | 100% (6/6) | 2/2 · 2/2 |

W2-02/03: lexical ranking puts A before B for B's rule. W2-04: credential has no lexical match; the fixed vector retrieves B, but the extractive answer abstains. W2-06: querying Bob's progress can search only Alice-visible material; both retrievers falsely hit Alice. W2-07: the fixed vector falsely hits profile-picture settings. Higher recall does not imply reliable answers.

Hand-authored vectors are not real embeddings; these numbers are not a model comparison or a real-corpus quality benchmark. Answer gates check the narrow policy lookup, explicit abstention and citation consistency, not open-domain correctness.

## Reproduce

```bash
python course.py verify
python course.py checkpoint D10 ../../../academy-audit-w2
cd ../../../academy-audit-w2
python -m unittest discover -s tests
python -m academy_agent evaluate --json
python -m academy_agent.knowledge evaluate --k 1
python -m academy_agent.knowledge evaluate --k 3
```

Complete your own independent variant outside the reference directory. Real embeddings, generative answers, production authentication, tool calls, persistence, cost and actual learning transfer remain unverified; fixture pass rates are not interview success rates.
