---
type: epic
title: "An NKP cluster with the data-science pack runs from one tracked config (spec-pyforge-steward CAP-176..CAP-178 / FR-50..FR-52)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-1, STEWRD-CAP-3, STEWRD-CAP-56, STEWRD-CAP-62, STEWRD-CAP-65, STEWRD-CAP-129, STEWRD-CAP-176, STEWRD-CAP-177, STEWRD-CAP-178, STEWRD-REQ-49, STEWRD-REQ-51, STEWRD-REQ-50]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# An NKP cluster with the data-science pack runs from one tracked config (spec-pyforge-steward STEWRD-CAP-176..STEWRD-CAP-178 / FR-50..FR-52)

## Description

Minted 2026-10-31 from the station Dream's section of the same date (Nebari hosted: NKP on kind, then Hetzner, with the data-science pack) and the operator's four rulings of 2026-10-31: local kind first and Hetzner second; nebi-pack in from day one; the chain on this Dream; the monorepo as the GitOps source on a `nic`-written branch, never `main`. STEWRD-CAP-176..STEWRD-CAP-178 on `spec-pyforge-steward`, FR-50..FR-52 on the PRD, no AD moves (AD-1, AD-8, AD-9 and pap:AD-16 as written). Keys `118-1`..`118-3`, `epic-118` (backlog) and `epic-118-retrospective` (optional) through a worktree-local Tier-3 feed seeded from the tracked twin and `sprint-ledger-sync --project steward`; `marshal-policy.toml` `[epic_surfaces]."118"` added with the mint. No existing story, key or status changed; no blocked key flipped. The Hetzner story stays `backlog` until its operator-owned inputs exist; only the operator flips it `blocked`.

## Outcome

Minted 2026-10-31 from the station Dream's section of the same date (Nebari hosted: NKP on kind, then Hetzner, with the data-science pack) and the operator's four rulings of 2026-10-31: local kind first and Hetzner second; nebi-pack in from day one; the chain on this Dream; the monorepo as the GitOps source on a `nic`-written branch, never `main`.

## Requirements

- STEWRD-CAP-1: `steward keys` shall let an operator issue, scope, rotate, audit, inventory and revoke credentials, with the `JFROG_API_KEY` leak closed by a named regression test.
- STEWRD-CAP-3: `steward provision` shall let an operator or an unattended bmad-loop session materialize and list any named pixi environment or runner and verify the `environment.yaml` sync gate.
- STEWRD-CAP-56: A Mason `conda-forge-expert` lane shall build local recipes for `nebari-infrastructure-core` and, if the registry is adopted, the `frames` client.
- STEWRD-CAP-62: Steward shall document a reproducible OpenShift Local bring-up, from Podman Desktop's CRC extension to Running with `oc` authenticated and the internal-registry push pattern.
- STEWRD-CAP-65: `helm install` on the live cluster shall prove Route admission, SCC enforcement, PVC binding and postgres and redis images under an SCC-assigned UID.
- STEWRD-CAP-129: `age` identity files shall arrive as Podman secrets tmpfs-mounted at run time, `_http.py` routing staying env-var-only.
- STEWRD-CAP-176: `steward deploy nic` shall bring an NKP cluster up, tear it down and report on it from one tracked config, wrapping the `nic` verbs by subprocess.
- STEWRD-CAP-177: `steward deploy nic` shall install nebi-pack, then the data-science pack, from the same config as ArgoCD Applications on the cluster it brings up.
- STEWRD-CAP-178: The GitOps source shall be NIC's local directory on kind, or the monorepo on a branch that only `nic`'s deploy key writes.
- STEWRD-REQ-49 (FR-50): `steward deploy nic` shall bring an NKP cluster up, tear it down and report on it from one tracked config. ← STEWRD-CAP-176
- STEWRD-REQ-51 (FR-52): The GitOps source shall be NIC's local directory on kind, or the monorepo on a branch only `nic`'s deploy key writes. ← STEWRD-CAP-178
- STEWRD-REQ-50 (FR-51): `steward deploy nic` shall install nebi-pack, then the data-science pack, from the same config as ArgoCD Applications. ← STEWRD-CAP-177

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-1, STEWRD-CAP-3, STEWRD-CAP-56, STEWRD-CAP-62, STEWRD-CAP-65, STEWRD-CAP-129, STEWRD-CAP-176, STEWRD-CAP-177, STEWRD-CAP-178 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 118` (ledger key `epic-118`: in-progress).
