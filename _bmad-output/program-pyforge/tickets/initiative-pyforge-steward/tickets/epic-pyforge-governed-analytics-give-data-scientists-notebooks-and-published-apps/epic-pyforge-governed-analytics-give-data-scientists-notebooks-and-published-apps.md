---
type: epic
title: "Give data scientists notebooks and published apps (pyforge-governed-analytics E08; GOVANL-CAP-8)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-8]
invariants: [INV-1, INV-5, INV-10]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: high
---

# Give data scientists notebooks and published apps (pyforge-governed-analytics E08; GOVANL-CAP-8)

## Description

Wave 2A, `E08` of the PRD.

## Outcome

UJ-2 and UJ-3 pass, and a hub restart drops no session.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — Zero privilege: This epic shall keep the rule as the PRD states it.
- INV-5 — User code isolated: This epic shall keep the rule as the PRD states it.
- INV-10 — One identity: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-8: The product shall give data scientists notebooks on pinned environments in an isolated namespace, and apps they share by group. (E08)
- E08-L01 (PRD `E08` line 1): This epic shall meet line 1 of `E08` as the PRD states it. ← GOVANL-CAP-8
- E08-L02 (PRD `E08` line 2): This epic shall meet line 2 of `E08` as the PRD states it. ← GOVANL-CAP-8
- E08-L03 (PRD `E08` line 3): This epic shall meet line 3 of `E08` as the PRD states it. ← GOVANL-CAP-8
- E08-L04 (PRD `E08` line 4): This epic shall meet line 4 of `E08` as the PRD states it. ← GOVANL-CAP-8
- E08-L05 (PRD `E08` line 5): This epic shall meet line 5 of `E08` as the PRD states it. ← GOVANL-CAP-8
- E08-L06 (PRD `E08` line 6): This epic shall meet line 6 of `E08` as the PRD states it. ← GOVANL-CAP-8
- E08-L07 (PRD `E08` line 7): This epic shall meet line 7 of `E08` as the PRD states it. ← GOVANL-CAP-8

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 233.1 | JupyterHub spawns isolated notebooks and survives its own restart | GOVANL-CAP-8, E08-L01, E08-L02, E08-L03 |
| 233.2 | Data scientists publish apps to their group under the theme | GOVANL-CAP-8, E08-L04, E08-L05 |
| 233.3 | Notebooks are committed without outputs | GOVANL-CAP-8, E08-L06 |
| 233.4 | The spawner offers nebi environments behind a switch | GOVANL-CAP-8, E08-L07 |

## Done when

- UJ-2 and UJ-3 pass, and a hub restart drops no session.

## Boundaries

- Public app sharing stays off in the estate overlay (pyforge-governed-analytics:AD-21).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-8
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
