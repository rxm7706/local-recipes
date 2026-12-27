---
type: epic
title: "Restore the private files on the next computer (pyforge-machine-setup E06; MCHSTP-CAP-6)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-6]
invariants: [INV-4, INV-5, INV-7, INV-8, INV-9, INV-10, INV-11]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: high
---

# Restore the private files on the next computer (pyforge-machine-setup E06; MCHSTP-CAP-6)

## Description

Release Match, `E06` of the PRD.

## Outcome

An archive made on one system restores on the other two, and a second restore changes nothing.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-4 — A person writes: This epic shall keep the rule as the PRD states it.
- INV-5 — No value shown: This epic shall keep the rule as the PRD states it.
- INV-7 — Trust never travels: This epic shall keep the rule as the PRD states it.
- INV-8 — Never in clear: This epic shall keep the rule as the PRD states it.
- INV-9 — Refuse before the first write: This epic shall keep the rule as the PRD states it.
- INV-10 — Twice is once: This epic shall keep the rule as the PRD states it.
- INV-11 — A way back: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-6: WHEN a person restores an archive, the product shall write its files closed to others, and none over a file that changed here. (E06)
- E06-L01 (PRD `E06` line 1): This epic shall meet line 1 of `E06` as the PRD states it. ← MCHSTP-CAP-6
- E06-L02 (PRD `E06` line 2): This epic shall meet line 2 of `E06` as the PRD states it. ← MCHSTP-CAP-6
- E06-L03 (PRD `E06` line 3): This epic shall meet line 3 of `E06` as the PRD states it. ← MCHSTP-CAP-6
- E06-L04 (PRD `E06` line 4): This epic shall meet line 4 of `E06` as the PRD states it. ← MCHSTP-CAP-6
- E06-L05 (PRD `E06` line 5): This epic shall meet line 5 of `E06` as the PRD states it. ← MCHSTP-CAP-6
- E06-L06 (PRD `E06` line 6): This epic shall meet line 6 of `E06` as the PRD states it. ← MCHSTP-CAP-6
- E06-L07 (PRD `E06` line 7): This epic shall meet line 7 of `E06` as the PRD states it. ← MCHSTP-CAP-6
- E06-L08 (PRD `E06` line 8): This epic shall meet line 8 of `E06` as the PRD states it. ← MCHSTP-CAP-6
- E06-L09 (PRD `E06` line 9): This epic shall meet line 9 of `E06` as the PRD states it. ← MCHSTP-CAP-6
- E06-L11 (PRD `E06` line 11): This epic shall meet line 11 of `E06` as the PRD states it. ← MCHSTP-CAP-6
- E06-L12 (PRD `E06` line 12): This epic shall meet line 12 of `E06` as the PRD states it. ← MCHSTP-CAP-6

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 218.1 | Restore opens an archive and refuses a wrong one before it writes | MCHSTP-CAP-6, E06-L03, E06-L04, E06-L06, E06-L07, E06-L11, E06-L12 |
| 218.2 | Restore decides each file by one table and asks where both changed | MCHSTP-CAP-6, E06-L05 |
| 218.3 | Restore writes each private file closed to others, whole or not at all | MCHSTP-CAP-6, E06-L01, E06-L02, E06-L08, E06-L09 |

## Done when

- An archive made on one system restores on the other two, and a second restore changes nothing.

## Boundaries

- Non-goal: fetching the archive (`E12`).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-6
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
