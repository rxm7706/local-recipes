---
id: 4
type: story
title: "A save goes on only from the archive that this computer last used"
parent: epic-pyforge-machine-setup-save-the-private-files-in-one-locked-archive
covers: [MCHSTP-CAP-5, E05-L02, E05-L03, E05-L06, E05-L09]
invariants: [INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: [3]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A save goes on only from the archive that this computer last used

## Description

What each file of the new archive holds, by the PRD's first table; the refusal of any other archive; `--drop`; and `--new-lock`, with the passphrase and with the recovery code.

## Requirements

- E05-L02: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5
- E05-L03: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5
- E05-L06: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5
- E05-L09: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0; after `save ARCHIVE` both old secrets open the new file and the old file is unchanged; each row of the first table has a fixture, and the new manifest equals the old one with the changes named; a newer archive, an older one, one that another computer made from the same archive, and a lost state file give `restore-first` with nothing written; a file for another system is carried over whatever is here; a file that the lists no longer name stays until `--drop`, and `--drop` of a listed one exits 2 with `usage`; an archive with a damaged or replaced lock gives `lock-needed` until `--new-lock`; after `--new-lock` neither old secret opens the new file, no file is missing from it, and the text says that old copies still open and that each other computer restores the new file before it saves.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-save-the-private-files-in-one-locked-archive/epic-pyforge-machine-setup-save-the-private-files-in-one-locked-archive.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-10`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
