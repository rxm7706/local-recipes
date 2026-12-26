---
id: 2
type: story
title: "A card is refused for what the specification refuses and for what a pack may not hold"
parent: epic-knowledge-packs-hold-every-pack-to-one-standard
covers: [KNWPCK-CAP-2, E02-L01, E02-L08]
invariants: [INV-13, INV-16, INV-17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t4-harness-loading.md]
after: [1]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A card is refused for what the specification refuses and for what a pack may not hold

## Description

The card's rules: the Agent Skills specification's, no field outside it, no `allowed-tools`, no `scripts` folder, the product's limits of 400 characters of description and 150 lines, and no relative link that leaves the pack.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. One failing fixture for each rule of the specification that T4 lists, and one passing card; `allowed-tools`, a field of one harness's own and a `scripts` folder are each refused; a description of 401 characters and a card of 151 lines are refused; a relative link that leaves the pack is refused, and a snapshot whose prose names a file of its repository is not; nothing found in a pack is executed or imported; the specification's reference validator accepts every fixture that the standard accepts.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-hold-every-pack-to-one-standard/epic-knowledge-packs-hold-every-pack-to-one-standard.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section `E02`, lines 1, 8
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions of the first release, `knowledge-packs:AD-5`, `knowledge-packs:AD-15`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md
