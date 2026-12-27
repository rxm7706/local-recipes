---
type: epic
title: "Say on which harnesses a pack was seen to load (pyforge-knowledge-packs E12; KNWPCK-CAP-12)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-12]
invariants: [INV-2, INV-6]
sources: [docs/dreams/pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md]
after: []
refined: true
risk: medium
---

# Say on which harnesses a pack was seen to load (pyforge-knowledge-packs E12; KNWPCK-CAP-12)

## Description

Release Prove. A reader knows what each harness claim rests on. It is the PRD's `E12`.

## Outcome

A reader knows what each harness claim rests on.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-2 — Installed, never copied: This epic shall keep the rule as the PRD states it.
- INV-6 — Released from its folder: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-12: The product shall state for each harness the evidence that a pack was seen or measured there. (E12)
- E12-L01 (PRD `E12` line 1): This epic shall meet line 1 of `E12` as the PRD states it. ← KNWPCK-CAP-12
- E12-L02 (PRD `E12` line 2): This epic shall meet line 2 of `E12` as the PRD states it. ← KNWPCK-CAP-12
- E12-L03 (PRD `E12` line 3): This epic shall meet line 3 of `E12` as the PRD states it. ← KNWPCK-CAP-12

## Done when

- the table's rows for Claude Code, Cursor and Antigravity hold the evidence of "seen" (ruling 18); Copilot and Devin stand as documented until someone runs them (ruling 24); and no page of the product claims more than the table. (PRD `E12`)

## Boundaries

- Non-goal: starting a harness without the operator's ask.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-12
- dream — docs/dreams/pyforge-knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E12`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Capability map, the row E12
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
