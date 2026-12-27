---
id: 3
type: story
title: "A new person can start from the README"
parent: epic-pyforge-machine-setup-release-match-passes-its-gates
covers: [MCHSTP-CAP-1, E01-L09]
invariants: []
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: [1]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "docs/how-to/set-up-macos-windows-or-linux.md"]
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A new person can start from the README

## Description

The README goes from pixi to a first green check. Its first section says that `check` runs the commands that a repository's lists name. It names every key of the lists, says what a green check leaves out, what the product does not protect against, that an environment of conda's own is not kept first, how to open an archive with `age` alone, how to go back and what happens to a bad release. `CHANGELOG.md` holds release Match's changes. The host's guide points to it, and says that each copy of an archive made by hand is deleted once the first one of the product is there.

## Requirements

- E01-L09: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-1

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0; a test fails with any of those sections removed, with a key of the schema not named and with no entry for the package's version; a test runs the README's commands in order in a trial home, and each ends at the value the README gives; the `age` steps open a fixture archive.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-release-match-passes-its-gates/epic-pyforge-machine-setup-release-match-passes-its-gates.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
