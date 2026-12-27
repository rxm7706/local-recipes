---
id: 3
type: story
title: "Trial Shells: the guide's lines give each start the same programs"
parent: epic-pyforge-machine-setup-prove-the-layer-below
covers: [MCHSTP-CAP-4]
invariants: []
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t7-trials.md]
after: [1]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", ".github/workflows/pyforge-machine-setup.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Trial Shells: the guide's lines give each start the same programs

## Description

The lines of `docs/how-to/set-up-macos-windows-or-linux.md` are written into trial homes on the three systems, and each start of a shell that the spine lists is run from an emptied environment. On Windows the forms of a terminal profile that start pixi's bash, or `cmd` when that is missing or broken, are tried, and one is chosen. The marker that each installed harness gives a child process is looked for.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The job ends at 0 only when each start of bash names pixi's four programs, with pixi's bash missing and broken each start still ends at 0 with the system's shell, on Windows by the profile's own command, and the same starts before the lines are written fail. `gates/records/trial-shells.toml` holds each start's result, the profile's form, and each harness marker that was found, or that none was.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-prove-the-layer-below/epic-pyforge-machine-setup-prove-the-layer-below.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-9`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- trials — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/research/t7-trials.md

## Notes

- Unknown: Only if a start fails: the operator says which starts may be left out.
