---
id: 4
type: story
title: "A release is published from the folder to PyPI and to GitHub"
parent: epic-knowledge-packs-install-and-prepare-a-repository
covers: [KNWPCK-CAP-1]
invariants: [INV-2, INV-6]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md]
after: [1]
refined: false
hitl: true
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A release is published from the folder to PyPI and to GitHub

## Description

One workflow builds from the folder on the product's exact tag patterns, checks the tag against the version, installs the wheel clean, runs the lanes and publishes with attestations; the GitHub release is not marked latest.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The workflow starts on the two tag patterns and on no other tag of a table; it fails when tag and version differ; a dry run builds the two files and lists the sdist's contents. The first publication is the operator's act.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-install-and-prepare-a-repository/epic-knowledge-packs-install-and-prepare-a-repository.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section `E01`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions, `knowledge-packs:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md

## Notes

- conda-forge is not part of this Story; it comes on the operator's ask.
- Unknown: The operator registers the PyPI project and its publisher environment, and clears the name (PRD decision table).
