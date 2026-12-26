---
id: 1
type: story
title: "The product's folder builds by itself and its tests run from the installed package"
parent: epic-knowledge-packs-install-and-prepare-a-repository
covers: [KNWPCK-CAP-1, E01-L06]
invariants: [INV-1, INV-2, INV-5, INV-6]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md]
after: []
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The product's folder builds by itself and its tests run from the installed package

## Description

The folder `src/domains/pyforge-knowledge-packs/` holds its own manifest, lock, licence and lanes. The built wheel installs into a clean environment and answers `--version`. The sandbox tool for the offline gate is named.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The folder copied alone to an empty place builds; the wheel installs clean; `--version` prints the release and the contract and schema numbers; a lane fails when a module was loaded from the source folder; the wheel holds no file from outside the folder and no import of the estate's `pyforge` namespace (the thin path's Alone trial).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-install-and-prepare-a-repository/epic-knowledge-packs-install-and-prepare-a-repository.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section `E01`, lines 6
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions, `knowledge-packs:AD-1`, `knowledge-packs:AD-2`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md

## Notes

- The manifest is `pyproject.toml` with the pixi tables; confirm pixi reads it, else a `pixi.toml` beside it (spine, knowledge-packs:AD-1).
- Name the sandbox tool for the gate and what stands in for it on macOS and Windows.
