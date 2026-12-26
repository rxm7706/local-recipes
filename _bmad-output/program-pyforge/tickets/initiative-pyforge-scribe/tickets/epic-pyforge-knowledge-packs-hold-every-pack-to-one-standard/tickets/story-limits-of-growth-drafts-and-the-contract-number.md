---
id: 5
type: story
title: "Limits of growth, drafts and the contract number"
parent: epic-pyforge-knowledge-packs-hold-every-pack-to-one-standard
covers: [KNWPCK-CAP-2, E02-L05, E02-L09, E02-L10]
invariants: [INV-15, INV-18]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: [4, "56.1"]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Limits of growth, drafts and the contract number

## Description

The limit on packs and its family-pack message, the repository's own numbers printed as in force, a draft's exemptions and its list of what it lacks, and the refusal of a contract number the release does not read. The pack's schema is in `contracts/`.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. A fixture at the limit exits 0 and one over is exit 1 with `too-many-packs`, with the default and with a set number; the note `limits-in-force` prints the numbers; a draft exits 0 with its `draft-lacks` notes and is exit 1 with that rule's code for another broken rule; an unlisted contract is exit 2 with `contract-unknown` and names `page move`; a skill without the contract key is no pack to the standard. Until Story 60.1 builds `check`, these tests call the library and assert the returned items and the exit that the one exit function in `cli` gives for them.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-hold-every-pack-to-one-standard/epic-pyforge-knowledge-packs-hold-every-pack-to-one-standard.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E02`, lines 5, 9, 10
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-5`, `pyforge-knowledge-packs:AD-8`, `pyforge-knowledge-packs:AD-12`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
