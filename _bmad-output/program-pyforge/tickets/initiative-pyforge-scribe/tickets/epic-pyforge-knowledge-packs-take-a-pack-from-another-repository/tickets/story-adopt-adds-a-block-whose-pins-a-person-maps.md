---
id: 1
type: story
title: "`adopt` adds a block whose pins a person maps"
parent: epic-pyforge-knowledge-packs-take-a-pack-from-another-repository
covers: [KNWPCK-CAP-13, E13-L01, E13-L02, E13-L03]
invariants: [INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: ["66.1", "67.2"]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# `adopt` adds a block whose pins a person maps

## Description

A marked pack already in the skills root gets a block with its origin and one pin for each pin its records name, with no reader until a person fills it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `check` exits 1 with `pin-unmapped` for each unmapped pin until a person fills it or sets `held = false`; a card that does not parse, an unlisted contract number or a block of that name exits 2 with its sentence and writes nothing; the given origin is recorded; nothing is downloaded and the only writes are the block and the link entries. Each refusal of the design system's table for `adopt` exits 2 with its sentence and writes nothing: no config, no `--origin`, no folder or no pack mark, a card or record that does not parse, an unread contract number and a block of that name.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-take-a-pack-from-another-repository/epic-pyforge-knowledge-packs-take-a-pack-from-another-repository.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E13`, lines 1, 2, 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions for later releases, `pyforge-knowledge-packs:AD-21`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md

## Notes

- Unknown: The operator, who approves the revisited Stories: has this release's plan been revisited against what the earlier releases taught, as the PRD's Scope asks before the first Story of a release?
