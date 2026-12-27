---
id: 3
type: story
title: "Save writes one new archive after both secrets are typed back"
parent: epic-pyforge-machine-setup-save-the-private-files-in-one-locked-archive
covers: [MCHSTP-CAP-5, E05-L01, E05-L07, E05-L08, E05-L10]
invariants: [INV-4, INV-5, INV-7, INV-8, INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: [1, 2, "213.4", "214.2"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Save writes one new archive after both secrets are typed back

## Description

`save --first` and `save ARCHIVE`: the manifest, the content, the new file, which is opened again before it gets its name, and the state of this computer. The place for the new file is outside every checkout.

## Requirements

- E05-L01: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5
- E05-L07: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5
- E05-L08: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5
- E05-L10: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0 on each system through a terminal; it shows the changes and asks, and any answer but `yes` writes nothing and exits 130; without a terminal and with a harness's marker it exits 2 with `needs-person` and writes nothing; a row that carries trust gives `trust-key` and no archive; a key that a row does not name is not in the opened archive; on a computer that has a line already, `--first` names the files of the last archive that are not here; stopped before the secrets are typed back, no archive exists; three wrong answers give `typed-wrong`; the manifest holds the fields of the PRD, and each missing file is named; two saves in one minute have two names; a full disk and a stop at each step leave no file with an archive's name that does not open; a place in a checkout gives `place-public`, and content over 64 MB `too-large`; a second save with nothing changed writes nothing; the last lines say where the file is and that moving it is the person's step; marker values are in no output, argument, environment or file outside their places, also when the command is stopped half-way.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-save-the-private-files-in-one-locked-archive/epic-pyforge-machine-setup-save-the-private-files-in-one-locked-archive.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-7`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
