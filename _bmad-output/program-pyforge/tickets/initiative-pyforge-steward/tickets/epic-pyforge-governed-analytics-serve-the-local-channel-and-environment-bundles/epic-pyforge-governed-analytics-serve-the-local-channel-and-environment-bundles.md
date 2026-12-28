---
type: epic
title: "Serve the local channel and environment bundles (pyforge-governed-analytics E03; GOVANL-CAP-3)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-3]
invariants: [INV-3, INV-4]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: medium
---

# Serve the local channel and environment bundles (pyforge-governed-analytics E03; GOVANL-CAP-3)

## Description

Wave 1A, `E03` of the PRD.

## Outcome

pixi solves from the S3 channel and nebi can push a bundle to zot.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-3 — No public pulls: This epic shall keep the rule as the PRD states it.
- INV-4 — Externalized state: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-3: The product shall serve its local conda channel from S3 and environment bundles from an in-cluster OCI registry. (E03)
- E03-L01 (PRD `E03` line 1): This epic shall meet line 1 of `E03` as the PRD states it. ← GOVANL-CAP-3
- E03-L02 (PRD `E03` line 2): This epic shall meet line 2 of `E03` as the PRD states it. ← GOVANL-CAP-3
- E03-L03 (PRD `E03` line 3): This epic shall meet line 3 of `E03` as the PRD states it. ← GOVANL-CAP-3
- E03-L04 (PRD `E03` line 4): This epic shall meet line 4 of `E03` as the PRD states it. ← GOVANL-CAP-3

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 228.1 | The local channel is published to S3 and solvable | GOVANL-CAP-3, E03-L01, E03-L02 |
| 228.2 | zot stores environment bundles inside the namespace | GOVANL-CAP-3, E03-L03, E03-L04 |

## Done when

- pixi solves from the S3 channel and nebi can push a bundle to zot.

## Boundaries

- zot serves OCI bundles only, never a conda mirror (pyforge-governed-analytics:AD-5).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-3
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
