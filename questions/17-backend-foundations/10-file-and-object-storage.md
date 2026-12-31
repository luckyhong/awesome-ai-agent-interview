<!-- question-metadata
---
id: BKE-010
volume: 地基卷
chapter: 后端地基
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
---
-->

# Q10. 用户上传的图片和文档，文件该怎么存、怎么传？

`地基卷` · `难度` ⭐⭐⭐ · `轨道` agent / 应用 · `证据` 官方一手+工程推断 · `保质期` 2026-12-31 核验

[English](../../questions-en/17-backend-foundations/10-file-and-object-storage.md)

## 30 秒速答

> 大附件通常存对象存储，数据库记录对象 key、归属、版本、校验和与处理状态。预签名 URL 可减少服务器中转，但它是有期限的能力凭证，不能替代文件归属、大小、类型和内容检查。通过验收后才让 Agent 读。

## 原理图解

上传链路：用户请求上传 → API 鉴权、保留对象 key 与预期大小 → 发短期签名 → 客户端直传 → 后端核实对象、大小、内容、校验和和租户 → quarantined/ready → 解析索引。下载按当前权限签发短期 URL；私有内容 CDN 缓存需隔离。签名 URL 可能在有效期重复使用，特定 key 上传可覆盖已有对象，应用用唯一不可猜 key、版本或条件写保护。

| 问题 | 对策 |
|---|---|
| 上传后客户端说成功但对象缺失 | 查存储真实状态 |
| 超大/伪装类型/损坏 | 限额、检测真实内容、隔离 |
| 中途取消多段上传 | 清理未完成分片与状态 |
| 删除或撤权 | 先阻断新读取，清理缓存和索引；已有 URL 的有效期需考虑 |

极小文件、强事务要求可能适合数据库 BLOB；直传不是无条件规则。对象和 DB 的写入不是同一事务，需要状态机和定期清理孤儿对象。

## 追问链

**L1 (概念层)**：预签名 URL 等同用户登录吗？
→ 不。持有 URL 的人可能使用它，范围和过期必须限制。

**L2 (工程层)**：能否直接把文件名当对象 key？
→ 不应。避免冲突与跨租户覆盖，用服务端生成标识并保存可信元数据。

**L3 (验真层)**：怎么验收？
→ 越权对象、过期 URL、错误大小/校验和、重复上传、孤儿清理、撤权后访问；查对象及记录。

## 常见踩坑

- 仅信任客户端 MIME type。
- 以公共 URL 存个人文件。
- 不回收未完成分片或孤儿对象。

## 证据与来源

- [AWS S3 — Presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/PresignedUrlUploadObject.html) — 上传授权、期限与覆盖语义。
- [AWS S3 — Multipart upload](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html) — 分段及清理。

## 过关标准（掌握门禁）

- [ ] 画上传、核验、索引、下载及删除边界。
- [ ] 区分 URL 期限与资源持续授权。
- [ ] 列出三个实际文件核验反例。
