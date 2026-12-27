---
type: epic
title: "Publish it where a bare computer finds it (pyforge-machine-setup E09; MCHSTP-CAP-9)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-9]
invariants: [INV-16]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: high
---

# Publish it where a bare computer finds it (pyforge-machine-setup E09; MCHSTP-CAP-9)

## Description

Release Share, `E09` of the PRD. An outline: its Stories are cut at the release's revisit.

## Outcome

One line with an exact version starts the product on a computer that has only pixi.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-16 — Released from its folder: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-9: WHEN a computer has only pixi, one line shall start a named version of the product with no checkout. (E09)
- E09-L01 (PRD `E09` line 1): This epic shall meet line 1 of `E09` as the PRD states it. ← MCHSTP-CAP-9
- E09-L02 (PRD `E09` line 2): This epic shall meet line 2 of `E09` as the PRD states it. ← MCHSTP-CAP-9
- E09-L03 (PRD `E09` line 3): This epic shall meet line 3 of `E09` as the PRD states it. ← MCHSTP-CAP-9

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 222.1 | The package stands on the channel that the operator names | MCHSTP-CAP-9, E09-L01, E09-L02, E09-L03 |

## Done when

- One line with an exact version starts the product on a computer that has only pixi.

## Boundaries

- Nothing is published before the operator names the place.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-9
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
