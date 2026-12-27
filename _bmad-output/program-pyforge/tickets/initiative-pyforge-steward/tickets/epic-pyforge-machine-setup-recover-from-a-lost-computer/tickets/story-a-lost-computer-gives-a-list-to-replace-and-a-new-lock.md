---
id: 1
type: story
title: "A lost computer gives a list to replace and a new lock"
parent: epic-pyforge-machine-setup-recover-from-a-lost-computer
covers: [MCHSTP-CAP-10, E10-L01, E10-L02, E10-L03]
invariants: [INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: ["220.5"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: true
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A lost computer gives a list to replace and a new lock

## Description

An outline of `E10`.

## Requirements

- E10-L01: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-10
- E10-L02: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-10
- E10-L03: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-10

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0; every account and private file of a fixture list is named with its page; the new archive opens with the new secrets and with neither old one; an entry is marked as replaced only on the person's word.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-recover-from-a-lost-computer/epic-pyforge-machine-setup-recover-from-a-lost-computer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-7`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Unknown: The operator: has release Share's plan been revisited?
