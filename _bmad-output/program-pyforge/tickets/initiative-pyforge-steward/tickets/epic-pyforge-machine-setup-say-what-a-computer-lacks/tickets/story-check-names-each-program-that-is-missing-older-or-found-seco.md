---
id: 1
type: story
title: "Check names each program that is missing, older or found second"
parent: epic-pyforge-machine-setup-say-what-a-computer-lacks
covers: [MCHSTP-CAP-2, E02-L01, E02-L02]
invariants: [INV-3]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: ["213.3"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Check names each program that is missing, older or found second

## Description

Facts about programs come from the environment that the system gives a new login, not from the one that started the product. Programs of each source are compared with the list.

## Requirements

- E02-L01: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-2
- E02-L02: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-2

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0 on each system; started through `pixi run`, a system copy first on the person's own path gives `program-not-first`; a missing and an older program give their codes; a `person` row is judged by its commands; a source that answers with an error, nothing, unknown text, or 0 with a row that it skipped gives `program-unknown` and exit 3, and so does a `cask` row without a network; no found program is started; the trial home is byte for byte the same afterwards.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-say-what-a-computer-lacks/epic-pyforge-machine-setup-say-what-a-computer-lacks.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-5`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
