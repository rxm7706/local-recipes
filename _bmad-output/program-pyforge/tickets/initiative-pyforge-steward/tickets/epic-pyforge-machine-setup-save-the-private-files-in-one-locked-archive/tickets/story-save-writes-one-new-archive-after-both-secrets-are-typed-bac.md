---
id: 3
type: story
title: "Save writes one new archive after both secrets are typed back"
parent: epic-pyforge-machine-setup-save-the-private-files-in-one-locked-archive
covers: [MCHSTP-CAP-5, E05-L01, E05-L03, E05-L07, E05-L08]
invariants: [INV-4, INV-8]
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

`save --first` and `save ARCHIVE`: the manifest, the content, the new file and the state of this computer. The place for the new file is outside every checkout.

## Requirements

- E05-L01: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5
- E05-L03: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5
- E05-L07: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5
- E05-L08: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-5

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0 on each system through a terminal; stopped before the secrets are typed back, no archive exists; the manifest equals the list and each missing file is named; an existing file is never written over; a place in a checkout gives `place-public`; marker values are in no output, argument, environment or file outside their places, also when the command is stopped half-way.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-save-the-private-files-in-one-locked-archive/epic-pyforge-machine-setup-save-the-private-files-in-one-locked-archive.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-7`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
