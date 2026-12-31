<!-- question-metadata
---
id: BKE-010
volume: Foundations
chapter: Backend foundations
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/17-backend-foundations/10-file-and-object-storage.md
---
-->

# Q10. Handling file and object storage for agent applications

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/17-backend-foundations/10-file-and-object-storage.md)

## 30-second answer

> Large attachments typically live in object storage; database metadata tracks object key, owner, revision, checksum and processing state. Presigned URLs reduce proxy traffic but are time-limited capabilities, not ownership, size, type or content checks. Expose files to agents only after validation.

## Principle

Upload: authenticate request → reserve key and expected size → issue short-lived signature → direct upload → verify object, size, contents, checksum and tenant → quarantine/ready → parse/index. Authorize downloads before issuing short-lived URLs; isolate private CDN caches. A signed URL may be reusable within its lifetime and PUT may replace an object; protect with unique server-generated keys, revision or conditional writes.

| Problem | Response |
|---|---|
| Client reports success but object absent | Check actual storage |
| Oversized, mislabeled or corrupt file | Enforce quotas, inspect content, quarantine |
| Abandoned multipart upload | Clean incomplete parts and state |
| Delete/revoke | Block new reads, remove caches/index; consider existing URL expiry |

Small files or strong transactional requirements may fit database BLOBs; direct upload is not universal. Object and DB writes are separate transactions, requiring lifecycle state and orphan cleanup.

## Follow-ups

**L1 (concept)**：Is a presigned URL a login?
→ No. A bearer may use it, so limit scope and lifetime.

**L2 (engineering)**：May filenames serve as object keys?
→ Avoid collisions and cross-tenant overwrites; generate identifiers server-side and track metadata.

**L3 (verification)**：How verify?
→ Test unauthorized object, expired URL, wrong size/checksum, duplicate upload, orphan cleanup and revocation. Inspect actual storage and metadata.

## Common pitfalls

- Trusting client MIME type alone.
- Making private files public.
- Leaving unfinished parts or orphan objects.

## Evidence and sources

- [AWS S3 — Presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/PresignedUrlUploadObject.html) — Upload scope, expiry and overwrite semantics.
- [AWS S3 — Multipart upload](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html) — Multipart lifecycle and cleanup.

## Pass criteria

- [ ] Draw upload, validation, indexing, download and deletion.
- [ ] Distinguish URL lifetime from ongoing authorization.
- [ ] Give three real file-validation failure cases.
