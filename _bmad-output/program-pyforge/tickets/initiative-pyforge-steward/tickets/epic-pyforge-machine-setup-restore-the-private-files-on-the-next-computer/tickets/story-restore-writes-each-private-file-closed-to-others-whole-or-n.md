---
id: 2
type: story
title: "Restore writes each private file closed to others, whole or not at all"
parent: epic-pyforge-machine-setup-restore-the-private-files-on-the-next-computer
covers: [MCHSTP-CAP-6, E06-L01, E06-L02, E06-L05, E06-L08]
invariants: [INV-8, INV-10, INV-11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: [1, "217.4", "215.3"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Restore writes each private file closed to others, whole or not at all

## Description

Each file is made closed to others in its own folder and moved over the old one, after a copy. Named keys are merged into a settings file. The state is written last.

## Requirements

- E06-L01: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6
- E06-L02: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6
- E06-L05: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6
- E06-L08: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0 on each system; each file has the manifest's hash or the named keys; its mode is `0600`, or its access list names the person and the system's administrators only, during and after the write; stopped after each file in turn, the next run gives the full result; a file that changed here is left and named; a second run writes nothing.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-restore-the-private-files-on-the-next-computer/epic-pyforge-machine-setup-restore-the-private-files-on-the-next-computer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-11`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
