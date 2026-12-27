---
type: epic
title: "Say which tools have no pack (pyforge-knowledge-packs E09; KNWPCK-CAP-9)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-9]
invariants: [INV-2, INV-6, INV-15]
sources: [docs/dreams/pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md]
after: []
refined: true
risk: medium
---

# Say which tools have no pack (pyforge-knowledge-packs E09; KNWPCK-CAP-9)

## Description

Release Show. An owner sees which tools have a pack, which have none and which are wanted next. It is the PRD's `E09`.

## Outcome

An owner sees which tools have a pack, which have none and which are wanted next.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-2 — Installed, never copied: This epic shall keep the rule as the PRD states it.
- INV-6 — Released from its folder: This epic shall keep the rule as the PRD states it.
- INV-15 — A draft is called a draft: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-9: The product shall list each tool that a repository uses beside the pack that covers it, or none. (E09)
- E09-L01 (PRD `E09` line 1): This epic shall meet line 1 of `E09` as the PRD states it. ← KNWPCK-CAP-9
- E09-L02 (PRD `E09` line 2): This epic shall meet line 2 of `E09` as the PRD states it. ← KNWPCK-CAP-9
- E09-L03 (PRD `E09` line 3): This epic shall meet line 3 of `E09` as the PRD states it. ← KNWPCK-CAP-9
- E09-L04 (PRD `E09` line 4): This epic shall meet line 4 of `E09` as the PRD states it. ← KNWPCK-CAP-9

## Done when

- on a fixture repository the catalog lists every direct dependency of its manifest, each with a pack or none. (PRD `E09`)

## Boundaries

- Non-goal: writing a wanted row.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-9
- dream — docs/dreams/pyforge-knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E09`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Capability map, the row E09
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
