# Tutor manual actions (not auto-applied)

## GitHub About (API token lacked Administration scope)

Run as `cesar-andress` with a token that can edit repository metadata:

```bash
gh repo edit cesar-andress/hospital-transfer-integrity \
  --description "Monorepo for two coordinated TFGs: multi-tenant secure hospital file-transfer SaaS and Integrity Verification Service (IVS) for clinical data after cyberattacks."

gh repo edit cesar-andress/hospital-transfer-integrity \
  --add-topic python --add-topic fastapi --add-topic healthcare \
  --add-topic multi-tenant --add-topic integrity --add-topic hospital \
  --add-topic saas --add-topic pytest --add-topic docker \
  --add-topic postgresql --add-topic otp --add-topic sha256
```

Omit homepage unless a public docs site exists (none in README today).

## Merge security-ops docs branch

Branch: `docs/security-ops-scaffold`  
Suggested: open PR from that branch into `main` (tutor review), or fast-forward merge locally after review.

## Close / comment GitHub issues when criteria proven

See the tutor briefing; do not close A1/A2/B0/J1 until evidence matches `ISSUES.md`.
