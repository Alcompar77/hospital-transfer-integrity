# Paste-ready GitHub issue drafts (tutor)

Do **not** auto-create these unless the tutor decides to. English bodies match
the voice of existing MVP issues. Suggested labels: `track:saas` /
`track:api` / `track:joint`, `ambitious`, milestone **Depth**.

---

## Draft S0 — ACK security-ops planning

**Title:** `S0: ACK security-ops planning (Kuma, Suricata, AIDE, Grafana/Loki, K8s, Ansible)`

**Body:**

```markdown
## Summary

Read `docs/project/SECURITY_OPS.md` and `docs/project/BITWARDEN_PROPOSAL.md`.
Comment `ACK` with five lines max: what you will deploy on the lab VM, what
remains an open point for you, and how this relates to your MVP issues.

## Done when

- [ ] Daniel ACK
- [ ] Alessa ACK
- [ ] Neither ACK contradicts SECURITY_OPS.md

Labels: `track:joint`, `boundary`
Milestone: Depth
```

---

## Draft S1 — Daniel: Kuma + Grafana/Loki on Kubernetes (VM)

**Title:** `S1: Deploy Uptime Kuma and Grafana/Loki on lab Kubernetes via Ansible`

**Body:**

```markdown
## Summary

Using `ansible/` and `k8s/`, deploy Uptime Kuma and Grafana+Loki into the lab
VM Kubernetes cluster. Compose under `saas/observability/` may inspire
dashboards but is not a substitute for the in-VM Kubernetes deploy.

## Done when

- [ ] Ansible role(s) apply from a documented inventory
- [ ] Kuma UI reachable on the lab network; at least two monitors defined
- [ ] Grafana provisioned with a Loki datasource
- [ ] Traceability note with playbook git SHA and evidence path
- [ ] No secrets in git

Assignee: Daniel. Labels: `track:saas`, `ambitious`. Milestone: Depth.
```

---

## Draft S2 — Daniel: Suricata + AIDE

**Title:** `S2: Suricata lab IDS and AIDE host integrity baseline`

**Body:**

```markdown
## Summary

Deploy Suricata (lab/IDS mode) and AIDE so that one network event and one
filesystem integrity report can be shown in the Depth demo narrative.

## Done when

- [ ] Suricata produces at least one demonstrable alert or eve.json sample
- [ ] AIDE init + check documented; report archived under docs/evidence/
- [ ] Ansible/k8s path documented; open points listed if incomplete
- [ ] Interaction with backup open points noted (false positives)

Assignee: Daniel. Labels: `track:saas`, `ambitious`. Milestone: Depth.
```

---

## Draft S3 — Alessa: Bitwarden scaffold and rotation proposal

**Title:** `S3: Bitwarden scaffold and secret-rotation proposal (open points)`

**Body:**

```markdown
## Summary

Follow `docs/project/BITWARDEN_PROPOSAL.md`. Complete the scaffold under
`ansible/roles/bitwarden` and `k8s/bitwarden`. Do **not** claim a full
production vault. Answer or schedule the open points.

## Done when

- [ ] Proposal open points 1–10 answered or dated
- [ ] Secret classes listed (ivs-runtime, joint-boundary, …)
- [ ] Rotation cadence draft for INTEGRITY_SHARED_TOKEN
- [ ] No live secrets in git

Assignee: Alessa. Labels: `track:api`, `ambitious`. Milestone: Depth.
```

---

## Draft S4 — Joint: Backup playbook with formal open points

**Title:** `S4: Didactic backup playbook — run once and address open points`

**Body:**

```markdown
## Summary

Run `ansible/playbooks/backup.yml` (or the documented subset) once against
the lab inventory. Fill the backup open points in SECURITY_OPS.md
(integrity, durability, retention, encryption, verified restore, offsite,
checksums/AIDE, RPO/RTO, restore tests, scope).

## Done when

- [ ] One successful lab backup artefact referenced (path, not secret)
- [ ] Written answers or dated plans for open points 1–10
- [ ] At least one restore drill described (even if partial)
- [ ] Traceability evidence without secrets

Assignees: Daniel and Alessa. Labels: `track:joint`, `ambitious`. Milestone: Depth.
```
