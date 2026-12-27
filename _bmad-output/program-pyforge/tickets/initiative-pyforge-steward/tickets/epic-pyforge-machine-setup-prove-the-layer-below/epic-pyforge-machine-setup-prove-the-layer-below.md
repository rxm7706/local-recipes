---
type: epic
title: "Prove the layer below (pyforge-machine-setup Match; MCHSTP-CAP-1, MCHSTP-CAP-3, MCHSTP-CAP-4, MCHSTP-CAP-5)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-1, MCHSTP-CAP-3, MCHSTP-CAP-4, MCHSTP-CAP-5]
invariants: [INV-1, INV-2, INV-3, INV-8, INV-15]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: high
---

# Prove the layer below (pyforge-machine-setup Match; MCHSTP-CAP-1, MCHSTP-CAP-3, MCHSTP-CAP-4, MCHSTP-CAP-5)

## Description

Release Match. Before any other work of the release, four trials on the three systems say whether the product's base holds (spine, *What must be proved first*). The PRD has no epic for it: it is built from the spine and the test design. The first Story lays the folder and its job, because a trial on macOS or Windows needs a place to run.

## Outcome

Each of the four trials, Engine, Shells, Lock and Start, has a record that the gates read, and a trial that fails has gone to the operator with the question the spine names.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — Stands alone: This epic shall keep the rule as the PRD states it.
- INV-2 — Thin: This epic shall keep the rule as the PRD states it.
- INV-3 — Looking changes nothing: This epic shall keep the rule as the PRD states it.
- INV-8 — Never in clear: This epic shall keep the rule as the PRD states it.
- INV-15 — Licence: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-1: WHEN a person has only pixi and a checkout, one line shall start the product and refuse a wrong list by row. (E01)
- MCHSTP-CAP-3: WHEN a person says yes to a preview, the product shall put the listed programs and settings in place and change nothing else. (E03)
- MCHSTP-CAP-4: The product shall make bash the default shell and let people and programs find the same four programs first on each system. (E04)
- MCHSTP-CAP-5: WHEN a person saves, the product shall write the listed private files into one new archive that only their passphrase or recovery code opens. (E05)
- E01-L01 (PRD `E01` line 1): This epic shall meet line 1 of `E01` as the PRD states it. ← MCHSTP-CAP-1
- E03-L04 (PRD `E03` line 4): This epic shall meet line 4 of `E03` as the PRD states it. ← MCHSTP-CAP-3
- E04-L01 (PRD `E04` line 1): This epic shall meet line 1 of `E04` as the PRD states it. ← MCHSTP-CAP-4
- E04-L03 (PRD `E04` line 3): This epic shall meet line 3 of `E04` as the PRD states it. ← MCHSTP-CAP-4

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 212.1 | The product's folder builds by itself and a job runs it on three systems | MCHSTP-CAP-1 |
| 212.2 | Trial Engine: mise writes settings and installs on macOS and Windows | MCHSTP-CAP-3 |
| 212.3 | Trial Shells: the guide's lines give each start the same programs | MCHSTP-CAP-4 |
| 212.4 | Trial Lock: the lock opens on three systems and typing stays hidden | MCHSTP-CAP-5 |
| 212.5 | Trial Start: a bare computer reaches the product from pixi alone | MCHSTP-CAP-1 |

## Done when

- Each of the four trials, Engine, Shells, Lock and Start, has a record that the gates read, and a trial that fails has gone to the operator with the question the spine names.

## Boundaries

- Non-goal: a command that a person uses day to day.
- A trial uses home folders of its own; no trial writes into a real one.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-1
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-3
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-4
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-5
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
