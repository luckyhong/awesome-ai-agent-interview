<!-- question-metadata
---
id: TRN-001
volume: Career transition
chapter: Career transition
tracks: [on-device, application]
difficulty: 3
evidence_level: inference
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/18-transition/01-ios-to-ai.md
---
-->

# Q1. Moving from mobile development to AI engineering

`Career transition` · `Difficulty` ⭐⭐⭐ · `Track` on-device / application · `Evidence` inference · `Verified` 2026-12-31

Chinese original: [中文](../../questions/18-transition/01-ios-to-ai.md)

## 30-second answer

> Mobile skills transfer to streaming UX, state management, performance and delivery. Agent engineering also requires service-side execution, retrieval evaluation and authorization. Demonstrate the full request-to-result and recovery path in a small client/server project.

## Principle

Build a course-document assistant with synthetic materials, not employer data. First ship a Swift/Android client with citations and cancellation plus a small backend in Python or a familiar language. Add authenticated read-only tools, timeouts and explicit offline cache labels. A disconnect must not appear as success.

Apple Foundation Models provides local and cloud capabilities, but check device, model and service availability. Not everything should fall back to cloud; mobile experience is not automatically inference expertise. Validate in stages: API and persistence, client/server state transitions, then fixed evaluation and failure replay. Pace by skill, not calendar.

## Follow-ups

**L1 (concept)**：What transfers?
→ Use a real state or performance problem you solved.

**L2 (engineering)**：What happens offline?
→ Distinguish cached, executing, unknown and terminal states.

**L3 (verification)**：How prove the transition?
→ Replay a synthetic failure and recovery and identify your own contribution.

## Common pitfalls

- Only calling chat APIs
- publishing employer data
- assuming local inference on every device.

## Evidence and sources

- [Apple Foundation Models](https://developer.apple.com/foundation-models-framework/)
- [Anthropic agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

The practice method and examples above are editorial recommendations, not hiring statistics or claims about personal production experience.

## Pass criteria

Use [backend foundations](../../docs/SYSTEM-ENGINEERING.en.md) and [on-device inference](../20-role-tracks/03-on-device-llm.md) to fill gaps. Demonstrate that a late event cannot overwrite cancellation; submit a data-flow diagram and executable test.
