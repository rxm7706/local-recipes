---
type: epic
title: "Show all computers on one page (pyforge-machine-setup E11; MCHSTP-CAP-11)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-11]
invariants: [INV-5]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: low
---

# Show all computers on one page (pyforge-machine-setup E11; MCHSTP-CAP-11)

## Description

Release Watch, `E11` of the PRD. An outline: its Stories are cut at the release's revisit.

## Outcome

One private page names each computer with its last save, last restore and open differences.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-5 — No value shown: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-11: WHEN a person asks, the product shall show all their computers on one private page. (E11)
- E11-L01 (PRD `E11` line 1): This epic shall meet line 1 of `E11` as the PRD states it. ← MCHSTP-CAP-11
- E11-L02 (PRD `E11` line 2): This epic shall meet line 2 of `E11` as the PRD states it. ← MCHSTP-CAP-11

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 224.1 | A private page shows each computer's last save, restore and check | MCHSTP-CAP-11, E11-L01, E11-L02 |

## Done when

- One private page names each computer with its last save, last restore and open differences.

## Boundaries

- The page is written into no checkout.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-11
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
