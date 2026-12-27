---
id: 1
type: story
title: "The product's folder builds by itself and a job runs it on three systems"
parent: epic-pyforge-machine-setup-prove-the-layer-below
covers: [MCHSTP-CAP-1]
invariants: [INV-1, INV-15, INV-16]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: []
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", ".github/workflows/pyforge-machine-setup.yml", ".gitignore", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/marshal-policy.toml"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The product's folder builds by itself and a job runs it on three systems

## Description

The folder `src/domains/pyforge-machine-setup/` with its package, its own `pixi.toml` and `pixi.lock`, the licence, the security address and a command that answers `--version`. Its own workflow builds the package, installs it into a clean environment and runs four lanes on Linux, macOS and Windows: `test`, `test-contract`, `test-shells` and, on Linux only, the sandbox. Each holds one small test until a later Story fills it. Every test gets a home folder of its own. It holds no publishing step. The root's `.gitignore` gets an exception for the folder's lock.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` and the other three lanes exit 0 on each system that they are for, and `gh pr checks` lists their jobs as pass; a lane that collects no test fails; a planted test that writes into the real home, and one that opens a connection in the sandbox, fail; the same command exits 0 in a copy of the folder alone in an empty place; the command started in another folder looks for the lists from there; a module loaded from the source folder fails a test; an import of `pyforge` fails a scan; `git ls-files` names the folder's `pixi.lock`; `SECURITY.md` names GitHub's private reports and 14 days.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-prove-the-layer-below/epic-pyforge-machine-setup-prove-the-layer-below.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-1`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
