---
type: epic
title: "Say where the repository holds each version (pyforge-knowledge-packs E04; KNWPCK-CAP-4)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-4]
invariants: [INV-9]
sources: [docs/dreams/pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md]
after: []
refined: true
risk: high
---

# Say where the repository holds each version (pyforge-knowledge-packs E04; KNWPCK-CAP-4)

## Description

Release Keep. For any pin, the product says which versions the repository holds and where, or that it cannot read them. It is the PRD's `E04`.

## Outcome

For any pin, the product says which versions the repository holds and where, or that it cannot read them.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-9 — Offline: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-4: The product shall read where a repository holds each version, from lock files, manifests and keyed files. (E04)
- E04-L02 (PRD `E04` line 2): This epic shall meet line 2 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E04-L05 (PRD `E04` line 5): This epic shall meet line 5 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E04-L06 (PRD `E04` line 6): This epic shall meet line 6 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E04-L07 (PRD `E04` line 7): This epic shall meet line 7 of `E04` as the PRD states it. ← KNWPCK-CAP-4

## Done when

- for each named reader, a fixture file gives the reader's whole answer, every version with its place; and a fixture of each of the estate's six kinds of source is read by a reader that does not know the estate. (PRD `E04`)

## Boundaries

- Non-goal: judging versions against records (E05).
- No reader runs a program or opens the network.
- The first lock readers and the key readers are built in Epic 69.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-4
- dream — docs/dreams/pyforge-knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E04`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Capability map, the row E04
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
