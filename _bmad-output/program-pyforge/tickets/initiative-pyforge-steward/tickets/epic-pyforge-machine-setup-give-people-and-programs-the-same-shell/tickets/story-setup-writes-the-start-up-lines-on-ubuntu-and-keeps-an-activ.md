---
id: 1
type: story
title: "Setup writes the start-up lines on Ubuntu and keeps an active environment first"
parent: epic-pyforge-machine-setup-give-people-and-programs-the-same-shell
covers: [MCHSTP-CAP-4, E04-L01, E04-L02, E04-L06]
invariants: [INV-11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: ["215.3"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Setup writes the start-up lines on Ubuntu and keeps an active environment first

## Description

The package's `path.sh` and its table of start-up files for Ubuntu, in the guide's folder and with the guide's lines. They start bash's own program file, not pixi's launcher.

## Requirements

- E04-L01: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-4
- E04-L02: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-4
- E04-L06: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-4

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test-shells` exits 0 on `ubuntu-latest`: a terminal, a login, `bash -lc` and `bash -ic` from an emptied environment find the four programs in pixi's folders; inside `pixi run` the environment's Python is first and `CONDA_PREFIX` is unchanged; an early return, two files that call each other, a hidden `.profile`, a home that was set up by the guide and a second run give the same result, and the last two change nothing; before each file is changed, the copy holds the bytes from before, only the person can read it, it lies in no work tree, and the first copy is still there after four more writing runs; each start fails without the lines.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-give-people-and-programs-the-same-shell/epic-pyforge-machine-setup-give-people-and-programs-the-same-shell.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-9`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
