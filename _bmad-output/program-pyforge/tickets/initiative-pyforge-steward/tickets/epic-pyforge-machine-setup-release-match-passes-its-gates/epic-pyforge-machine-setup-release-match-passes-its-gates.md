---
type: epic
title: "Release Match passes its gates (pyforge-machine-setup Match; MCHSTP-CAP-1, MCHSTP-CAP-2, MCHSTP-CAP-3, MCHSTP-CAP-4, MCHSTP-CAP-5, MCHSTP-CAP-6, MCHSTP-CAP-7)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-1, MCHSTP-CAP-2, MCHSTP-CAP-3, MCHSTP-CAP-4, MCHSTP-CAP-5, MCHSTP-CAP-6, MCHSTP-CAP-7]
invariants: [INV-1, INV-2, INV-3, INV-4, INV-5, INV-6, INV-7, INV-8, INV-9, INV-10, INV-11, INV-12, INV-13, INV-14, INV-15, INV-16]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: high
---

# Release Match passes its gates (pyforge-machine-setup Match; MCHSTP-CAP-1, MCHSTP-CAP-2, MCHSTP-CAP-3, MCHSTP-CAP-4, MCHSTP-CAP-5, MCHSTP-CAP-6, MCHSTP-CAP-7)

## Description

Release Match. The PRD has no epic for it: it is built from the test design and the shared rules. The gates, this repository's lists, the README, the rehearsal by hand and the tag are Stories on the board.

## Outcome

`pixi run gate-release` exits 0 on the tagged commit, and the operator has set up one computer of each system with it.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — Stands alone: This epic shall keep the rule as the PRD states it.
- INV-2 — Thin: This epic shall keep the rule as the PRD states it.
- INV-3 — Looking changes nothing: This epic shall keep the rule as the PRD states it.
- INV-4 — A person writes: This epic shall keep the rule as the PRD states it.
- INV-5 — No value shown: This epic shall keep the rule as the PRD states it.
- INV-6 — Nothing sent: This epic shall keep the rule as the PRD states it.
- INV-7 — Trust never travels: This epic shall keep the rule as the PRD states it.
- INV-8 — Never in clear: This epic shall keep the rule as the PRD states it.
- INV-9 — Refuse before the first write: This epic shall keep the rule as the PRD states it.
- INV-10 — Twice is once: This epic shall keep the rule as the PRD states it.
- INV-11 — A way back: This epic shall keep the rule as the PRD states it.
- INV-12 — Same answer everywhere: This epic shall keep the rule as the PRD states it.
- INV-13 — Lists hold no value: This epic shall keep the rule as the PRD states it.
- INV-14 — Only adds: This epic shall keep the rule as the PRD states it.
- INV-15 — Licence: This epic shall keep the rule as the PRD states it.
- INV-16 — Released from its folder: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-1: WHEN a person has only pixi and a checkout, one line shall start the product and refuse a wrong list by row. (E01)
- MCHSTP-CAP-2: The product shall say what a computer lacks for one repository: programs, settings, private files, sign-ins and a person's steps. (E02)
- MCHSTP-CAP-3: WHEN a person says yes to a preview, the product shall put the listed programs and settings in place and change nothing else. (E03)
- MCHSTP-CAP-4: The product shall make bash the default shell and let people and programs find the same four programs first on each system. (E04)
- MCHSTP-CAP-5: WHEN a person saves, the product shall write the listed private files into one new archive that only their passphrase or recovery code opens. (E05)
- MCHSTP-CAP-6: WHEN a person restores an archive, the product shall write its files closed to others, and none over a file that changed here. (E06)
- MCHSTP-CAP-7: The product shall ship a skill with which an agent checks, and refuse each write that no person started. (E07)
- E01-L09 (PRD `E01` line 9): This epic shall meet line 9 of `E01` as the PRD states it. ← MCHSTP-CAP-1

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 220.1 | Release Match's gates run on the folder | MCHSTP-CAP-1 |
| 220.2 | This repository's lists name what its computers need | MCHSTP-CAP-2 |
| 220.3 | A new person can start from the README | MCHSTP-CAP-1, E01-L09 |
| 220.4 | The operator sets up one computer of each system with it | MCHSTP-CAP-1, MCHSTP-CAP-2, MCHSTP-CAP-3, MCHSTP-CAP-4, MCHSTP-CAP-5, MCHSTP-CAP-6, MCHSTP-CAP-7 |
| 220.5 | Release Match is tagged and put on no channel | MCHSTP-CAP-1 |

## Done when

- `pixi run gate-release` exits 0 on the tagged commit, and the operator has set up one computer of each system with it.

## Boundaries

- Non-goal: a publication. Ruling 4 reads "nowhere for now"; `E09` holds it.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-1
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-2
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-3
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-4
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-5
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-6
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-7
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
