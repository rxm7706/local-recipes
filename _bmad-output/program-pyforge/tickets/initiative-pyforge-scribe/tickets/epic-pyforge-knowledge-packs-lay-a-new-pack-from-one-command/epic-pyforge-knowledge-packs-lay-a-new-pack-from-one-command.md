---
type: epic
title: "Lay a new pack from one command (pyforge-knowledge-packs E03; KNWPCK-CAP-3)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-3]
invariants: [INV-10, INV-15]
sources: [docs/dreams/pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md]
after: []
refined: true
risk: medium
---

# Lay a new pack from one command (pyforge-knowledge-packs E03; KNWPCK-CAP-3)

## Description

Release Keep. A person names a tool and has a draft that the standard accepts and that says what it still needs. It is the PRD's `E03`.

## Outcome

A person names a tool and has a draft that the standard accepts and that says what it still needs.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-10 — Writes are named: This epic shall keep the rule as the PRD states it.
- INV-15 — A draft is called a draft: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-3: WHEN a person names a tool, the product shall lay a draft pack that the standard accepts. (E03)
- E03-L01 (PRD `E03` line 1): This epic shall meet line 1 of `E03` as the PRD states it. ← KNWPCK-CAP-3
- E03-L02 (PRD `E03` line 2): This epic shall meet line 2 of `E03` as the PRD states it. ← KNWPCK-CAP-3
- E03-L03 (PRD `E03` line 3): This epic shall meet line 3 of `E03` as the PRD states it. ← KNWPCK-CAP-3
- E03-L04 (PRD `E03` line 4): This epic shall meet line 4 of `E03` as the PRD states it. ← KNWPCK-CAP-3

## Done when

- on a fixture repository the command lays a pack on which the standard passes as a draft. (PRD `E03`)

## Boundaries

- Non-goal: writing what a pack says; no model is called.
- A command never overwrites a pack.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-3
- dream — docs/dreams/pyforge-knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E03`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Capability map, the row E03
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
