---
type: epic
title: "Take a pack from another repository (pyforge-knowledge-packs E13; KNWPCK-CAP-13)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-13]
invariants: [INV-2, INV-6, INV-10]
sources: [docs/dreams/pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md]
after: []
refined: true
risk: medium
---

# Take a pack from another repository (pyforge-knowledge-packs E13; KNWPCK-CAP-13)

## Description

Release Share. A pack made in one repository is held to the versions of another. It is the PRD's `E13`.

## Outcome

A pack made in one repository is held to the versions of another.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-2 — Installed, never copied: This epic shall keep the rule as the PRD states it.
- INV-6 — Released from its folder: This epic shall keep the rule as the PRD states it.
- INV-10 — Writes are named: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-13: WHEN a person takes a pack from another repository, the product shall hold it to this repository's versions. (E13)
- E13-L01 (PRD `E13` line 1): This epic shall meet line 1 of `E13` as the PRD states it. ← KNWPCK-CAP-13
- E13-L02 (PRD `E13` line 2): This epic shall meet line 2 of `E13` as the PRD states it. ← KNWPCK-CAP-13
- E13-L03 (PRD `E13` line 3): This epic shall meet line 3 of `E13` as the PRD states it. ← KNWPCK-CAP-13

## Done when

- a fixture pack made in one fixture repository with a `pixi.lock` is held to the versions of another with a `uv.lock`, and the check is right both ways. (PRD `E13`)

## Boundaries

- Non-goal: downloading a pack; the Skills CLI or a copy brings it.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-13
- dream — docs/dreams/pyforge-knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E13`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Capability map, the row E13
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
