---
id: 1
type: story
title: "The catalog and the card pages are written the same twice"
parent: epic-pyforge-knowledge-packs-publish-the-catalog-cards-and-snapshots
covers: [KNWPCK-CAP-8, E08-L01, E08-L02, E08-L03]
invariants: [INV-10, INV-11, INV-15]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: ["70.1", "70.3"]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The catalog and the card pages are written the same twice

## Description

`pages` writes the catalog and a page for each card, sorted, with no date of generation and no draft, removes its own pages that nothing produces, and reports `page-stale` under `--check`.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. Two runs compare equal; a lock refresh changes no page; the catalog names each pack's tools, snapshots, the versions in each record and its known gaps, and says nothing on whether a pack is behind; a draft has no page and counts as no coverage; `--check` exits 1 with `page-stale` after a pack or the config changes, and writes nothing; without `pages-folder` it exits 2 with the design system's sentence; a generated file that nothing produces is removed and a hand-written one stays. A watch of the file system shows no write outside the pages folder; a `pages-folder` outside the root exits 2 with its sentence and nothing is written; under the sandbox `pages` reaches no network and starts no process; a missing page and a page nothing produces are each `page-stale`; each generated page has one heading of each level in order and a header row in every table.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-publish-the-catalog-cards-and-snapshots/epic-pyforge-knowledge-packs-publish-the-catalog-cards-and-snapshots.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E08`, lines 1, 2, 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions for later releases, `pyforge-knowledge-packs:AD-16`, `pyforge-knowledge-packs:AD-22`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md

## Notes

- Unknown: The operator, who approves the revisited Stories: has this release's plan been revisited against what the earlier releases taught, as the PRD's Scope asks before the first Story of a release?
