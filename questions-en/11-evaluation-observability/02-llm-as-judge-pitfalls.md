<!-- question-metadata
---
id: EVL-002
volume: Differentiators
chapter: Evaluation and observability
tracks: [agent, application, fde, platform]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/evl-002/lab.py
asked_in_interviews: 0
source: questions/11-evaluation-observability/02-llm-as-judge-pitfalls.md
---
-->

# Q2. What are the pitfalls of using an LLM as a judge (LLM-as-Judge) to evaluate quality?

`Differentiators` · `Difficulty` ⭐⭐⭐ · `Track` Agent / application / FDE / platform · `Evidence` official · `Verified` 2026-12-31

Chinese original: [questions/11-evaluation-observability/02-llm-as-judge-pitfalls.md](../../questions/11-evaluation-observability/02-llm-as-judge-pitfalls.md)

## 30-second answer

> LLM-as-Judge is fast, cheap, and can run frequent regression checks, but it is not the truth. It is a measuring tool that has to be calibrated first. Four common pitfalls: **position bias** (in pairwise comparison, favoring a certain position), **length bias** (favoring longer answers), **self-preference** (favoring output from itself or from models of the same family), and **the judge's own ability limit** (on questions beyond its ability, it cannot judge correctly either). My approach: write the scoring criteria clearly, give a reference answer, and calibrate the judge on a human-labeled set first. If it does not pass calibration, it is not allowed into the gate.

## Principle

First be clear about what the judge does: give it the question, the candidate answer, and a set of scoring criteria (a rubric), and have it output a score or a winner. What it saves is the time of scoring each item by hand. What it does not remove is the question "is this ruler accurate?".

| Pitfall | How it goes wrong | How I guard against it |
|---|---|---|
| Position bias | Swap the order of A and B, and the conclusion changes | Run the pairwise comparison twice, with the order swapped. If the two disagree, record a tie or send it to a person |
| Length bias | A longer answer, or one with nicer formatting, gets a high score, even if the extra part is filler | Score correctness, completeness, and conciseness separately. State in the criteria that length is not quality |
| Self-preference | The judge and the model under test are from the same vendor, and a similar style gives it an edge | Use a judge from a different source where possible. If you cannot switch, spot-check same-source samples by hand |
| Ability limit | On math or specialized-domain questions, the judge cannot solve them itself, yet still judges others with confidence | Give a reference answer before judging. For question types it cannot judge, use rule checks or people instead |

I did not list these biases off the top of my head. The 2023 MT-Bench paper by Zheng et al. measured them systematically. Strong judge models agreed with human experts more than 80% of the time, close to the agreement among humans themselves. That sounds good, but in the same paper, when the positions were swapped, the GPT-4 judge reached the same conclusion both times only 65.0% of the time. The length-bias experiment is even more direct: when a list in the answer was repeated in different words, adding no new information, the weaker judge models of that time preferred the padded version 91.3% of the time, and GPT-4 8.7% of the time. For self-preference, the paper did not have enough data at the time and reached no conclusion. So my attitude toward it is: guard against it as a risk, but do not quote it as a proven constant.

Two details are easy to miss:

- **The judge's numbers go out of date.** The figures above were measured on 2023 models. If you change the judge model, the prompt, or the scoring criteria, the size of the bias has to be measured again. You cannot use numbers from an old paper to vouch for a new judge.
- **Giving a reference answer works immediately.** From the same paper: on judging math problems, with the default prompt it misjudged 14 times out of 20, and with a reference answer that fell to 3. When a task has a standard answer, do not let the judge decide from its own knowledge.

**How to calibrate the judge until it is usable.** My order is:

1. **Label a gold set by hand first.** Sample in strata from real traffic or the test set, and have people score with the same scoring criteria. Do not pick only easy samples. Boundary cases and past failures should make up a good share.
2. **Measure agreement between the judge and the human labels.** For classification judgments, look at precision/recall and the confusion matrix, not only accuracy. A judge that marks everything "pass" can also have a good-looking accuracy (see [how to evaluate an Agent](../../questions/11-evaluation-observability/01-how-to-evaluate-agents.md)). For pairwise comparison, you can look at an agreement measure such as Cohen's Kappa.
3. **Put it into daily regression only once it meets the bar, and recalibrate regularly.** If the model under test, the judge model, or the prompt changes, calibrate again. Keep human review for high-risk release decisions. The judge only provides fast, frequent feedback.

In one sentence: judge with rules first where rules can judge (unit tests, schema, amount reconciliation). Only open-ended quality goes to the judge. People calibrate the judge and act as the backstop.

The judge can hallucinate too. It may judge a fact that does not appear in the material as "supported", or mark a neatly formatted wrong answer as passing. So for factual questions, give it the source text or the tool result, and have the judge compare against it instead of judging from memory. Cases that are still doubtful after the comparison are left to people. Do not use the same model both to generate and as the only judge.

## Runnable Lab

`labs/evl-002/lab.py` has no dependencies. Run it locally. `test_lab.py` next to it is the self-check. It does not call a paid API.

## Follow-ups

**L1 (concept):** How do LLM-as-Judge and human evaluation split the work? Can the judge fully replace people?
→ No. Frequent daily iteration (running regression after every prompt change) relies on the judge, because people cannot keep up in speed or cost. The final check before a release, disputed samples with fuzzy boundaries, and the judge's calibration set rely on people. The two complement each other: people set the standard, and the judge scales it up.

**L2 (engineering):** How do you prove your judge scores accurately? What if you change the judge model?
→ Run it on a gold set labeled by people, report precision/recall or an agreement measure, and ship only if it meets the bar. For pairwise comparison, score twice with the order swapped. The rate of disagreement between the two orders is itself a number to monitor. Changing the judge model is like changing the ruler. Historical scores cannot be compared directly. Rerun calibration on the same gold set, and record the judge version and the prompt version in the evaluation report.

**L3 (verification):** You said "the judge agrees with people 90% of the time". What is the denominator? Who labeled the gold set, and how many items? What is the baseline? Are the judge and the model under test from the same vendor?
→ This is the three-part verification. Only if you can give the sample size, who labeled it, how it was sampled, and the relationship between the judge's source and the model under test, have you really calibrated. If you only report a percentage and cannot explain the denominator and where the labels came from, everything you said about guarding against bias is memorized, and the concept points are zero.

## Common pitfalls

- Scoring a pairwise comparison only once, without swapping the order. Position bias gets mistaken for a real difference.
- The judge and the model under test are from the same vendor, and self-preference is not checked separately.
- Reporting "90% agreement with people" without being able to explain the denominator, who labeled it, and the sample size.
- Relying only on the judge's conclusion for fact checks too. The judge itself can claim support that is not there.

## Evidence and sources

- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (Zheng et al., 2023)](https://arxiv.org/abs/2306.05685) — the original measurements of position, length, and self-preference bias, and of the judge's reasoning limit. The 65.0%, 91.3%, 8.7%, and 14/20 → 3/20 figures in this question all come from this paper. Note that it measured 2023 models, and the numbers cannot be applied directly to today's judges
- [Anthropic Engineering — Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) — official: how the three scoring methods (rules, model, human) divide the work, and that a model judge should be calibrated on human labels
- Evidence note: the bias categories and the paper's numbers are from primary sources. The order of the calibration steps and the choice to "guard against it as a risk" are the author's inference, from my own evaluation practice.

## Pass criteria

- [ ] Say the 30-second answer with the book closed, without stalling
- [ ] Explain how to guard against each of the four pitfalls, and know that the MT-Bench paper reached no conclusion on self-preference at the time
- [ ] Write a judge calibration plan for one of your own systems: how to sample the gold set, which agreement measure to use, and when to recalibrate
- [ ] Answer the L3 follow-up with numbers from your own project (denominator, who labeled it, sample size, judge source)
