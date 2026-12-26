---
id: 1
type: story
title: "The product's folder builds by itself and its tests run from the installed package"
parent: epic-knowledge-packs-prove-the-thin-path
covers: [KNWPCK-CAP-1, E01-L06]
invariants: [INV-1, INV-2, INV-5, INV-6]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md]
after: []
refined: false
hitl: true
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The product's folder builds by itself and its tests run from the installed package

## Description

The folder `src/domains/pyforge-knowledge-packs/` holds its own manifest, lock, Apache-2.0 licence, `README.md` and lanes. The wheel installs into a clean environment and answers `--version`. The lanes test the installed package and never the source folder. The sandbox tool for the offline gate is named, and the spine's Alone trial is run.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The folder copied alone to an empty place builds and the wheel installs clean; `--version` and `python -m pyforge_knowledge_packs --version` print the release, the contract versions and the config schema; the built metadata names exactly PyYAML and `packaging` and requires Python 3.11 or later; a lane fails when a module of the product was loaded from the source folder; a scan of the wheel finds no file from outside the folder, no import of the estate's `pyforge` namespace and no file under a licence other than Apache-2.0; the import-contract test fails when a module other than `proof` or `watch` imports a module that `knowledge-packs:AD-3` lists, and is shown failing with such an import; a workflow builds, installs and makes one symbolic link on Linux, macOS and Windows runners, and the result file records each system's answer with the run's address.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-prove-the-thin-path/epic-knowledge-packs-prove-the-thin-path.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section `E01`, lines 6
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions of the first release, `knowledge-packs:AD-1`, `knowledge-packs:AD-2`, `knowledge-packs:AD-3`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md

## Notes

- The manifest is `pyproject.toml` with the pixi tables; confirm pixi reads it, else a `pixi.toml` beside it (`knowledge-packs:AD-1`).
- Name the sandbox tool for the gate and what stands in for it on macOS and Windows.
- Unknown: Is the folder's lock a pixi lock, and may the product depend on PyYAML and `packaging` and on nothing else (spine, Open questions, both due before the first code)?
