---
type: epic
title: "Fetch and store the archive (pyforge-machine-setup E12; MCHSTP-CAP-12)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-12]
invariants: [INV-6]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: high
---

# Fetch and store the archive (pyforge-machine-setup E12; MCHSTP-CAP-12)

## Description

Release Watch, `E12` of the PRD. An outline: its Stories are cut at the release's revisit.

## Outcome

A save puts the locked archive in the place that the person named, and a restore fetches the newest.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-6 — Nothing sent: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-12: WHERE a person names a store, the product shall put the locked archive there and fetch the newest. (E12)
- E12-L01 (PRD `E12` line 1): This epic shall meet line 1 of `E12` as the PRD states it. ← MCHSTP-CAP-12
- E12-L02 (PRD `E12` line 2): This epic shall meet line 2 of `E12` as the PRD states it. ← MCHSTP-CAP-12
- E12-L03 (PRD `E12` line 3): This epic shall meet line 3 of `E12` as the PRD states it. ← MCHSTP-CAP-12

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 225.1 | A save puts the locked archive in one store and a restore fetches the newest | MCHSTP-CAP-12, E12-L01, E12-L02, E12-L03 |

## Done when

- A save puts the locked archive in the place that the person named, and a restore fetches the newest.

## Boundaries

- Only the locked archive is sent, on the person's yes.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-12
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
