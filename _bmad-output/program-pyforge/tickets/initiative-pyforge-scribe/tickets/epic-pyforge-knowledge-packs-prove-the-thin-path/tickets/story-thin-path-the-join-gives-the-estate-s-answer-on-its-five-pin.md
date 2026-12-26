---
id: 5
type: story
title: "Thin path: the join gives the estate's answer on its five pins"
parent: epic-pyforge-knowledge-packs-prove-the-thin-path
covers: [KNWPCK-CAP-5, E05-L01, E05-L02]
invariants: [INV-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, .agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py]
after: [4]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Thin path: the join gives the estate's answer on its five pins

## Description

The join of records, pins and sightings in six steps, with the rules `equal` and `floor` and the version comparison, on values handed to it: no config file and no card is read yet. The spine's Join trial is run.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. On fixtures, a pin that is right exits 0, a moved one exits 1 with `pin-moved`, and a pin that names no environment for a package at two versions is `pin-ambiguous` and exits 2; golden comparison cases hold `1.0` equal to `1.0.0`, the bounds of `~=` and `==1.2.*`, the highest of several lower bounds and a pre-release; a pin in a record with no block is `pin-not-in-registry` and a block with no pin in the record is `pin-not-in-record`, each exit 1. The Join trial on the estate's five pins, green, then red after each is moved in a copy, a floor pin above its record, and `pin-ambiguous` for a pin that names no environment for the package that stands at two versions in the real lock, is run by hand and its result, with the script that was run, its exit value and its output, is written in the folder's `gates/records/trial-join.md`, with `commit`, `date`, `by` and `result` (`pass` or `fail`), and in the Story's result file; no test reads a file of this repository (INV-1). The trial passes when the join is green on the five pins as they stand, red after each is moved in a copy, and `pin-ambiguous` for that pin; anything else leaves the Story unfinished and goes to the operator. Until Story 60.1 builds `check`, these tests call the library and assert the returned items and the exit that the one exit function in `cli` gives for them.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-prove-the-thin-path/epic-pyforge-knowledge-packs-prove-the-thin-path.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E05`, lines 1, 2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-7`, `pyforge-knowledge-packs:AD-8`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
