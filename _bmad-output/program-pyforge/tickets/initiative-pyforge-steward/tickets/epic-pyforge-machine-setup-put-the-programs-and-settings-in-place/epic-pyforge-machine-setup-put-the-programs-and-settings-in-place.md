---
type: epic
title: "Put the programs and settings in place (pyforge-machine-setup E03; MCHSTP-CAP-3)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-3]
invariants: [INV-2, INV-3, INV-4, INV-7, INV-9, INV-10, INV-11, INV-14]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: high
---

# Put the programs and settings in place (pyforge-machine-setup E03; MCHSTP-CAP-3)

## Description

Release Match, `E03` of the PRD.

## Outcome

A trial home on each system goes from empty to a check that names only private files, accounts and steps.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-2 — Thin: This epic shall keep the rule as the PRD states it.
- INV-3 — Looking changes nothing: This epic shall keep the rule as the PRD states it.
- INV-4 — A person writes: This epic shall keep the rule as the PRD states it.
- INV-7 — Trust never travels: This epic shall keep the rule as the PRD states it.
- INV-9 — Refuse before the first write: This epic shall keep the rule as the PRD states it.
- INV-10 — Twice is once: This epic shall keep the rule as the PRD states it.
- INV-11 — A way back: This epic shall keep the rule as the PRD states it.
- INV-14 — Only adds: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-3: WHEN a person says yes to a preview, the product shall put the listed programs and settings in place and change nothing else. (E03)
- E03-L01 (PRD `E03` line 1): This epic shall meet line 1 of `E03` as the PRD states it. ← MCHSTP-CAP-3
- E03-L02 (PRD `E03` line 2): This epic shall meet line 2 of `E03` as the PRD states it. ← MCHSTP-CAP-3
- E03-L03 (PRD `E03` line 3): This epic shall meet line 3 of `E03` as the PRD states it. ← MCHSTP-CAP-3
- E03-L04 (PRD `E03` line 4): This epic shall meet line 4 of `E03` as the PRD states it. ← MCHSTP-CAP-3
- E03-L05 (PRD `E03` line 5): This epic shall meet line 5 of `E03` as the PRD states it. ← MCHSTP-CAP-3
- E03-L06 (PRD `E03` line 6): This epic shall meet line 6 of `E03` as the PRD states it. ← MCHSTP-CAP-3
- E03-L07 (PRD `E03` line 7): This epic shall meet line 7 of `E03` as the PRD states it. ← MCHSTP-CAP-3
- E03-L08 (PRD `E03` line 8): This epic shall meet line 8 of `E03` as the PRD states it. ← MCHSTP-CAP-3
- E03-L09 (PRD `E03` line 9): This epic shall meet line 9 of `E03` as the PRD states it. ← MCHSTP-CAP-3

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 215.1 | Setup shows every change and makes none | MCHSTP-CAP-3, E03-L01, E03-L05 |
| 215.2 | Setup installs each program from the source that its list names | MCHSTP-CAP-3, E03-L03, E03-L06, E03-L08, E03-L09 |
| 215.3 | Setup writes settings by line and key, with a copy of each file first | MCHSTP-CAP-3, E03-L02, E03-L04, E03-L07 |

## Done when

- A trial home on each system goes from empty to a check that names only private files, accounts and steps.

## Boundaries

- Non-goal: removing a program or a line that a person wrote.
- The installer asks for an administrator, never the product.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-3
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
