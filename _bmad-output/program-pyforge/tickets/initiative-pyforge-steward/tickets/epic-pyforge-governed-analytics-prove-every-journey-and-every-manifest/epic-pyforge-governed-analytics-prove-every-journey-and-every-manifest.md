---
type: epic
title: "Prove every journey and every manifest (pyforge-governed-analytics E02; GOVANL-CAP-2)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-2]
invariants: [INV-1, INV-5, INV-6, INV-12]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: high
---

# Prove every journey and every manifest (pyforge-governed-analytics E02; GOVANL-CAP-2)

## Description

Wave 0, `E02` of the PRD.

## Outcome

An empty feature runs red against a target, every base manifest is admitted under restricted-v2, and a missing overlay key is refused by name.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — Zero privilege: This epic shall keep the rule as the PRD states it.
- INV-5 — User code isolated: This epic shall keep the rule as the PRD states it.
- INV-6 — Core/overlay boundary: This epic shall keep the rule as the PRD states it.
- INV-12 — Acceptance first: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-2: The product shall prove every user journey by automated acceptance scenarios, admit every manifest under restricted-v2 and refuse any overlay that breaks its contract. (E02)
- E02-L01 (PRD `E02` line 1): This epic shall meet line 1 of `E02` as the PRD states it. ← GOVANL-CAP-2
- E02-L02 (PRD `E02` line 2): This epic shall meet line 2 of `E02` as the PRD states it. ← GOVANL-CAP-2
- E02-L03 (PRD `E02` line 3): This epic shall meet line 3 of `E02` as the PRD states it. ← GOVANL-CAP-2
- E02-L04 (PRD `E02` line 4): This epic shall meet line 4 of `E02` as the PRD states it. ← GOVANL-CAP-2
- E02-L05 (PRD `E02` line 5): This epic shall meet line 5 of `E02` as the PRD states it. ← GOVANL-CAP-2
- E02-L06 (PRD `E02` line 6): This epic shall meet line 6 of `E02` as the PRD states it. ← GOVANL-CAP-2
- E02-L07 (PRD `E02` line 7): This epic shall meet line 7 of `E02` as the PRD states it. ← GOVANL-CAP-2
- E02-L08 (PRD `E02` line 8): This epic shall meet line 8 of `E02` as the PRD states it. ← GOVANL-CAP-2
- E02-L09 (PRD `E02` line 9): This epic shall meet line 9 of `E02` as the PRD states it. ← GOVANL-CAP-2

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 227.1 | The acceptance harness runs every feature against a target | GOVANL-CAP-2, E02-L01, E02-L02 |
| 227.2 | Test identities and sign-in helpers stand in for the IdP | GOVANL-CAP-2, E02-L03 |
| 227.3 | The admission tier proves every manifest under restricted-v2 | GOVANL-CAP-2, E02-L04, E02-L05 |
| 227.4 | The overlay contract refuses a broken overlay | GOVANL-CAP-2, E02-L06, E02-L07, E02-L08 |
| 227.5 | The base creates the isolation every workload needs | GOVANL-CAP-2, E02-L09 |

## Done when

- An empty feature runs red against a target, every base manifest is admitted under restricted-v2, and a missing overlay key is refused by name.

## Boundaries

- Non-goal: screenshot diffing (pyforge-governed-analytics:AD-13).
- CRC is not used in CI (pyforge-governed-analytics:AD-14).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-2
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
