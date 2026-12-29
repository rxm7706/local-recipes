---
type: epic
title: "Give analysts dashboards (pyforge-governed-analytics E11; GOVANL-CAP-11)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-11, GOVANL-CAP-2, GOVANL-REQ-61, GOVANL-REQ-62, GOVANL-REQ-63, GOVANL-REQ-87]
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
- GOVANL-REQ-61 (FR-159): Superset 6.1 shall install from the local recipe superset 6.1.0, or from the hybrid lock if that recipe is withdrawn. ← GOVANL-CAP-11
- GOVANL-REQ-62 (FR-160): Superset shall sign users in through the IdP and map roles from groups. ← GOVANL-CAP-11
- GOVANL-REQ-63 (FR-161): IF SUPERSET_SECRET_KEY is unset or the default, THEN Superset shall refuse to start. ← GOVANL-CAP-11
- GOVANL-REQ-87 (FR-185): The publication Story shall prepare tag pyforge-governed-analytics-2026.12.28, image promotion and the oc apply -k runbook. ← GOVANL-CAP-2

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 236.1 | Superset 6.1 serves dashboards with roles from groups | GOVANL-CAP-11, GOVANL-REQ-61, GOVANL-REQ-62, GOVANL-REQ-63 |
| 236.2 | Publication prepares the tag, image promotion and the apply runbook | GOVANL-CAP-2, GOVANL-REQ-87 |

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
