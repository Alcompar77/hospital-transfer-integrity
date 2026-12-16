# Kubernetes manifests (in-VM security-ops)

Target: a Kubernetes distribution running **inside the student lab VM**
(k3s, k3d, microk8s, or equivalent). These manifests are intentionally
minimal teaching stubs. Harden before any non-lab use.

See [`docs/project/SECURITY_OPS.md`](../docs/project/SECURITY_OPS.md).

## Apply

```bash
kubectl apply -f namespaces/security-ops.yaml
kubectl apply -f uptime-kuma/
kubectl apply -f grafana-loki/
kubectl apply -f suricata/
kubectl apply -f aide/
# Alessa:
kubectl apply -f bitwarden/
```

Prefer driving apply via Ansible (`ansible/playbooks/site.yml`) for
traceability.

## Notes

- Services use `ClusterIP` by default. Expose with NodePort/Ingress only if
  the lab network policy allows it; document the choice.
- Resource requests/limits are placeholders; tune per VM size.
- Suricata and AIDE often need host privileges; the stubs highlight that
  requirement without pretending to be production-ready.
