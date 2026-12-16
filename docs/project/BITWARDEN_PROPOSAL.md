# Bitwarden proposal (Alessa — security track)

**Status:** pedagogical proposal and scaffold. Not a complete production
deployment.  
**Owner:** Alessa Renata Comparini Ceroni (`api/` / cyber integrity TFG).  
**Related paths:** `ansible/roles/bitwarden/`, `k8s/bitwarden/`.

## Purpose

Provide a formal place for **secret custody and rotation** in the lab
environment that supports the Integrity Verification Service (tokens,
signing keys for Depth M2, database credentials, webhook secrets shared at
the boundary). Bitwarden (self-hosted or Bitwarden-compatible vault) is the
recommended teaching vehicle because it makes rotation and access audit
visible without embedding secrets in git.

Daniel’s SaaS may consume rotated secrets later; Alessa owns the vault
proposal and the first lab instance.

## What the scaffold provides

1. Kubernetes namespace and Deployment/Service stubs under `k8s/bitwarden/`.
2. Ansible role stubs that document variables and expected evidence.
3. This proposal: operational outline and **open points**.

What it does **not** provide: production TLS termination policy, SSO,
organisational policies, high availability, or automated rotation jobs wired
to every service.

## Suggested mounting and operation (lab)

1. Deploy the Bitwarden (or vaultwarden) chart/manifests into the
   `security-ops` namespace on the lab Kubernetes cluster inside the VM.
2. Initialise an organisation and two collections, for example:
   - `ivs-runtime` — `IVS_REQUIRE_TOKEN`, DB paths that are sensitive, future
     signing private keys.
   - `joint-boundary` — shared `INTEGRITY_SHARED_TOKEN` material agreed with
     Daniel (never commit the live value).
3. Document how the IVS process obtains secrets at start (env file rendered
   by Ansible from vault CLI, sealed secret, or manual export for the lab).
4. Define a **rotation cadence** (e.g. lab token every 14 days) and record
   each rotation in `docs/evidence/` without writing the secret itself.

## Open points (mandatory investigation)

Students (Alessa primary; Daniel when consuming shared tokens) must address:

1. **Threat model** — What does Bitwarden protect against in this TFG lab
   that `.env` files do not? What does it not protect against?
2. **Master password / recovery** — Custody of the organisation owner
   credentials; dual-control vs single-student lab reality.
3. **Rotation procedure** — Step-by-step for `INTEGRITY_SHARED_TOKEN` and for
   future Ed25519 signing keys (A3), including IVS restart and SaaS update.
4. **Break-glass** — How to recover if the vault is unavailable during a
   joint demo.
5. **Audit trail** — Which Bitwarden events are exported to Loki/SIEM-shaped
   logs for the memoir.
6. **Network exposure** — Bind to localhost / private NetworkPolicy only;
   justify any ingress.
7. **Backup of the vault** — Link to the backup open points in
   [`SECURITY_OPS.md`](SECURITY_OPS.md); a vault without recoverable backups
   is a single point of failure.
8. **Compliance framing** — Short academic note (not legal advice) relating
   secret management to GDPR/NIS2 themes already expected in A6.
9. **Alternative evaluation** — Why Bitwarden vs sealed-secrets vs SOPS vs
   cloud KMS for this academic scope.
10. **Non-goals** — Explicit list of production features deferred with tutor
    ACK if needed.

## Acceptance for the proposal (not full implementation)

- [ ] Scaffold manifests/roles present and documented.
- [ ] Written answers or dated plans for open points 1–10.
- [ ] At least one lab secret class listed with owner and rotation interval.
- [ ] No live secrets in git.

Full automation of rotation across SaaS and IVS is **Depth/Complete stretch**
and requires tutor scope confirmation.
