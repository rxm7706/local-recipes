---
id: 3
type: story
title: "Records, pins, snapshots, pack.toml and marks are judged"
parent: epic-knowledge-packs-hold-every-pack-to-one-standard
covers: [KNWPCK-CAP-2, E02-L04, E02-L06, E02-L07]
invariants: []
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md]
after: [2, "56.1"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Records, pins, snapshots, pack.toml and marks are judged

## Description

`pack.toml` is judged for its upstream sources, packages and tools. A record reads with quoted versions; a pack that is no draft names at least one pin in each record and holds at least one the repository holds; a lone snapshot under the limit joins a family pack; the eight marks and the retired ones.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. Fixtures with an empty record, an unquoted version and every pin marked `held = false` fail; a lone snapshot of 299 lines fails and one of 300 passes; a bracket that is no mark by AD-10's rule is not counted as one; a retired mark fails in a rewrite and passes in an addendum. A file in `references/` other than `questions.md` with no record is `record-invalid`; a `pack.toml` with each `[[upstream]]` kind and its fields passes, and an unknown kind, an unknown `compare`, a missing field and a pattern without exactly one group are each `pack-toml-invalid`.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-hold-every-pack-to-one-standard/epic-knowledge-packs-hold-every-pack-to-one-standard.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section `E02`, lines 4, 6, 7
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions of the first release, `knowledge-packs:AD-5`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md
