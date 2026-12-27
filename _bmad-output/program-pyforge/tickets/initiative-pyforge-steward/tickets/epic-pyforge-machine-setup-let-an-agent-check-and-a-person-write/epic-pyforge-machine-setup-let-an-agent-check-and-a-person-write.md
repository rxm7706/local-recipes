---
type: epic
title: "Let an agent check and a person write (pyforge-machine-setup E07; MCHSTP-CAP-7)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-7]
invariants: [INV-4, INV-5]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: high
---

# Let an agent check and a person write (pyforge-machine-setup E07; MCHSTP-CAP-7)

## Description

Release Match, `E07` of the PRD.

## Outcome

In each harness that the estate uses, an agent answers from `check` and asks the person for each write.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-4 — A person writes: This epic shall keep the rule as the PRD states it.
- INV-5 — No value shown: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-7: The product shall ship a skill with which an agent checks, and refuse each write that no person started. (E07)
- E07-L01 (PRD `E07` line 1): This epic shall meet line 1 of `E07` as the PRD states it. ← MCHSTP-CAP-7
- E07-L02 (PRD `E07` line 2): This epic shall meet line 2 of `E07` as the PRD states it. ← MCHSTP-CAP-7
- E07-L03 (PRD `E07` line 3): This epic shall meet line 3 of `E07` as the PRD states it. ← MCHSTP-CAP-7
- E07-L04 (PRD `E07` line 4): This epic shall meet line 4 of `E07` as the PRD states it. ← MCHSTP-CAP-7
- E07-L05 (PRD `E07` line 5): This epic shall meet line 5 of `E07` as the PRD states it. ← MCHSTP-CAP-7

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 219.1 | The skill ships in the package and setup places it | MCHSTP-CAP-7, E07-L01, E07-L02, E07-L05 |

## Done when

- In each harness that the estate uses, an agent answers from `check` and asks the person for each write.

## Boundaries

- The product cannot stop a program that runs as the person from reading a file, and says so.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-7
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
