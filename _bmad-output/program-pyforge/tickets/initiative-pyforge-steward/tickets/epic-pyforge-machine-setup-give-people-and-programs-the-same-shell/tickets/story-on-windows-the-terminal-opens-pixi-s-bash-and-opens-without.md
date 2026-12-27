---
id: 3
type: story
title: "On Windows the terminal opens pixi's bash, and opens without it"
parent: epic-pyforge-machine-setup-give-people-and-programs-the-same-shell
covers: [MCHSTP-CAP-4, E04-L02, E04-L03, E04-L04, E04-L06]
invariants: [INV-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: [1]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# On Windows the terminal opens pixi's bash, and opens without it

## Description

The table of start-up files for Windows, the terminal's fragment with the profile of the Shells trial, and the default profile by key. The variable that tells Claude Code which bash to use is a step for the person, because it lies in the registry.

## Requirements

- E04-L02: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-4
- E04-L03: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-4
- E04-L04: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-4
- E04-L06: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-4

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test-shells` exits 0 on `windows-latest`: each listed start of bash finds the four programs; the fragment and the default profile are valid and their command starts bash from a home whose path holds a space; the terminal's own settings keep their comments and other keys; with pixi's bash missing and broken the profile's own command opens the system's shell and ends at 0; inside `pixi run` the environment's Python is first; an early return and two files that call each other give the same result; `shell-not-default` is given before and not after.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-give-people-and-programs-the-same-shell/epic-pyforge-machine-setup-give-people-and-programs-the-same-shell.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-9`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
