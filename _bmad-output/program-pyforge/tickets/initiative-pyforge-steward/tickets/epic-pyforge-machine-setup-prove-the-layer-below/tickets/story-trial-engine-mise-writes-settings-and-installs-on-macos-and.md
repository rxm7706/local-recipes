---
id: 2
type: story
title: "Trial Engine: mise writes settings and installs on macOS and Windows"
parent: epic-pyforge-machine-setup-prove-the-layer-below
covers: [MCHSTP-CAP-3]
invariants: [INV-2]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t7-trials.md]
after: [1]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", ".github/workflows/pyforge-machine-setup.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Trial Engine: mise writes settings and installs on macOS and Windows

## Description

On `ubuntu-latest`, `macos-latest` and `windows-latest`, the locked `mise` from conda-forge writes a line at the top of a file, lines at its end, a key into JSON with comments and keys into `.gitconfig`, in a trial home, twice. It installs one package each from `apt`, `brew` and `winget`. `pixi global install` adds a program beside one that the home already has.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The job ends at 0 on each system only when each written file has the expected bytes, the second run changes none, a setting planted in the person's own `mise` file and in a file of a parent folder plays no part, a `cask` row is judged with a network and not without, only the listed commands are on the path, the package's command starts, and the program that was there before still starts; it ends at 1 with one expected byte changed. `gates/records/trial-engine.toml` holds the versions, the commit, each row's result and, for a row that failed, the operator's answer to the spine's question.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-prove-the-layer-below/epic-pyforge-machine-setup-prove-the-layer-below.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-3`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- trials — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t7-trials.md

## Notes

- Unknown: Only if a row fails: the operator answers the spine's question for this trial.
