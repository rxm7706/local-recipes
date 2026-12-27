---
id: 3
type: story
title: "Restore writes each private file closed to others, whole or not at all"
parent: epic-pyforge-machine-setup-restore-the-private-files-on-the-next-computer
covers: [MCHSTP-CAP-6, E06-L01, E06-L02, E06-L08, E06-L09]
invariants: [INV-4, INV-5, INV-7, INV-8, INV-9, INV-10, INV-11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: [2, "213.4", "217.4", "215.3"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Restore writes each private file closed to others, whole or not at all

## Description

Each file is made closed to others beside its place, or in git's own folder for a place in a checkout, and moved over the old one, after a copy. Named keys are merged into a settings file. The state is written last.

## Requirements

- E06-L01: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6
- E06-L02: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6
- E06-L08: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6
- E06-L09: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0 on each system; it shows the changes and asks, and any answer but `yes` writes nothing and exits 130; without a terminal and with a harness's marker it exits 2 with `needs-person` and writes nothing; after each refusal of 218.1 and 218.2 ten waiting changes are not made; a hand-made archive that holds a trust key gives `trust-key` with nothing written; each file has the manifest's hash or the named keys, and in a settings file every other key, comment and line end stays, while a named key that the archive no longer has is taken out and is not in the next save; the preview begins with the archive's time and system; its mode is `0600`, or its access list names the person, the system and its administrators only, during and after the write; the copy holds the bytes from before, only the person can read it, it lies in no work tree, and the first copy is still there after four more writing runs, also with `--keep archive`; marker values are in no output, argument, environment or file outside their places, also when the command is stopped; a folder that was there keeps its rights; a place that git tracks or does not ignore, also behind a link, gives `place-not-ignored` with nothing written; stopped after each step in turn, `git status` of the checkout shows nothing new, and the next run gives the full result and leaves no unfinished file; a second run writes nothing, the state included; after a restore, also one that wrote no file, `save` goes on, and a file that was kept is `private-changed` until that save; three trial homes that pass one archive around, in every order of two saves and two restores, lose no version without a choice.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-restore-the-private-files-on-the-next-computer/epic-pyforge-machine-setup-restore-the-private-files-on-the-next-computer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-11`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
