---
type: epic
title: "Open the portal and show what runs (pyforge-governed-analytics E06; GOVANL-CAP-6)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-6]
invariants: [INV-7, INV-10]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: high
---

# Open the portal and show what runs (pyforge-governed-analytics E06; GOVANL-CAP-6)

## Description

Wave 1D, `E06` of the PRD.

## Outcome

UJ-1 and UJ-6 pass with each flag ON and OFF.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Flags are runtime only: This epic shall keep the rule as the PRD states it.
- INV-10 — One identity: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-6: The product shall give users a portal behind corporate sign-in and show operators which packages run in each pod. (E06)
- E06-L01 (PRD `E06` line 1): This epic shall meet line 1 of `E06` as the PRD states it. ← GOVANL-CAP-6
- E06-L02 (PRD `E06` line 2): This epic shall meet line 2 of `E06` as the PRD states it. ← GOVANL-CAP-6
- E06-L03 (PRD `E06` line 3): This epic shall meet line 3 of `E06` as the PRD states it. ← GOVANL-CAP-6
- E06-L04 (PRD `E06` line 4): This epic shall meet line 4 of `E06` as the PRD states it. ← GOVANL-CAP-6
- E06-L05 (PRD `E06` line 5): This epic shall meet line 5 of `E06` as the PRD states it. ← GOVANL-CAP-6

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 231.1 | The portal signs users in through the corporate IdP behind a switch | GOVANL-CAP-6, E06-L01 |
| 231.2 | The portal shows only the tiles a user's groups allow | GOVANL-CAP-6, E06-L02 |
| 231.3 | The inventory shows the packages of every running pod | GOVANL-CAP-6, E06-L03, E06-L04, E06-L05 |

## Done when

- UJ-1 and UJ-6 pass with each flag ON and OFF.

## Boundaries

- Plugins and flags only; the existing Django core is not edited.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-6
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
