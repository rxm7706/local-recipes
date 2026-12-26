---
type: epic
title: "Prove the thin path (pyforge-knowledge-packs Keep; KNWPCK-CAP-1, KNWPCK-CAP-2, KNWPCK-CAP-4, KNWPCK-CAP-5)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-1, KNWPCK-CAP-2, KNWPCK-CAP-4, KNWPCK-CAP-5]
invariants: [INV-1, INV-2, INV-5, INV-6, INV-7, INV-9, INV-12]
sources: [docs/dreams/pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md]
after: []
refined: true
risk: high
---

# Prove the thin path (pyforge-knowledge-packs Keep; KNWPCK-CAP-1, KNWPCK-CAP-2, KNWPCK-CAP-4, KNWPCK-CAP-5)

## Description

Release Keep. Before any other work of release Keep, four trials on fixtures and on this repository's own files say whether the product's base holds (spine, *What must be proved first*). The PRD has no epic for it: it is built from the spine and the test design.

## Outcome

Before any other work of release Keep, four trials on fixtures and on this repository's own files say whether the product's base holds (spine, *What must be proved first*).

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — Stands alone: This epic shall keep the rule as the PRD states it.
- INV-2 — Installed, never copied: This epic shall keep the rule as the PRD states it.
- INV-5 — Licence: This epic shall keep the rule as the PRD states it.
- INV-6 — Released from its folder: This epic shall keep the rule as the PRD states it.
- INV-7 — Three answers: This epic shall keep the rule as the PRD states it.
- INV-9 — Offline: This epic shall keep the rule as the PRD states it.
- INV-12 — Where, never what: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-1: WHEN a repository runs the product's first command, the product shall write a config and, for a named tool, a draft pack. (E01)
- KNWPCK-CAP-2: The product shall hold every pack to one standard and name each rule that a pack breaks. (E02)
- KNWPCK-CAP-4: The product shall read where a repository holds each version, from lock files, manifests and keyed files. (E04)
- KNWPCK-CAP-5: IF a repository has moved past a pack's recorded version, THEN the product shall fail its check and name the next step. (E05)
- E01-L06 (PRD `E01` line 6): This epic shall meet line 6 of `E01` as the PRD states it. ← KNWPCK-CAP-1
- E04-L01 (PRD `E04` line 1): This epic shall meet line 1 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E04-L03 (PRD `E04` line 3): This epic shall meet line 3 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E04-L04 (PRD `E04` line 4): This epic shall meet line 4 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E04-L06 (PRD `E04` line 6): This epic shall meet line 6 of `E04` as the PRD states it. ← KNWPCK-CAP-4
- E05-L01 (PRD `E05` line 1): This epic shall meet line 1 of `E05` as the PRD states it. ← KNWPCK-CAP-5
- E05-L02 (PRD `E05` line 2): This epic shall meet line 2 of `E05` as the PRD states it. ← KNWPCK-CAP-5

## Done when

- Each of the four trials, Readers, Keys, Join and Alone, has a written result, and a trial that fails has gone to the operator with the question the spine names.

## Boundaries

- Non-goal: a command a person uses day to day; `check` is Epic 60's.
- A trial reads this repository's files by hand; no test of the product does (INV-1).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-1
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-2
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-4
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-5
- dream — docs/dreams/pyforge-knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Structural seed and operations
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
