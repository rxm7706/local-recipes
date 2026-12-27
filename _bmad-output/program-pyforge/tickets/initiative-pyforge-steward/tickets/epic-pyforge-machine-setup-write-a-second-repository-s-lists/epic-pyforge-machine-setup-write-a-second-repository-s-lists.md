---
type: epic
title: "Write a second repository's lists (pyforge-machine-setup E08; MCHSTP-CAP-8)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-8]
invariants: [INV-13]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: medium
---

# Write a second repository's lists (pyforge-machine-setup E08; MCHSTP-CAP-8)

## Description

Release Share, `E08` of the PRD. An outline: its Stories are cut at the release's revisit.

## Outcome

A repository with no lists has a file that `check` accepts, and one computer is held to two repositories.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-13 — Lists hold no value: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-8: WHEN a repository has no lists, the product shall write a first file that `check` accepts. (E08)
- E08-L01 (PRD `E08` line 1): This epic shall meet line 1 of `E08` as the PRD states it. ← MCHSTP-CAP-8
- E08-L02 (PRD `E08` line 2): This epic shall meet line 2 of `E08` as the PRD states it. ← MCHSTP-CAP-8
- E08-L03 (PRD `E08` line 3): This epic shall meet line 3 of `E08` as the PRD states it. ← MCHSTP-CAP-8
- E08-L04 (PRD `E08` line 4): This epic shall meet line 4 of `E08` as the PRD states it. ← MCHSTP-CAP-8

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 221.1 | A command writes a first lists file for a repository that has none | MCHSTP-CAP-8, E08-L01, E08-L02, E08-L03, E08-L04 |

## Done when

- A repository with no lists has a file that `check` accepts, and one computer is held to two repositories.

## Boundaries

- Non-goal: publishing (`E09`).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-8
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
