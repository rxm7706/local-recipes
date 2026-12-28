---
type: epic
title: "Run the product on a developer's computer (pyforge-governed-analytics E14; GOVANL-CAP-14)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-14]
invariants: [INV-6, INV-11, INV-13]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: high
---

# Run the product on a developer's computer (pyforge-governed-analytics E14; GOVANL-CAP-14)

## Description

Wave 1A–2D, `E14` of the PRD.

## Outcome

A developer with only pixi brings every Wave 1–2 service up on Linux, macOS or WSL2, runs the local suite green, and the core holds no desktop branch.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-6 — Core/overlay boundary: This epic shall keep the rule as the PRD states it.
- INV-11 — No secret in the tree: This epic shall keep the rule as the PRD states it.
- INV-13 — Configuration, not a fork: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-14: The product shall run every Wave 1–2 service on one developer computer from pixi alone, with the same core and only its settings changed. (E14)
- E14-L01 (PRD `E14` line 1): This epic shall meet line 1 of `E14` as the PRD states it. ← GOVANL-CAP-14
- E14-L02 (PRD `E14` line 2): This epic shall meet line 2 of `E14` as the PRD states it. ← GOVANL-CAP-14
- E14-L03 (PRD `E14` line 3): This epic shall meet line 3 of `E14` as the PRD states it. ← GOVANL-CAP-14
- E14-L04 (PRD `E14` line 4): This epic shall meet line 4 of `E14` as the PRD states it. ← GOVANL-CAP-14
- E14-L05 (PRD `E14` line 5): This epic shall meet line 5 of `E14` as the PRD states it. ← GOVANL-CAP-14
- E14-L06 (PRD `E14` line 6): This epic shall meet line 6 of `E14` as the PRD states it. ← GOVANL-CAP-14
- E14-L07 (PRD `E14` line 7): This epic shall meet line 7 of `E14` as the PRD states it. ← GOVANL-CAP-14
- E14-L08 (PRD `E14` line 8): This epic shall meet line 8 of `E14` as the PRD states it. ← GOVANL-CAP-14
- E14-L09 (PRD `E14` line 9): This epic shall meet line 9 of `E14` as the PRD states it. ← GOVANL-CAP-14

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 239.1 | Every service reads its backing services from settings | GOVANL-CAP-14, E14-L01, E14-L02 |
| 239.2 | The desktop pixi environments and process-compose start every service | GOVANL-CAP-14, E14-L03 |
| 239.3 | A local channel and local stores stand in for S3 and zot | GOVANL-CAP-14, E14-L04 |
| 239.4 | Each service migrates and runs on SQLite | GOVANL-CAP-14, E14-L05 |
| 239.5 | A developer signs in locally, alone or through the portal | GOVANL-CAP-14, E14-L06 |
| 239.6 | Pipelines and lineage run on the desktop | GOVANL-CAP-14, E14-L07 |
| 239.7 | The acceptance suites run against a local target | GOVANL-CAP-14, E14-L08 |
| 239.8 | A developer guide takes a new developer from clone to green | GOVANL-CAP-14, E14-L09 |

## Done when

- A developer with only pixi brings every Wave 1–2 service up on Linux, macOS or WSL2, runs the local suite green, and the core holds no desktop branch.

## Boundaries

- The desktop proves nothing about restricted-v2, the namespace split, NetworkPolicy, KubernetesExecutor, KubeSpawner, multi-user isolation, S3 semantics or SQLite concurrency at load; those scenarios are `@estate_only` and stay estate tests (pyforge-governed-analytics:AD-25).
- Topology is a profile, never a runtime flag (INV-7); only the local OIDC provider is a flag.
- No container runtime: pixi and conda-forge tooling only (operator steer 5).
- Native Windows is out of scope; Windows runs the Linux profile inside WSL2 (NFR-14).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-14
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
