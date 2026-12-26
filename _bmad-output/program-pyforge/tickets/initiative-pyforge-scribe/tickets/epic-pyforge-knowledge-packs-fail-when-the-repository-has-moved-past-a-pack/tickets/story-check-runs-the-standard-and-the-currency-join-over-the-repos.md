---
id: 1
type: story
title: "`check` runs the standard and the currency join over the repository"
parent: epic-pyforge-knowledge-packs-fail-when-the-repository-has-moved-past-a-pack
covers: [KNWPCK-CAP-5, E05-L01]
invariants: [INV-7, INV-10, INV-15]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: ["57.5", "59.2", "56.3"]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# `check` runs the standard and the currency join over the repository

## Description

`check` reads the config, every pack with its records and the readers, runs the standard and the join, takes `--only standard` or `--only currency`, and reports each missing, broken or stale entry of the link folders.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. On a fixture repository `check` exits 0, then 1 with `pin-moved` after a locked version moves, and 2 with `config-invalid` on a config that cannot be read; `--only standard` exits 0 on a fixture whose lock cannot be read and `--only currency` exits 0 on one whose card breaks a rule; a missing entry is `link-missing`, a link that points elsewhere is `link-broken` and an old copy is `copy-stale`; a draft is listed as a draft and none of its pins is judged; a watch of the file system shows no write; a link folder that resolves to the skills root gives no item, and `check` on that fixture exits 0. One fixture each, with its exact exit and code, raises `pack-folder-missing`, `pack-not-marked`, `pack-not-in-registry`, `snapshot-missing`, `snapshot-not-in-registry` (a file with a record and one without), `pin-not-held`, `no-packs` and `config-missing`; the text and the JSON of one run hold the same items in the same order. `--help` lists the commands built so far, in the design system's order, and ends with the three exit codes and what each means.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-fail-when-the-repository-has-moved-past-a-pack/epic-pyforge-knowledge-packs-fail-when-the-repository-has-moved-past-a-pack.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E05`, lines 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-7`, `pyforge-knowledge-packs:AD-8`, `pyforge-knowledge-packs:AD-9`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
