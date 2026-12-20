---
name: "never-run-a-destructive-kubectl-write-delete-scale-patch-aga"
description: "Never kubectl delete, scale or patch in a cluster's platform namespaces from a session; go through steward deploy"
metadata:
  type: feedback
---

Never run a destructive kubectl write (delete, scale, patch) against a cluster's platform namespaces (argocd, keycloak, cnpg-system, metallb-system, kube-system, nebari-system) from an agent session; change the platform through pyforge steward deploy nic, whose local-kind runs are the sanctioned writer (`docs/how-to/host-nebari.md`).

**Why:** those namespaces hold the platform itself (GitOps, identity, the database operator, networking); a hand write there breaks every workload, and the operator's own setup refuses such writes in its auto mode.

**How to apply:** read with kubectl get and describe; for a change, use the deploy verb, or hand the operator the command.

Enforcement: prose — this record
