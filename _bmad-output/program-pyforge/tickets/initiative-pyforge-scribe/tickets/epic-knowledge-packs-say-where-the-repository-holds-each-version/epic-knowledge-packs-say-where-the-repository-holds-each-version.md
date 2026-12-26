---
type: epic
title: "Say where the repository holds each version (knowledge-packs E04; KNWPCK-CAP-4)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-4]
invariants: [INV-9, INV-12, INV-18]
sources: [docs/dreams/knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md]
after: []
refined: true
risk: high
---

# Say where the repository holds each version (knowledge-packs E04; KNWPCK-CAP-4)

## Description

Release Keep. For any pin, the product says which versions the repository holds and where, or that it cannot read them. It is the PRD's `E04`.

## Outcome

For any pin, the product says which versions the repository holds and where, or that it cannot read them.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-9 — Offline: This epic shall keep the rule as the PRD states it.
- INV-12 — Where, never what: This epic shall keep the rule as the PRD states it.
- INV-18 — The contract has a number: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-4: The product shall read where a repository holds each version, from lock files, manifests and keyed files. (E04)
- E04-L01 (PRD `E04` line 1): This epic shall meet line 1 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E04-L02 (PRD `E04` line 2): This epic shall meet line 2 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E04-L03 (PRD `E04` line 3): This epic shall meet line 3 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E04-L04 (PRD `E04` line 4): This epic shall meet line 4 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E04-L05 (PRD `E04` line 5): This epic shall meet line 5 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E04-L06 (PRD `E04` line 6): This epic shall meet line 6 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E04-L07 (PRD `E04` line 7): This epic shall meet line 7 of `E04` as the PRD states it. ← KNWPCK-CAP-4

## Done when

- For each named reader a fixture file gives the reader's whole answer, and each of the estate's six kinds of source is read by a reader that does not know the estate (PRD `E04`).

## Boundaries

- Non-goal: judging versions against records (E05).
- No reader runs a program or opens the network.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-4
- dream — docs/dreams/knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section `E04`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Capability map, the row E04
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md
