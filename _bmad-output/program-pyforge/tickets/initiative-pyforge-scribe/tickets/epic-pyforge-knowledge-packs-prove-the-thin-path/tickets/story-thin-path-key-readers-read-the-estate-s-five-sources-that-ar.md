---
id: 4
type: story
title: "Thin path: key readers read the estate's five sources that are no package lock"
parent: epic-pyforge-knowledge-packs-prove-the-thin-path
covers: [KNWPCK-CAP-4, E04-L06]
invariants: [INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t2-version-files.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t5-estate-prior-art.md]
after: [3]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Thin path: key readers read the estate's five sources that are no package lock

## Description

`toml-key`, `json-key`, `yaml-key` and `text-pattern`, with key paths that pick one row of a list and quote a key holding a dot, and the `version` and `requirement` values. The spine's Keys trial is run.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. Golden answers on the product's own fixtures for each of the five kinds of source, and for each of `toml-key`, `json-key`, `yaml-key` and `text-pattern`; a path that matches none or two is `path-not-found`; YAML scalars come back as written, so `3.10` stays `3.10`; a TOML float is `value-not-text`; a fixture value written `!!python/name:os.system "3.10"` is read as `3.10` and nothing is imported; a file over `max-read-bytes` is not read and is exit 2 with `file-too-large`. The Keys trial on the estate's five sources is run by hand and its result, with each command, its exit value and its output, is written in the folder's `gates/records/trial-keys.md`, with `commit`, `date`, `by` and `result` (`pass` or `fail`), and in the Story's result file; no test reads a file of this repository (INV-1). The trial passes when each of the five values read equals the text written in its file; a difference leaves the Story unfinished and goes to the operator. Until Story 60.1 builds `check`, these tests call the library and assert the returned items and the exit that the one exit function in `cli` gives for them. A file that is not UTF-8 is `file-unreadable`, for which the exit function gives 2.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-prove-the-thin-path/epic-pyforge-knowledge-packs-prove-the-thin-path.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E04`, lines 6
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-6`, `pyforge-knowledge-packs:AD-15`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
