---
type: epic
title: "Hold every pack to one standard (pyforge-knowledge-packs E02; KNWPCK-CAP-2)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-2]
invariants: [INV-13, INV-15, INV-16, INV-17, INV-18]
sources: [docs/dreams/pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md]
after: []
refined: true
risk: medium
---

# Hold every pack to one standard (pyforge-knowledge-packs E02; KNWPCK-CAP-2)

## Description

Release Keep. Every pack has one shape, and a person knows from one line which rule it breaks. It is the PRD's `E02`.

## Outcome

Every pack has one shape, and a person knows from one line which rule it breaks.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-13 — A pack is a skill: This epic shall keep the rule as the PRD states it.
- INV-15 — A draft is called a draft: This epic shall keep the rule as the PRD states it.
- INV-16 — Knowledge only: This epic shall keep the rule as the PRD states it.
- INV-17 — A pack travels: This epic shall keep the rule as the PRD states it.
- INV-18 — The contract has a number: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-2: The product shall hold every pack to one standard and name each rule that a pack breaks. (E02)
- E02-L01 (PRD `E02` line 1): This epic shall meet line 1 of `E02` as the PRD states it. ← KNWPCK-CAP-2
- E02-L02 (PRD `E02` line 2): This epic shall meet line 2 of `E02` as the PRD states it. ← KNWPCK-CAP-2
- E02-L03 (PRD `E02` line 3): This epic shall meet line 3 of `E02` as the PRD states it. ← KNWPCK-CAP-2
- E02-L04 (PRD `E02` line 4): This epic shall meet line 4 of `E02` as the PRD states it. ← KNWPCK-CAP-2
- E02-L05 (PRD `E02` line 5): This epic shall meet line 5 of `E02` as the PRD states it. ← KNWPCK-CAP-2
- E02-L06 (PRD `E02` line 6): This epic shall meet line 6 of `E02` as the PRD states it. ← KNWPCK-CAP-2
- E02-L07 (PRD `E02` line 7): This epic shall meet line 7 of `E02` as the PRD states it. ← KNWPCK-CAP-2
- E02-L08 (PRD `E02` line 8): This epic shall meet line 8 of `E02` as the PRD states it. ← KNWPCK-CAP-2
- E02-L09 (PRD `E02` line 9): This epic shall meet line 9 of `E02` as the PRD states it. ← KNWPCK-CAP-2
- E02-L10 (PRD `E02` line 10): This epic shall meet line 10 of `E02` as the PRD states it. ← KNWPCK-CAP-2

## Done when

- a fixture pack made by hand fails for each rule, with a message that names the rule, and a fixture draft passes with a list of what it lacks. (PRD `E02`)

## Boundaries

- Non-goal: versions in the repository (E04, E05).
- The standard judges form, never whether what a pack says is true.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-2
- dream — docs/dreams/pyforge-knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E02`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Capability map, the row E02
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
