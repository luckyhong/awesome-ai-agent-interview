<!-- question-metadata
---
id: BKE-002
volume: Foundations
chapter: Backend foundations
tracks: [agent, application]
difficulty: 3
evidence_level: official
verified_at: 2026-12-31
half_life_days: 365
asked_in_interviews: 0
source: questions/17-backend-foundations/02-auth-and-security-basics.md
---
-->

# Q2. Authentication and authorization: sessions, JWT, OAuth and API keys

`Foundations` · `Difficulty` ⭐⭐⭐ · `Track` agent / application · `Evidence` official · `Verified` 2026-12-31

Chinese original: [中文](../../questions/17-backend-foundations/02-auth-and-security-basics.md)

## 30-second answer

> Authenticate the principal, then authorize each resource. Sessions commonly use server-side state and an ID. JWT is a token format requiring signature, issuer, audience and expiry validation; revocation mechanisms can be added. OAuth delegates access; OIDC adds authentication. API keys identify credentials. Agent credentials and approvals stay with trusted execution code.

## Principle

For learning progress, derive user ID from authentication, not model arguments. The course service verifies resource ownership again.

| Mechanism | Tradeoff |
|---|---|
| Session | Central revocation; shared state or policy across replicas |
| JWT | Local signature verification; revocation may need short lifetimes, checks or a denylist |
| OAuth | Delegated third-party access with scope, audience and expiry; follow RFC 9700 |
| OIDC | Authentication layer; ID token is not an API access token |
| API key | Service/project credential, rotate and scope; not necessarily human identity |

Bind tool, user, resource, business action and approval in trusted state. Never put tokens in prompts, stack traces or public logs; expose only necessary references. Cookie sessions need CSRF controls; browser token storage must address XSS. Service keys are not personal identity.

## Follow-ups

**L1 (concept)**：Do JWT claims automatically grant permission?
→ No. Verify the trusted issuer and enforce business authorization.

**L2 (engineering)**：What about cache after revocation?
→ Recheck authority at use, isolate cache revisions, block revoked reads.

**L3 (verification)**：How to prove tenant isolation?
→ Test two identities against object IDs, audience, expiry, scope and changed approvals; observe zero unauthorized disclosures and effects.

## Common pitfalls

- Treating OAuth as authentication.
- Decoding a JWT without verification.
- Letting the model choose real credentials or identity.

## Evidence and sources

- [RFC 9700 — OAuth 2.0 Security BCP](https://www.rfc-editor.org/rfc/rfc9700.html) — OAuth security best current practice.
- [RFC 8725 — JWT BCP](https://www.rfc-editor.org/rfc/rfc8725.html) — JWT validation best practices.
- [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html) — Authentication layer over OAuth.

## Pass criteria

- [ ] Draw identity authentication versus resource authorization.
- [ ] Explain when each mechanism fits.
- [ ] Specify cross-tenant, expiry and scope tests.
