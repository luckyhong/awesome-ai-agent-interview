<!-- question-metadata
---
id: MCP-004
volume: Role track
chapter: MCP
tracks: [agent, application]
difficulty: 4
evidence_level: official
verified_at: 2026-12-31
half_life_days: 180
lab: labs/mcp-004/lab.py
asked_in_interviews: 0
source: questions/08-mcp-protocol/04-mcp-security-risks.md
---
-->

# Q4. What security risks come with third-party MCP servers?

`Role track` · `Difficulty` ⭐⭐⭐⭐ · `Track` Agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/08-mcp-protocol/04-mcp-security-risks.md)

## 30-second answer

> External server descriptions, contents and errors confer neither trust nor permission. Review provenance and versions; scope access by tool, principal and data. Verify risky actions independently before execution. Even a read-only annotation is not proof of behavior or server permissions.

## Principle

Separate two boundaries: a local stdio server is a process with OS and sandbox privileges; a remote server receives data over a network under transport, credential and disclosure policies. Supply chain, injection, excess privilege and log exposure all matter.

| Observation | Independent defense |
|---|---|
| Catalog changes | Pin trusted deployment versions, compare contracts, review added capability |
| Name collision | Route using server identity and qualified tool name |
| OAuth credential | Check audience, expiry and scope; never pass tokens through |
| Result contains action requests | Treat as data, not authorization |
| Overprivileged process | Restrict account, filesystem and network; omit unnecessary secrets |

The 2026-07-28 protocol supports cacheable tool lists. A URL-only cache key is insufficient; account for principal, scope and capability version. Reauthorize at execution. OAuth alone does not approve a specific business write. See [SEC-002](../15-safety-security/02-excessive-agency-least-privilege.md).

## Runnable Lab

[Local mechanism exercise](../../labs/mcp-004/lab.py)

```bash
python3 labs/mcp-004/lab.py
(cd labs/mcp-004 && python3 test_lab.py)
```

Offline catalog/cache and authorization model, not OAuth or a real connector. Test two identities, audience and catalog changes.

## Follow-ups

**L1 (concept)**：Is a read-only annotation a security guarantee?
→ No. It is guidance, not independently enforced access control.

**L2 (engineering)**：Can an old approval cover a changed catalog?
→ Reassess changed contracts or risk scope; never reuse approval for a different action.

**L3 (verification)**：How can isolation be verified?
→ Use two fictional identities and catalog versions; test cross-principal access, wrong audience, cache mixing and unknown risky tools. Verify zero writes.

## Common pitfalls

- Treating tool descriptions as higher-priority instructions.
- Sharing a privileged credential among servers.
- Authorizing at discovery but not execution.

## Evidence and sources

- [MCP Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) — HTTP authorization and token audience constraints.
- [MCP Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) — Discovery, invocation, arguments and errors.
- [MCP release notes](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — Stateless core, MRTR and compatibility changes.

## Pass criteria

- [ ] Identify local and remote trust boundaries.
- [ ] Draw trusted approval and actual execution points.
- [ ] Run the lab and explain tenant-safe caching.
