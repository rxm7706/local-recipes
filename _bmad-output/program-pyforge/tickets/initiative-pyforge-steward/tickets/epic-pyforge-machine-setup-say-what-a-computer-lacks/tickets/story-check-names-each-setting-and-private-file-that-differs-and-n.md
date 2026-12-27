---
id: 2
type: story
title: "Check names each setting and private file that differs, and no value"
parent: epic-pyforge-machine-setup-say-what-a-computer-lacks
covers: [MCHSTP-CAP-2, E02-L03, E02-L04, E02-L08]
invariants: [INV-3, INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: ["213.3"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Check names each setting and private file that differs, and no value

## Description

Settings are compared by file and key. Private files are compared with what the last archive used here held, and looked at for who can read them and whether git tracks or ignores them. The state file is read here and written by later Stories.

## Requirements

- E02-L03: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-2
- E02-L04: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-2
- E02-L08: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-2

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0 on each system; each code of the two groups has a trial home; marker values in every file are in no output; a file in a checkout that git tracks or does not ignore gives `private-exposed`, also through a link; started in a second worktree, `check` looks for each private file in the main checkout; a file that the last archive did not hold gives `private-changed`; an empty file gives `private-changed`; for a `settings` file another key that changed gives nothing; with private files there, a state file that is missing, cut short or newer gives `private-unknown` and exit 3; each run ends with the line on the last save or restore.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-say-what-a-computer-lacks/epic-pyforge-machine-setup-say-what-a-computer-lacks.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-10`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
