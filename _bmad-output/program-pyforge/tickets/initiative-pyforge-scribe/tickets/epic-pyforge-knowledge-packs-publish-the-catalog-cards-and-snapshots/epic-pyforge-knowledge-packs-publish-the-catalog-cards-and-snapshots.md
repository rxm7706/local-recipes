---
type: epic
title: "Publish the catalog, each card and each snapshot as pages (pyforge-knowledge-packs E08; KNWPCK-CAP-8)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-8]
invariants: [INV-10, INV-11, INV-15]
sources: [docs/dreams/pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md]
after: []
refined: true
risk: medium
---

# Publish the catalog, each card and each snapshot as pages (pyforge-knowledge-packs E08; KNWPCK-CAP-8)

## Description

Release Show. A person reads what the repository's packs hold on any site that renders Markdown. It is the PRD's `E08`.

## Outcome

A person reads what the repository's packs hold on any site that renders Markdown.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-10 — Writes are named: This epic shall keep the rule as the PRD states it.
- INV-11 — The same pages from the same input: This epic shall keep the rule as the PRD states it.
- INV-15 — A draft is called a draft: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-8: WHEN a person asks for pages, the product shall write a catalog, a page for each card and a page for each snapshot. (E08)
- E08-L01 (PRD `E08` line 1): This epic shall meet line 1 of `E08` as the PRD states it. ← KNWPCK-CAP-8
- E08-L02 (PRD `E08` line 2): This epic shall meet line 2 of `E08` as the PRD states it. ← KNWPCK-CAP-8
- E08-L03 (PRD `E08` line 3): This epic shall meet line 3 of `E08` as the PRD states it. ← KNWPCK-CAP-8
- E08-L04 (PRD `E08` line 4): This epic shall meet line 4 of `E08` as the PRD states it. ← KNWPCK-CAP-8

## Done when

- `--check` exits 0 on a fixture tree, and 1 after the registry or a pack changes, and writes nothing. (PRD `E08`)

## Boundaries

- Non-goal: a documentation site; pages are Markdown.
- Whether a pack is behind is the check's to say, not a page's.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-8
- dream — docs/dreams/pyforge-knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E08`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Capability map, the row E08
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
