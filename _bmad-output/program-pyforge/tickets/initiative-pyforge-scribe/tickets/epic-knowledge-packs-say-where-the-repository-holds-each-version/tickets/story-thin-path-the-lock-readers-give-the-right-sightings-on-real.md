---
id: 1
type: story
title: "Thin path: the lock readers give the right sightings on real locks"
parent: epic-knowledge-packs-say-where-the-repository-holds-each-version
covers: [KNWPCK-CAP-4, E04-L01, E04-L03, E04-L04]
invariants: [INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md]
after: [57.1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Thin path: the lock readers give the right sightings on real locks

## Description

`pixi-lock`, `uv-lock` and `package-lock` on this repository's lock, on a `uv.lock` made for a fixture project and on `docs-site/package-lock.json`, with their places; unknown format versions refused. The result is written down; a reader that fails goes to the operator.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. Golden answers per format version; a fixture one version ahead is `format-unknown`; a package at two versions comes back twice; a `conda_source` entry has no version; a scoped package keeps its scope.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-say-where-the-repository-holds-each-version/epic-knowledge-packs-say-where-the-repository-holds-each-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section `E04`, lines 1, 3, 4
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions, `knowledge-packs:AD-6`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md

## Notes

- The thin path comes before the rest of Keep (spine, What must be proved first).
