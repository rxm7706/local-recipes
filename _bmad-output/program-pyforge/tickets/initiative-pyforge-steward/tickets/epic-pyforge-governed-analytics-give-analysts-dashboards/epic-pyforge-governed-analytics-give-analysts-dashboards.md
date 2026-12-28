---
type: epic
title: "Give analysts dashboards (pyforge-governed-analytics E11; GOVANL-CAP-11)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-11]
invariants: [INV-10, INV-11]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: medium
---

# Give analysts dashboards (pyforge-governed-analytics E11; GOVANL-CAP-11)

## Description

Wave 2D, `E11` of the PRD.

## Outcome

UJ-5 passes.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-10 — One identity: This epic shall keep the rule as the PRD states it.
- INV-11 — No secret in the tree: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-11: The product shall give analysts Superset dashboards behind corporate sign-in with roles from groups. (E11)
- E11-L01 (PRD `E11` line 1): This epic shall meet line 1 of `E11` as the PRD states it. ← GOVANL-CAP-11
- E11-L02 (PRD `E11` line 2): This epic shall meet line 2 of `E11` as the PRD states it. ← GOVANL-CAP-11
- E11-L03 (PRD `E11` line 3): This epic shall meet line 3 of `E11` as the PRD states it. ← GOVANL-CAP-11

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 236.1 | Superset 6.1 serves dashboards with roles from groups | GOVANL-CAP-11, E11-L01, E11-L02, E11-L03 |

## Done when

- UJ-5 passes.

## Boundaries

- No pure conda-forge Superset is waited for (pyforge-governed-analytics:AD-8).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-11
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
