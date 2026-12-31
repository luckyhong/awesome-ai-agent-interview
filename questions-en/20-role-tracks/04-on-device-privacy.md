<!-- question-metadata
---
id: DEV-002
volume: Specialist tracks
chapter: Specialist tracks
tracks: [on-device]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
asked_in_interviews: 0
source: questions/20-role-tracks/04-on-device-privacy.md
---
-->

# Q4. On-device privacy: how do you verify that data stays local?

`Specialist tracks` · `Difficulty` ⭐⭐⭐⭐ · `Track` on-device · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/20-role-tracks/04-on-device-privacy.md)

## 30-second answer

> Make “stays on-device” auditable by tracing originals, indexes, outputs, logs, crash reports, backups and third-party SDKs separately. On-device and privacy-enhanced cloud processing are not synonyms. Cloud requires separate authorization, minimization, retention and deletion controls.

## Principle

A local note summarizer defaults to device processing. Use a unique synthetic marker to inspect networking, logs, crash reports and backups. If the model is unavailable, expose a limited state rather than silently moving to cloud. For opted-in cloud use, state which fragments, processor and retention limits; redaction reduces risk but does not guarantee anonymity.

Apple Private Cloud Compute describes a particular remote processing and verification architecture, not every cloud provider. Record capability checks and route. Packet capture and logs cover tested paths but cannot prove absence of leaks throughout every SDK/OS path. Verify jurisdiction-specific compliance separately.

## Follow-ups

**L1 (concept)**：Is a local model enough for privacy?
→ No, inspect logs, backups and tools.

**L2 (engineering)**：User disables cloud?
→ Deny all cloud branches, including fallback.

**L3 (verification)**：How test?
→ Synthetic marker through network/log/backup, offline, unavailable model and deletion paths.

## Common pitfalls

- Calling PCC on-device
- claiming redaction eliminates risk
- testing with real private data.

## Evidence and sources

- [Apple Private Cloud Compute](https://security.apple.com/blog/private-cloud-compute)
- [Apple Foundation Models](https://developer.apple.com/foundation-models-framework/)

## Pass criteria

Draw a data-flow table (source, processing location, retention, access), specify five synthetic checks with expected results, and verify no remote requests when cloud is denied.
