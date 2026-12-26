---
type: epic
title: "Teach a harness to use the product (pyforge-knowledge-packs E07; KNWPCK-CAP-7)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-7]
invariants: [INV-13]
sources: [docs/dreams/pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md]
after: []
refined: true
risk: medium
---

# Teach a harness to use the product (pyforge-knowledge-packs E07; KNWPCK-CAP-7)

## Description

Release Keep. An agent in a harness finds the skill and uses the product's commands. It is the PRD's `E07`.

## Outcome

An agent in a harness finds the skill and uses the product's commands.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-13 — A pack is a skill: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-7: The product shall ship a skill that teaches an agent to lay, check and refresh packs. (E07)
- E07-L01 (PRD `E07` line 1): This epic shall meet line 1 of `E07` as the PRD states it. ← KNWPCK-CAP-7
- E07-L02 (PRD `E07` line 2): This epic shall meet line 2 of `E07` as the PRD states it. ← KNWPCK-CAP-7
- E07-L03 (PRD `E07` line 3): This epic shall meet line 3 of `E07` as the PRD states it. ← KNWPCK-CAP-7

## Done when

- the laid skill passes the specification's validator and the product's own rules for a card; and in a watched session on each of Claude Code, Cursor and Antigravity, each on the operator's ask, the harness lists the skill and a fixture pack (ruling 18). (PRD `E07`)

## Boundaries

- Non-goal: proving that the skill helps (E10).
- A session is started only on the operator's ask.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-7
- dream — docs/dreams/pyforge-knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E07`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Capability map, the row E07
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
