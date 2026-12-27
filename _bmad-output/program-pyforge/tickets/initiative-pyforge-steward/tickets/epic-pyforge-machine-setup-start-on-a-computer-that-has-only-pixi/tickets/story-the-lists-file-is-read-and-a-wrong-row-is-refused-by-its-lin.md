---
id: 2
type: story
title: "The lists file is read, and a wrong row is refused by its line"
parent: epic-pyforge-machine-setup-start-on-a-computer-that-has-only-pixi
covers: [MCHSTP-CAP-1, E01-L02, E01-L03]
invariants: [INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: [1]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The lists file is read, and a wrong row is refused by its line

## Description

The reader of schema 1: typed rows, or refusals with table, name and line, which a second reading of the text finds. It refuses an unknown schema, key, source, system or kind, a row without a `name`, an exact version for `brew` or `cask`, two rows that name one package of a system at two versions, a `person` row without `commands`, a `settings` row without `keys` or for a file that is not JSON, JSON with comments or TOML, a value that looks like a secret, this computer's name and an absolute home folder.

## Requirements

- E01-L02: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-1
- E01-L03: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-1

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0; each refusal has a fixture that ends at 2 with `list-wrong`, `list-value` or `lists-missing` and names the row; a refused value is in no output; a file that is no TOML names its line; an empty list and a list for other systems only end at 2; an accepted list of each row kind gives its typed rows.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-start-on-a-computer-that-has-only-pixi/epic-pyforge-machine-setup-start-on-a-computer-that-has-only-pixi.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-6`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
