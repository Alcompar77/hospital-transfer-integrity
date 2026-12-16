# Security and operations track (Depth → Complete)

Formal orientation for both TFGs. This document extends the Depth and Complete
milestones with a shared **security-operations** layer that each student must
deploy **inside their tenant / lab virtual machines**, using **Kubernetes** as
the target runtime and **Ansible** as the reproducible provisioning path.

Existing product work under `saas/` and `api/` remains authoritative for the
MVP gate (`make demo-mvp`, due 2026-12-30). The material below does **not**
replace D1–D3 or A1–A2; it prepares the Depth security narrative.

## Objectives

1. Deploy, inside each student VM, a minimum security stack:
   - **Uptime Kuma** — availability checks and alert history.
   - **Suricata** — network IDS/IPS visibility (lab mode).
   - **AIDE** — host filesystem integrity baselines.
   - **Grafana + Loki** — metrics/logs correlation (already sketched under
     `saas/observability/` for compose; this track requires the **Kubernetes**
     form on the VM).
2. Provision the stack with **Ansible** so that a third party can reproduce
   the deployment and follow **traceability** (who changed what, when, from
   which playbook revision).
3. Include a didactic **backup** playbook that is intentionally incomplete:
   students must investigate integrity, durability, retention, encryption,
   verified restore, offsite copies, checksums / AIDE / hashes, RPO/RTO and
   restore drills (**open points** below).
4. For Alessa’s security track: propose **Bitwarden** (or Bitwarden-compatible
   vault) for **secret storage and rotation**. Scaffold only; full production
   hardening is out of scope of the scaffold and must be justified by the
   student (**open points**).

## Canonical paths in this repository

| Path | Purpose |
|------|---------|
| [`ansible/`](../../ansible/README.md) | Pedagogical Ansible tree (inventory example, playbooks, roles) |
| [`k8s/`](../../k8s/README.md) | Kubernetes manifests for in-VM deploy |
| This file | Binding planning narrative and open points |

Compose-based Grafana/Loki/Kuma under `saas/docker-compose.yml` remains valid
for **local product demos**. Depth requires the student to show the same
capabilities (or a justified subset) **on Kubernetes inside the VM**.

## Suggested order of work

| Step | Owner | Deliverable |
|------|-------|-------------|
| S0 | Both | Read this document; ACK in the related GitHub issue (when opened by the tutor) |
| S1 | Daniel | Ansible inventory for his lab VM + deploy Uptime Kuma + Grafana/Loki namespace |
| S2 | Daniel | Suricata (lab) + AIDE baseline on the host or a dedicated DaemonSet/Job as documented |
| S3 | Alessa | Bitwarden scaffold: deploy proposal, secret classes, rotation policy draft |
| S4 | Both | Backup playbook run (dry-run + one real lab backup) with filled open-point answers |
| S5 | Both | Traceability note: playbook git SHA, inventory host, timestamps, evidence folder |

Control dates for S0–S5 will be set by the tutor in the Depth milestone issues.
Until those issues exist, treat this document as the planning source.

## Traceability requirements (Ansible)

Every accepted demo must show:

1. The exact git revision of the playbooks used (`git rev-parse HEAD`).
2. The inventory host(s) and any group vars that are **not** secret.
3. A chronological log of playbook runs (stdout archived under
   `docs/evidence/ansible/` or equivalent; do not commit secrets).
4. Mapping from role → Kubernetes namespace/workload → observable check
   (Kuma monitor URL, Grafana dashboard, Suricata alert sample, AIDE report).

Secrets must never appear in git. Prefer environment injection or a vault
(see Bitwarden proposal for Alessa).

## Open points — backup (mandatory investigation)

The backup role under `ansible/roles/backup` is a **teaching skeleton**. It is
**not** a complete backup architecture. Students must address, in writing
(memoir annex or issue comment), at least the following open points:

1. **Integrity of backups** — How do you prove a backup was not altered after
   creation? (checksums, signatures, AIDE-like baselines on backup storage.)
2. **Durability** — Where do backups live relative to the production VM? What
   failure modes destroy both live data and backups?
3. **Retention** — Policy for daily/weekly/monthly copies; legal/clinical
   retention vs lab convenience.
4. **Encryption at rest and in transit** — Algorithms, key custody, key
   rotation (link to Bitwarden for Alessa).
5. **Verified restore** — Evidence of at least one restore drill with success
   criteria (file count, hash match, application start).
6. **Offsite / second site** — Even in a lab: second disk, second VM, or object
   storage; justify the choice.
7. **Checksums / hashes / AIDE** — How backup verification interacts with host
   integrity monitoring without false positives.
8. **RPO and RTO** — Numeric targets for the lab scenario and how the playbook
   schedule supports them.
9. **Restore tests** — Cadence, responsible person, and recorded outcomes.
10. **Scope boundaries** — What is backed up (Postgres, IVS SQLite, tenant
    files, Kubernetes etcd/state) and what is explicitly excluded.

Unresolved open points are acceptable for intermediate milestones if listed
with a proposed investigation plan and a date. Closing an open point requires
evidence (command output, restore log, or short design note).

## Open points — Bitwarden (Alessa)

See [`BITWARDEN_PROPOSAL.md`](BITWARDEN_PROPOSAL.md). Scaffold under
`ansible/roles/bitwarden` and `k8s/bitwarden/`. Full HA, SSO, and enterprise
policy are **out of scaffold scope**.

## Relationship to existing issues

| Existing | Status relative to this track |
|----------|-------------------------------|
| D1–D3, A1–A2, B0, J1 | MVP — finish first |
| D6 Security hardening | Application-layer (passwords, HMAC, OTP) — complementary, not replaced |
| A6 SIEM / regulatory | Consumes logs; Grafana/Loki/Suricata feed the narrative |
| D7 Real Linux VM | Natural home for this Kubernetes + Ansible deploy |

Proposed GitHub issues for the tutor to create (paste-ready text):
[`ISSUE_DRAFTS_SECURITY.md`](ISSUE_DRAFTS_SECURITY.md).

## Acceptance (Depth security-ops slice)

Done when:

- [ ] Ansible `site.yml` (or documented subset) applies cleanly against the lab inventory.
- [ ] Kubernetes workloads for Kuma and Grafana+Loki are reachable inside the VM network.
- [ ] Suricata and AIDE produce at least one demonstrable artefact each (alert or report).
- [ ] Backup playbook has been run once; open points 1–10 have written answers or dated plans.
- [ ] Alessa has a Bitwarden deployment proposal + rotation sketch with open points listed.
- [ ] Traceability evidence folder exists without secrets.

Not accepted: screenshots alone; undocumented manual `kubectl` without playbook
or kustomization in git; secrets committed to the repository.
