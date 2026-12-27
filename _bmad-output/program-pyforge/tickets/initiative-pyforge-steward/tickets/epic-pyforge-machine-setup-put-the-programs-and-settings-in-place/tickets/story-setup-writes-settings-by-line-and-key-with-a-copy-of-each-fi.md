---
id: 3
type: story
title: "Setup writes settings by line and key, with a copy of each file first"
parent: epic-pyforge-machine-setup-put-the-programs-and-settings-in-place
covers: [MCHSTP-CAP-3, E03-L02, E03-L04, E03-L07]
invariants: [INV-4, INV-7, INV-9, INV-10, INV-11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: [2, "217.2"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Setup writes settings by line and key, with a copy of each file first

## Description

The rows of `[[setting]]` go to `mise` in folders of the product. A copy of each file goes first to the person's own state folder; the first copy of a file is kept for good. At the end the steps and sign-ins that are left are listed in order.

## Requirements

- E03-L02: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-3
- E03-L04: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-3
- E03-L07: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-3

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The contract lane exits 0 on each system: it shows the changes and asks, and any answer but `yes` writes nothing and exits 130; without a terminal and with a harness's marker it exits 2 with `needs-person` and writes nothing; the changed paths equal the preview's; settings are written before the system's installers start; a trust key in a `[[setting]]` row, a `line` for a harness's file and a `line` with an option that stops a harness from asking give `trust-key`; with one target that cannot be read among ten waiting changes, `--apply` gives `file-unreadable` and changes no file; the steps and sign-ins listed at the end equal those that `check` then names; comments, other keys, Windows line endings and a link in place of the file are as before; the copy holds the bytes from before, only the person can read it, it lies in no work tree, and the first copy is still there after four more writing runs; a disk that is full gives `write-failed` with done and not done; marker values in the settings files are in no output; a file that changed after the preview gives `changed-meanwhile` with nothing written; a second run writes nothing, prints `Nothing to change.` and exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-put-the-programs-and-settings-in-place/epic-pyforge-machine-setup-put-the-programs-and-settings-in-place.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-3`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
