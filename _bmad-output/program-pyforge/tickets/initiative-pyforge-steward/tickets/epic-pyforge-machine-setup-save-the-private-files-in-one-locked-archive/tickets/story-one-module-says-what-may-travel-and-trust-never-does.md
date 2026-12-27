---
id: 2
type: story
title: "One module says what may travel, and trust never does"
parent: epic-pyforge-machine-setup-save-the-private-files-in-one-locked-archive
covers: [MCHSTP-CAP-5, MCHSTP-CAP-6, E05-L04, E05-L05, E06-L10]
invariants: [INV-7]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: ["215.3"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# One module says what may travel, and trust never does

## Description

The dated table of trust keys from `research/t4-harness-settings.md` and of the command options that stop a harness from asking, the named keys of a settings file, read and merged in JSON, JSON with comments and TOML, and the marker for the home folder's path.

## Requirements

- E05-L04: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5
- E05-L05: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5
- E06-L10: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0; each line of the table is refused in a `keys` list, in a whole file, in a `[[setting]]` row and in a file on its way in, with `trust-key`; `setup --apply` with a trust key in a `[[setting]]` row, a `line` for a harness's file and a `line` with an option that stops a harness from asking gives `trust-key` and writes nothing; the same key name in another program's file is let through; a table of edits gives the expected bytes, with every other key, comment and line end as before; a file that cannot be read as its kind gives `file-unreadable`; a key that the row does not name does not travel; a home path of each system comes back as the other's home; a table older than 180 days gives `table-old`.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-save-the-private-files-in-one-locked-archive/epic-pyforge-machine-setup-save-the-private-files-in-one-locked-archive.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-8`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
