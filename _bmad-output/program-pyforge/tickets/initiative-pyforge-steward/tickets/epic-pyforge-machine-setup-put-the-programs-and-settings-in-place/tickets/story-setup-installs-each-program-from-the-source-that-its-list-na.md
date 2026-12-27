---
id: 2
type: story
title: "Setup installs each program from the source that its list names"
parent: epic-pyforge-machine-setup-put-the-programs-and-settings-in-place
covers: [MCHSTP-CAP-3, E03-L03, E03-L06]
invariants: [INV-2, INV-14]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: [1, "213.4"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Setup installs each program from the source that its list names

## Description

Programs from conda-forge go to `pixi global install`, one environment for each, and the others to `mise`. A name that another environment already exposes is refused before the first install.

## Requirements

- E03-L03: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-3
- E03-L06: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-3

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The contract lane, `pixi run --manifest-path src/domains/pyforge-machine-setup/pixi.toml test-contract`, exits 0 on each system: one listed program from conda-forge and one from the system's installer are there afterwards at the listed version, a program and an environment that the list does not name still start, a taken name is refused with nothing installed, and an installer that fails gives `tool-failed` with what was done and not done; a scan finds no call of `sync`, `uninstall`, `remove`, `prune` or `unapply`.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-put-the-programs-and-settings-in-place/epic-pyforge-machine-setup-put-the-programs-and-settings-in-place.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-2`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
