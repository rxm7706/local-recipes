---
id: 1
type: story
title: "Restore opens an archive and refuses a wrong one before it writes"
parent: epic-pyforge-machine-setup-restore-the-private-files-on-the-next-computer
covers: [MCHSTP-CAP-6, E06-L03, E06-L04, E06-L06, E06-L07, E06-L11, E06-L12]
invariants: []
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: ["217.3"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Restore opens an archive and refuses a wrong one before it writes

## Description

The archive is opened in memory. Only regular files that the manifest names are taken. An older archive and one of another repository are refused, and a damaged copy of the key is told. `restore` shows and writes nothing until Story 218.3.

## Requirements

- E06-L03: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6
- E06-L04: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6
- E06-L06: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6
- E06-L07: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6
- E06-L11: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6
- E06-L12: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-6

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0; altered, cut short, forged and wrongly unlocked archives give `archive-locked`; a file that is no archive and one of a newer format give `archive-unknown`; a link, a path that leaves its place, and two names that differ by case give `archive-wrong`; content over the limit gives `too-large` before it is unpacked; one of another repository gives `archive-foreign`; a file that the lists lack gives `private-unlisted` and is not written; an older one gives `archive-older` until `--older`; `--recovery` opens it and names `--new-lock`; one changed byte in the block that was not used gives `lock-damaged`, and `save` then gives `lock-needed`; an archive whose lock this computer knows to be replaced gives `lock-replaced` until `--older`.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-restore-the-private-files-on-the-next-computer/epic-pyforge-machine-setup-restore-the-private-files-on-the-next-computer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-7`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
