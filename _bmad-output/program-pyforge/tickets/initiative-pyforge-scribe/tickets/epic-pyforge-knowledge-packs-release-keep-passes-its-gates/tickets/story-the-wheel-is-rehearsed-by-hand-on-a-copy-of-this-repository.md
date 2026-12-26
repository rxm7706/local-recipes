---
id: 2
type: story
title: "The wheel is rehearsed by hand on a copy of this repository"
parent: epic-pyforge-knowledge-packs-release-keep-passes-its-gates
covers: [KNWPCK-CAP-1]
invariants: [INV-2]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t5-estate-prior-art.md]
after: [1]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: true
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The wheel is rehearsed by hand on a copy of this repository

## Description

The wheel, installed outside this repository's environment, runs `check` on a copy of this repository with a config and packs written by hand, and the version it reads for each of the estate's six kinds of source is compared by hand.

## Requirements

Verify: In a copy of this repository an agent session writes a config and one pack for each of the estate's six kinds of source, each with a held pin, the rule `equal` and a record that names a version the source does not hold: `pixi-lock` on `pixi.lock` for the package `conda-forge-pinning`; `toml-key` on `pixi.toml` at `feature.cfe-tasks.activation.env.CFE_CONDA_SMITHY_SPEC`, a requirement; `json-key` on `skills-lock.json` at `skills.bmad.ref`; `toml-key` on `docs/governance/bmad-module-set.toml` at `source[name=skf].ref`; `json-key` on `.claude/settings.json` at `extraKnownMarketplaces.egm.source.ref`; and `yaml-key` on `conda_build_config.yaml` at `python_min[0]`. Then `check` exits 1 and prints `pin-moved` for each of the six, with the version held and the place it was read. A signed record, the file `gates/records/rehearsal.md` in the folder, with `commit`, `date`, `by` and `result` in its frontmatter, where `by` names the operator, who read the six comparisons, signed and committed the record, holds the commit, the date, the config, the packs, each command and its output and the six comparisons: three against what the estate's one currency test reads, three against the files themselves. The rehearsal passes when all six agree; a difference leaves the Story unfinished and goes to the operator.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-release-keep-passes-its-gates/epic-pyforge-knowledge-packs-release-keep-passes-its-gates.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-6`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md

## Notes

- Unknown: The operator reads the six comparisons and signs the record.
