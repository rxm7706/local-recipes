---
id: 1
type: story
title: "A command writes a first lists file for a repository that has none"
parent: epic-pyforge-machine-setup-write-a-second-repository-s-lists
covers: [MCHSTP-CAP-8, E08-L01, E08-L02, E08-L03, E08-L04]
invariants: [INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: ["220.5"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A command writes a first lists file for a repository that has none

## Description

An outline of `E08`. It is cut into Stories at the revisit of release Share.

## Requirements

- E08-L01: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-8
- E08-L02: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-8
- E08-L03: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-8
- E08-L04: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-8

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0; on a fixture repository the written file is read by `check`; two repositories that name different versions are both named; the archive of one does not restore into the other.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-write-a-second-repository-s-lists/epic-pyforge-machine-setup-write-a-second-repository-s-lists.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-6`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Unknown: The operator: has release Share's plan been revisited against what release Match taught?
