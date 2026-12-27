---
type: epic
title: "Start on a computer that has only pixi (pyforge-machine-setup E01; MCHSTP-CAP-1, MCHSTP-CAP-7)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-1, MCHSTP-CAP-7]
invariants: [INV-4, INV-6, INV-12, INV-13]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: medium
---

# Start on a computer that has only pixi (pyforge-machine-setup E01; MCHSTP-CAP-1, MCHSTP-CAP-7)

## Description

Release Match, `E01` of the PRD.

## Outcome

On a computer with pixi and a checkout, one line starts the product, and a wrong list is refused by row.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-4 — A person writes: This epic shall keep the rule as the PRD states it.
- INV-6 — Nothing sent: This epic shall keep the rule as the PRD states it.
- INV-12 — Same answer everywhere: This epic shall keep the rule as the PRD states it.
- INV-13 — Lists hold no value: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-1: WHEN a person has only pixi and a checkout, one line shall start the product and refuse a wrong list by row. (E01)
- MCHSTP-CAP-7: The product shall ship a skill with which an agent checks, and refuse each write that no person started. (E07)
- E01-L01 (PRD `E01` line 1): This epic shall meet line 1 of `E01` as the PRD states it. ← MCHSTP-CAP-1
- E01-L02 (PRD `E01` line 2): This epic shall meet line 2 of `E01` as the PRD states it. ← MCHSTP-CAP-1
- E01-L03 (PRD `E01` line 3): This epic shall meet line 3 of `E01` as the PRD states it. ← MCHSTP-CAP-1
- E01-L04 (PRD `E01` line 4): This epic shall meet line 4 of `E01` as the PRD states it. ← MCHSTP-CAP-1
- E01-L05 (PRD `E01` line 5): This epic shall meet line 5 of `E01` as the PRD states it. ← MCHSTP-CAP-1
- E01-L06 (PRD `E01` line 6): This epic shall meet line 6 of `E01` as the PRD states it. ← MCHSTP-CAP-1
- E01-L07 (PRD `E01` line 7): This epic shall meet line 7 of `E01` as the PRD states it. ← MCHSTP-CAP-1
- E01-L08 (PRD `E01` line 8): This epic shall meet line 8 of `E01` as the PRD states it. ← MCHSTP-CAP-1
- E07-L03 (PRD `E07` line 3): This epic shall meet line 3 of `E07` as the PRD states it. ← MCHSTP-CAP-7
- E07-L04 (PRD `E07` line 4): This epic shall meet line 4 of `E07` as the PRD states it. ← MCHSTP-CAP-7

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 213.1 | One model of a finding, one way to an exit value, in text and in JSON | MCHSTP-CAP-1, MCHSTP-CAP-7, E01-L04, E01-L05, E01-L06, E01-L08, E07-L04 |
| 213.2 | The lists file is read, and a wrong row is refused by its line | MCHSTP-CAP-1, E01-L02, E01-L03 |
| 213.3 | One line starts the product, which finds its own programs | MCHSTP-CAP-1, E01-L01, E01-L07 |
| 213.4 | A command that writes needs a person at a terminal | MCHSTP-CAP-7, E07-L03 |

## Done when

- On a computer with pixi and a checkout, one line starts the product, and a wrong list is refused by row.

## Boundaries

- Non-goal: a start without a checkout; that is `E09`.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-1
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-7
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
