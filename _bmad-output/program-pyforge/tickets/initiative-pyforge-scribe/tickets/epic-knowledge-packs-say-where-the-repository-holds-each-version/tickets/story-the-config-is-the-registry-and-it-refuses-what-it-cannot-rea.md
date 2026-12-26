---
id: 3
type: story
title: "The config is the registry, and it refuses what it cannot read"
parent: epic-knowledge-packs-say-where-the-repository-holds-each-version
covers: [KNWPCK-CAP-4]
invariants: [INV-12, INV-18]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md]
after: [56.2, 57.1]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The config is the registry, and it refuses what it cannot read

## Description

The config's schema 1 with its keys, the blocks of packs, snapshots, pins, known gaps and wanted tools, appended as text and parsed before write.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. Every key of the table is read; an unknown key, a missing required key and two packs of one name are `config-invalid`; an unknown schema names the page on how to move; a config with comments and another table order survives an added block.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-say-where-the-repository-holds-each-version/epic-knowledge-packs-say-where-the-repository-holds-each-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section `E04`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions, `knowledge-packs:AD-4`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md
