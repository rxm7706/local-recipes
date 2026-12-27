---
id: 3
type: story
title: "One line starts the product, which finds its own programs"
parent: epic-pyforge-machine-setup-start-on-a-computer-that-has-only-pixi
covers: [MCHSTP-CAP-1, E01-L01, E01-L07]
invariants: [INV-6, INV-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: [2]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# One line starts the product, which finds its own programs

## Description

The command with its four verbs and options, each verb refusing until its Story is built, and the engine module's search for `mise` in the product's environment and for the `pixi` that started it. A `pixi` below the floor gives `tool-missing`. The system is told from the PRD's table *Supported*.

## Requirements

- E01-L01: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-1
- E01-L07: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-1

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. On each system, with a path emptied down to pixi and the system's folders, the README's line prints the help and exits 0; a planted `mise` first on the path is not started; a system that the table lacks gives `system-unknown` and exits 2, the Linux subsystem of Windows counts as Ubuntu, and another Linux is told that only pixi's programs are installed; a verb that is not built exits 2; an unknown option and two that do not go together exit 2 with `usage`; each next step is the whole line that a person can type; the product opens no connection in the sandbox lane on Linux.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-start-on-a-computer-that-has-only-pixi/epic-pyforge-machine-setup-start-on-a-computer-that-has-only-pixi.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-2`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
