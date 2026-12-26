---
id: 3
type: story
title: "Thin path: the lock readers give the right sightings on real locks"
parent: epic-pyforge-knowledge-packs-prove-the-thin-path
covers: [KNWPCK-CAP-4, E04-L01, E04-L03, E04-L04]
invariants: [INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t2-version-files.md]
after: [2]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Thin path: the lock readers give the right sightings on real locks

## Description

`pixi-lock`, `uv-lock` and `package-lock` give every version with its places, with the sighting's schema in `contracts/`, and refuse a format version they do not know. The spine's Readers trial is run.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. Golden answers on the product's own fixtures for each format version a reader accepts; a fixture one format version ahead is `format-unknown`, for which the exit function gives 2; a package at two versions comes back twice; a `conda_source` entry has no version; a scoped package keeps its scope. The Readers trial on this repository's `pixi.lock` and `docs-site/package-lock.json`, and on a `uv.lock` that uv made for a fixture project, is run by hand and its result, with each command, its exit value and its output, is written in the folder's `gates/records/trial-readers.md`, with `commit`, `date`, `by` and `result` (`pass` or `fail`), and in the Story's result file; no test reads a file of this repository (INV-1); the trial passes when every sighting a reader gives stands in its file and, for each package a reader gives, every version the file holds for it is given; anything else leaves the Story unfinished and goes to the operator, as the spine says. A file that is not UTF-8 is `file-unreadable`, for which the exit function gives 2.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-prove-the-thin-path/epic-pyforge-knowledge-packs-prove-the-thin-path.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E04`, lines 1, 3, 4
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-6`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
