---
type: epic
title: "Recover from a lost computer (pyforge-machine-setup E10; MCHSTP-CAP-10)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-10]
invariants: [INV-5]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: high
---

# Recover from a lost computer (pyforge-machine-setup E10; MCHSTP-CAP-10)

## Description

Release Share, `E10` of the PRD. An outline: its Stories are cut at the release's revisit.

## Outcome

After a lost computer, every key is on a list with the page where it is replaced, and the archive has a new lock.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-5 — No value shown: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-10: WHEN a person says that a computer is lost, the product shall list what to replace and make a new lock. (E10)
- E10-L01 (PRD `E10` line 1): This epic shall meet line 1 of `E10` as the PRD states it. ← MCHSTP-CAP-10
- E10-L02 (PRD `E10` line 2): This epic shall meet line 2 of `E10` as the PRD states it. ← MCHSTP-CAP-10
- E10-L03 (PRD `E10` line 3): This epic shall meet line 3 of `E10` as the PRD states it. ← MCHSTP-CAP-10

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 223.1 | A lost computer gives a list to replace and a new lock | MCHSTP-CAP-10, E10-L01, E10-L02, E10-L03 |

## Done when

- After a lost computer, every key is on a list with the page where it is replaced, and the archive has a new lock.

## Boundaries

- Non-goal: replacing a key at its service.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-10
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
