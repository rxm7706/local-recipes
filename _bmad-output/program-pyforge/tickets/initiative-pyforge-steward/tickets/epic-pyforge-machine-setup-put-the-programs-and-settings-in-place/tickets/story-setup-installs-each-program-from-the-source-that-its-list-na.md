---
id: 2
type: story
title: "Setup installs each program from the source that its list names"
parent: epic-pyforge-machine-setup-put-the-programs-and-settings-in-place
covers: [MCHSTP-CAP-3, E03-L03, E03-L06, E03-L08, E03-L09]
invariants: [INV-2, INV-4, INV-14]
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

Programs from conda-forge go to `pixi global install`, one environment for each package, with only the listed commands on the path, and the others to `mise`, one call for each. The three cases of a taken name are refused before the first install. A program that fails does not stop the others.

## Requirements

- E03-L03: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-3
- E03-L06: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-3
- E03-L08: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-3
- E03-L09: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-3

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The contract lane, `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test-contract`, exits 0 on each system: it shows the changes and asks, and any answer but `yes` writes nothing and exits 130; without a terminal and with a harness's marker it exits 2 with `needs-person` and writes nothing; the preview marks each program whose installer needs an administrator; one listed program from conda-forge and one from the system's installer are there afterwards at the listed version with no other command on the path, a program and an environment that the list does not name still start, each case of a taken name gives `name-taken` with nothing installed, an installer that fails gives `tool-failed` and one that is not on the computer gives `source-missing`, each exits 2 and names what was done while the rest is installed, on a fixture of another Linux only pixi's programs are planned and started, and a run that was stopped is finished by the next one; a scan finds no call of `sync`, `uninstall`, `remove`, `prune` or `unapply`.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-put-the-programs-and-settings-in-place/epic-pyforge-machine-setup-put-the-programs-and-settings-in-place.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-2`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
