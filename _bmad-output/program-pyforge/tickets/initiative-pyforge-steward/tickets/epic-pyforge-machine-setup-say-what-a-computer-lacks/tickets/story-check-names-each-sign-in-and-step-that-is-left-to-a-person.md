---
id: 3
type: story
title: "Check names each sign-in and step that is left to a person"
parent: epic-pyforge-machine-setup-say-what-a-computer-lacks
covers: [MCHSTP-CAP-2, E02-L05, E02-L06, E02-L07]
invariants: [INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: ["213.3"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Check names each sign-in and step that is left to a person

## Description

Each account's own check runs as a list of arguments without a shell and with a limit of 20 seconds; its output is not shown. A row's second command says whether the service can be reached. Steps are open, done or not checkable.

## Requirements

- E02-L05: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-2
- E02-L06: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-2
- E02-L07: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-2

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0 on each system; a check that ends at 1 gives `signed-out`; one that is missing or hangs, and one whose `reach` fails too, gives `account-unknown` and exit 3; a row without `reach` says that it is one of the two; an account that signs in by a variable of a start-up file is not `signed-out`; an argument with a semicolon is passed as it is; a step whose check fails gives `step-open`, one whose check passes counts as listed, and one without a check gives `step-yours`; the last line counts apart what is not required and what no command can check; `--only` with nothing differing gives `not-looked` and exits 3.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-say-what-a-computer-lacks/epic-pyforge-machine-setup-say-what-a-computer-lacks.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-6`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
