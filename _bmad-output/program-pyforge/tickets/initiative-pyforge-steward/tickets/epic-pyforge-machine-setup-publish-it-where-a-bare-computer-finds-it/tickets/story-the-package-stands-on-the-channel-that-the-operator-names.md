---
id: 1
type: story
title: "The package stands on the channel that the operator names"
parent: epic-pyforge-machine-setup-publish-it-where-a-bare-computer-finds-it
covers: [MCHSTP-CAP-9, E09-L01, E09-L02, E09-L03]
invariants: [INV-16]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: ["220.5"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: true
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The package stands on the channel that the operator names

## Description

An outline of `E09`: the channel, the publishing job and its guards, the first line for a bare computer, and the way to withdraw a release.

## Requirements

- E09-L01: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-9
- E09-L02: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-9
- E09-L03: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-9

Verify: On each system one line with an exact version starts that version from a path that holds only pixi; the release workflow has run once without publishing; the withdrawal was walked once on a test version.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-publish-it-where-a-bare-computer-finds-it/epic-pyforge-machine-setup-publish-it-where-a-bare-computer-finds-it.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Unknown: The operator: where is it published, and has release Share's plan been revisited?
