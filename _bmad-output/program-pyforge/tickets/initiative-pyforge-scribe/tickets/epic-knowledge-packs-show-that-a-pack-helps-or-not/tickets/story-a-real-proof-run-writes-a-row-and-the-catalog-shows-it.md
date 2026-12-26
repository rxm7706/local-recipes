---
id: 3
type: story
title: "A real proof run writes a row and the catalog shows it"
parent: epic-knowledge-packs-show-that-a-pack-helps-or-not
covers: [KNWPCK-CAP-10]
invariants: [INV-3]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md]
after: [2, 63.1]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A real proof run writes a row and the catalog shows it

## Description

One run on one harness on the operator's ask; the catalog shows each pack's last proof.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. A row in the repository's file with its fields; the catalog shows it; `--check` exits 1 after a row changes.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-show-that-a-pack-helps-or-not/epic-knowledge-packs-show-that-a-pack-helps-or-not.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section `E10`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions, `knowledge-packs:AD-16`, `knowledge-packs:AD-19`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md

## Notes

- Unknown: The operator asks for the run and names the harness.
