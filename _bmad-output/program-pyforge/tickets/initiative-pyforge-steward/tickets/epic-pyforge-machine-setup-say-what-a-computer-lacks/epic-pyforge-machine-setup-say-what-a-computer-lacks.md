---
type: epic
title: "Say what a computer lacks (pyforge-machine-setup E02; MCHSTP-CAP-2)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-2]
invariants: [INV-3, INV-5, INV-14]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: high
---

# Say what a computer lacks (pyforge-machine-setup E02; MCHSTP-CAP-2)

## Description

Release Match, `E02` of the PRD.

## Outcome

Each kind of difference that a person can make by hand is named, and a computer as listed gives 0.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-3 — Looking changes nothing: This epic shall keep the rule as the PRD states it.
- INV-5 — No value shown: This epic shall keep the rule as the PRD states it.
- INV-14 — Only adds: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-2: The product shall say what a computer lacks for one repository: programs, settings, private files, sign-ins and a person's steps. (E02)
- E02-L01 (PRD `E02` line 1): This epic shall meet line 1 of `E02` as the PRD states it. ← MCHSTP-CAP-2
- E02-L02 (PRD `E02` line 2): This epic shall meet line 2 of `E02` as the PRD states it. ← MCHSTP-CAP-2
- E02-L03 (PRD `E02` line 3): This epic shall meet line 3 of `E02` as the PRD states it. ← MCHSTP-CAP-2
- E02-L04 (PRD `E02` line 4): This epic shall meet line 4 of `E02` as the PRD states it. ← MCHSTP-CAP-2
- E02-L05 (PRD `E02` line 5): This epic shall meet line 5 of `E02` as the PRD states it. ← MCHSTP-CAP-2
- E02-L06 (PRD `E02` line 6): This epic shall meet line 6 of `E02` as the PRD states it. ← MCHSTP-CAP-2
- E02-L07 (PRD `E02` line 7): This epic shall meet line 7 of `E02` as the PRD states it. ← MCHSTP-CAP-2
- E02-L08 (PRD `E02` line 8): This epic shall meet line 8 of `E02` as the PRD states it. ← MCHSTP-CAP-2

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 214.1 | Check names each program that is missing, older or found second | MCHSTP-CAP-2, E02-L01, E02-L02 |
| 214.2 | Check names each setting and private file that differs, and no value | MCHSTP-CAP-2, E02-L03, E02-L04, E02-L08 |
| 214.3 | Check names each sign-in and step that is left to a person | MCHSTP-CAP-2, E02-L05, E02-L06, E02-L07 |

## Done when

- Each kind of difference that a person can make by hand is named, and a computer as listed gives 0.

## Boundaries

- Non-goal: repairing anything.
- It cannot see whether a newer archive exists, and says so.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-2
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
