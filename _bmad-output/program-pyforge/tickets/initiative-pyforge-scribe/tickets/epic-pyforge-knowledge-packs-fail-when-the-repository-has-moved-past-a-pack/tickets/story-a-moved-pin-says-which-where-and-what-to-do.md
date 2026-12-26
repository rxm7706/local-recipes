---
id: 2
type: story
title: "A moved pin says which, where and what to do"
parent: epic-pyforge-knowledge-packs-fail-when-the-repository-has-moved-past-a-pack
covers: [KNWPCK-CAP-5, E05-L01]
invariants: [INV-8]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: [1]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A moved pin says which, where and what to do

## Description

The finding of a moved pin: its seven parts, its next step, the repository's own refresh page where the config names one, and the last lines.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. One fixture for each reader kind exits 1 with `pin-moved` and all seven parts; the message names `refresh-page` where it is set and `page refresh` where it is not; each of the design system's forms of the last line, but the one for an accepted gap, is compared as a whole line with its exit code; one fixture for each row of the test design's table of green runs, but the row of an accepted gap, compares the whole last line.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-fail-when-the-repository-has-moved-past-a-pack/epic-pyforge-knowledge-packs-fail-when-the-repository-has-moved-past-a-pack.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E05`, lines 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-8`, `pyforge-knowledge-packs:AD-12`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
