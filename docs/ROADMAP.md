# Roadmap: ambitious, shared calendar

Dates match the GitHub milestones on `cesar-andress/hospital-transfer-integrity`.

| Gate | Due (Europe/Madrid EoD) | Meaning |
|------|-------------------------|---------|
| **MVP** | **2026-12-31** | Joint demo-able vertical slice |
| **Depth** | **2027-02-28** | Security + clinical realism |
| **Complete** | **2027-05-31** | Thesis-ready systems + evaluation |

Issues are intentionally ambitious; cut scope only with tutor ACK.

## MVP (due 2026-12-31): must show

**Gate.** On 2026-12-30 the tutor runs `make demo-mvp` from a clean clone. It must exit 0 in under 5 minutes. Full acceptance criteria and control dates: [`project/ISSUES.md`](project/ISSUES.md).

**Daniel (`saas/`)**

- D1 path guards on upload, OTP download and delete (PR 2026-12-11, merged 2026-12-14).
- CI-S: SaaS workflow with PostgreSQL, zero DB skips (2026-12-11).
- D2 real IVS URL, `integrity_baseline_id` / `integrity_status` per transfer, `verify-integrity` endpoint (2026-12-18).
- D3 `vms` table, `max_accounts` and user invites (2026-12-18; only cuttable item, with tutor ACK).

**Alessa (`api/`)**

- A1 durable SQLite store with restart and concurrency tests (PR 2026-12-11, merged 2026-12-14).
- CI-A: IVS workflow with image build and health check (2026-12-11).
- A2 non-root image, HEALTHCHECK, `/data` volume; contract tests green at `0.1.0` (2026-12-18).

**Together**

- B0 ACK with explanation (2026-12-04).
- J1 `make demo-mvp`: upload, baseline, IVS restart, verify `intact`, one-byte change, verify `altered`, cross-tenant refusal, degraded upload with IVS down (2026-12-24).
- **Tutor demo:** the MVP is not closed by merging PRs alone. Both students must show the tutor a live (or screen-shared) demo of the joint path.

**Collaboration.** Peer help and peer review of PRs are welcome (contract questions, Docker, demo script). Each student remains owner of their package: do not rewrite the other’s core code. Joint work stays on the boundary, compose wiring, and `make demo-mvp`.

## After MVP — January 2027 (lab VPS)

Once the MVP gate is green, the tutor provides a shared **VPS** so the joint stack can run outside laptops: real network, persistence, and deploy practice. Scope for January is to bring the existing MVP (SaaS + IVS + joint compose) up on that host and document how to reach it. Feature Depth work continues in parallel under the February milestone; the VPS is for putting what already works live, not for a new product track.

## Depth (due 2027-02-28)

**Daniel:** credits on download; password hashing + webhook HMAC; OTP lockout; Host-based tenant routing started.

**Alessa:** M2 signatures (e.g. Ed25519); M3 synthetic EHR + imaging + attack harness; first metrics table; SIEM-shaped event draft.

## Complete (due 2027-05-31)

**Daniel:** Host routing solid; storage abstraction toward real Linux VM (or honest documented limit); full security hardening; polished demo.

**Alessa:** M4 metrics + SIEM export + regulatory note; insider-modification secondary case; joint demo polished; evaluation corpus reproducible.

---

Labels: `track:saas`, `track:api`, `track:joint`, `boundary`.
