---
type: epic
title: "Release Keep passes its gates and is published (knowledge-packs Keep; KNWPCK-CAP-1, KNWPCK-CAP-7)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-1, KNWPCK-CAP-7]
invariants: [INV-1, INV-2, INV-4, INV-6, INV-9]
sources: [docs/dreams/knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md]
after: []
refined: true
risk: high
---

# Release Keep passes its gates and is published (knowledge-packs Keep; KNWPCK-CAP-1, KNWPCK-CAP-7)

## Description

Release Keep. Release Keep is shown to meet its lines and is published from the folder. The PRD has no epic for it: it is built from the spine and the test design.

## Outcome

Release Keep is shown to meet its lines and is published from the folder.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — Stands alone: This epic shall keep the rule as the PRD states it.
- INV-2 — Installed, never copied: This epic shall keep the rule as the PRD states it.
- INV-4 — No usage data: This epic shall keep the rule as the PRD states it.
- INV-6 — Released from its folder: This epic shall keep the rule as the PRD states it.
- INV-9 — Offline: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-1: WHEN a repository runs the product's first command, the product shall write a config and, for a named tool, a draft pack. (E01)
- KNWPCK-CAP-7: The product shall ship a skill that teaches an agent to lay, check and refresh packs. (E07)

## Done when

- The gates of the test design pass on the folder, the rehearsal and the watched sessions have their records, and the package installs from PyPI.

## Boundaries

- Non-goal: a new behaviour of the product.
- Publishing is the operator's act.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-1
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-7
- dream — docs/dreams/knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Structural seed and operations
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md
