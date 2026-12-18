# Contributing (students)

Canonical repo: `cesar-andress/hospital-transfer-integrity` (public).

1. Fork → clone your fork.
2. Branch from `main` (`feat/…`, `fix/…`).
3. Touch primarily `saas/` **or** `api/` (see [`docs/architecture/BOUNDARY.md`](docs/architecture/BOUNDARY.md)).
4. Keep commits and PR text in **English**.
5. Run the relevant tests before opening a PR.
6. Open a PR into `cesar-andress/hospital-transfer-integrity:main`.
7. Link the GitHub Issue / milestone.

Do not put local agent/IDE policy into tracked files. Do not weaken git hooks with `--no-verify`.

## Collaboration and peer review

Helping each other is expected: contract questions, Docker, joint demo script, and reviewing each other’s PRs with comments. Each student still owns their package (`saas/` or `api/`). Do not rewrite the other person’s core code; joint changes stay on the boundary, compose wiring, and shared docs/scripts. Closing the MVP also requires a live (or screen-shared) demo to the tutor, not only merged PRs.

## Layout

```text
saas/     Daniel — multi-tenant transfer SaaS
api/      Alessa — Integrity Verification Service (IVS)
docs/     Shared architecture + canonical HTTP contract
```
