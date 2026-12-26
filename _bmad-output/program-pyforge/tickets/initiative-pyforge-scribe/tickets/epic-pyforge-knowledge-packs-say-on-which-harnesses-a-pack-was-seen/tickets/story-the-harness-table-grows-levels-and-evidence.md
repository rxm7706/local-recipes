---
id: 1
type: story
title: "The harness table grows levels and evidence"
parent: epic-pyforge-knowledge-packs-say-on-which-harnesses-a-pack-was-seen
covers: [KNWPCK-CAP-12, E12-L01, E12-L02, E12-L03]
invariants: []
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t4-harness-loading.md]
after: ["62.3", "65.4"]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The harness table grows levels and evidence

## Description

Documented, seen and measured, each row with its evidence file, a row read more than 90 days ago marked as old, `page harnesses` printing the table as one page, and the table still the source of the folder `init` proposes. The evidence file's form is in `contracts/`.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. A row with no evidence file stands at documented; an evidence file that does not parse stops the build, which names that file; a row is not old at 90 days and is old at 91; `init` proposes from the same table; Claude Code, Cursor and Antigravity hold the records of seen, and Copilot and Devin stand as documented; a test fails when a page of the product claims a level above the table's. An evidence file of level `measured` with its `proofs` rows reads measured, and one without them stops the build, which names that file. `page harnesses` prints the table, one row for each harness with its level.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-say-on-which-harnesses-a-pack-was-seen/epic-pyforge-knowledge-packs-say-on-which-harnesses-a-pack-was-seen.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E12`, lines 1, 2, 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-11`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions for later releases, `pyforge-knowledge-packs:AD-18`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
