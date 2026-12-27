---
type: epic
title: "Give people and programs the same shell (pyforge-machine-setup E04; MCHSTP-CAP-4)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-4]
invariants: [INV-11, INV-12]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: high
---

# Give people and programs the same shell (pyforge-machine-setup E04; MCHSTP-CAP-4)

## Description

Release Match, `E04` of the PRD.

## Outcome

On each system, every listed way to start bash finds the four programs in pixi's folders, and a terminal opens without pixi's bash.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-11 — A way back: This epic shall keep the rule as the PRD states it.
- INV-12 — Same answer everywhere: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-4: The product shall make bash the default shell and let people and programs find the same four programs first on each system. (E04)
- E04-L01 (PRD `E04` line 1): This epic shall meet line 1 of `E04` as the PRD states it. ← MCHSTP-CAP-4
- E04-L02 (PRD `E04` line 2): This epic shall meet line 2 of `E04` as the PRD states it. ← MCHSTP-CAP-4
- E04-L03 (PRD `E04` line 3): This epic shall meet line 3 of `E04` as the PRD states it. ← MCHSTP-CAP-4
- E04-L04 (PRD `E04` line 4): This epic shall meet line 4 of `E04` as the PRD states it. ← MCHSTP-CAP-4
- E04-L05 (PRD `E04` line 5): This epic shall meet line 5 of `E04` as the PRD states it. ← MCHSTP-CAP-4
- E04-L06 (PRD `E04` line 6): This epic shall meet line 6 of `E04` as the PRD states it. ← MCHSTP-CAP-4
- E04-L07 (PRD `E04` line 7): This epic shall meet line 7 of `E04` as the PRD states it. ← MCHSTP-CAP-4

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 216.1 | Setup writes the start-up lines on Ubuntu and keeps an active environment first | MCHSTP-CAP-4, E04-L01, E04-L02, E04-L06 |
| 216.2 | On macOS a terminal gets pixi's bash, and opens without it | MCHSTP-CAP-4, E04-L02, E04-L03, E04-L04, E04-L06 |
| 216.3 | On Windows the terminal opens pixi's bash, and opens without it | MCHSTP-CAP-4, E04-L02, E04-L03, E04-L04, E04-L06 |
| 216.4 | Check starts each shell, and the way back is walked | MCHSTP-CAP-4, E04-L05, E04-L07 |

## Done when

- On each system, every listed way to start bash finds the four programs in pixi's folders, and a terminal opens without pixi's bash.

## Boundaries

- The login shell of macOS is changed by the person.
- Copies that Windows puts before the person's path are reported, not removed.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-4
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
