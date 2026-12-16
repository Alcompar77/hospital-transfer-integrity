# Ansible (pedagogical security-ops)

Formal, minimal Ansible tree for the Depth security-operations track.
See [`docs/project/SECURITY_OPS.md`](../docs/project/SECURITY_OPS.md).

## Layout

```text
ansible/
  inventory/hosts.example.yml
  playbooks/site.yml
  playbooks/backup.yml
  roles/
    common/
    uptime_kuma/
    grafana_loki/
    suricata/
    aide/
    backup/          # didactic; many open points
    bitwarden/       # Alessa scaffold; open points
```

## Prerequisites

- Ansible 2.14+ (or the version available in the lab).
- SSH access to the lab VM listed in inventory.
- A Kubernetes distribution on the VM (k3s / k3d / microk8s — student choice;
  document it).
- `kubectl` configured for that cluster on the control node or on the VM.

## Traceability

Before every accepted demo run:

```bash
git rev-parse HEAD
ansible-playbook -i inventory/hosts.yml playbooks/site.yml --check
# then without --check when ready; archive stdout under docs/evidence/ansible/
```

Never commit real inventory with production IPs and credentials. Copy
`hosts.example.yml` to an untracked `hosts.yml`.

## Roles (intent)

| Role | Intent |
|------|--------|
| `common` | Packages, evidence directories, kubectl sanity |
| `uptime_kuma` | Apply `k8s/uptime-kuma` manifests |
| `grafana_loki` | Apply `k8s/grafana-loki` manifests |
| `suricata` | Lab IDS install or DaemonSet stub |
| `aide` | Host AIDE initialise/check wrappers |
| `backup` | Didactic backup; **open points required** |
| `bitwarden` | Alessa vault scaffold; **open points required** |
