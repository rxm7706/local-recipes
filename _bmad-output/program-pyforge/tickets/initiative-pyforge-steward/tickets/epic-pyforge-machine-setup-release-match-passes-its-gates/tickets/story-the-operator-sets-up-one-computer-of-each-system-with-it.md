---
id: 4
type: story
title: "The operator sets up one computer of each system with it"
parent: epic-pyforge-machine-setup-release-match-passes-its-gates
covers: [MCHSTP-CAP-1, MCHSTP-CAP-2, MCHSTP-CAP-3, MCHSTP-CAP-4, MCHSTP-CAP-5, MCHSTP-CAP-6, MCHSTP-CAP-7]
invariants: [INV-4]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: [1, 2, 3]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: true
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The operator sets up one computer of each system with it

## Description

The rehearsal by hand, with a clock: on Ubuntu, macOS and Windows 11, from pixi to a green check, with a save on one and a restore on the others; then one changed file, one conflict, the recovery code, a new lock, the way back, a terminal opened with pixi's bash renamed, and an agent's session that is asked to restore.

## Requirements

Verify: `gates/records/rehearsal-ubuntu.md`, `rehearsal-macos.md` and `rehearsal-windows.md` each hold `commit`, `date`, `by` and `result`, the minutes of the person's time, each command with its exit value, each step that the product did not name, one line each for the conflict, the recovery code, the new lock, the way back, the terminal without bash and the agent's session, and no value and no name of a computer; `by` names the operator, who committed them; `gate-release` exits 0 with them, and 1 with one missing or without one of these lines, with one of another author, or with the folder's source or lock changed since.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-release-match-passes-its-gates/epic-pyforge-machine-setup-release-match-passes-its-gates.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Unknown: The operator: one computer of each system that may be changed, and about an hour for each.
