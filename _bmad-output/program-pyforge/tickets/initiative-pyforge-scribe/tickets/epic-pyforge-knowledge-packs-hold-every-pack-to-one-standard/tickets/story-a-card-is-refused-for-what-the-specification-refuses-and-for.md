---
id: 2
type: story
title: "A card is refused for what the specification refuses and for what a pack may not hold"
parent: epic-pyforge-knowledge-packs-hold-every-pack-to-one-standard
covers: [KNWPCK-CAP-2, E02-L01, E02-L08]
invariants: [INV-13, INV-16, INV-17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t4-harness-loading.md]
after: [1, "56.3"]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A card is refused for what the specification refuses and for what a pack may not hold

## Description

The card's rules: the Agent Skills specification's, no field outside it, no `allowed-tools`, no `scripts` folder, the product's limits of 400 characters of description and 150 lines, and no relative link that leaves the pack.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. One failing fixture for each rule of the specification that T4 lists exits 1 with `card-invalid`, and one passing card exits 0; `allowed-tools` and a field of one harness's own are each exit 1 with `field-not-allowed`; a `scripts` folder is exit 1 with `scripts-folder`; a description of 401 characters and a card of 151 lines are exit 1 with `card-over-limit`; a relative link that leaves the pack is exit 1 with `link-leaves-pack`, and a snapshot whose prose names a file of its repository exits 0; a fixture pack with a file at its root that would write a marker file if it were run or imported exits 0 and leaves no marker; the specification's reference validator, `skills-ref` 0.1.1 as a test dependency only, accepts every fixture that the standard accepts. Until Story 60.1 builds `check`, these tests call the library and assert the returned items and the exit that the one exit function in `cli` gives for them.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-hold-every-pack-to-one-standard/epic-pyforge-knowledge-packs-hold-every-pack-to-one-standard.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E02`, lines 1, 8
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-5`, `pyforge-knowledge-packs:AD-15`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
