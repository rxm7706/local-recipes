---
id: 1
type: story
title: "Release Keep's gates run on the folder"
parent: epic-knowledge-packs-release-keep-passes-its-gates
covers: [KNWPCK-CAP-1]
invariants: [INV-1, INV-4, INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md]
after: ["62.2", "60.5", "60.6", "56.4"]
refined: false
hitl: true
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Release Keep's gates run on the folder

## Description

The gates of the test design run as lanes of the folder: the gate over lines and invariants, a fixture for every code, branch coverage, the three systems, the sandbox over every command of Keep, the check of signed records and the supply checks.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The line gate fails when a numbered line of `E01` to `E07` or an invariant in scope has no passing test and no signed record, shown with one test removed; a code of the closed list with no fixture fails, shown with one fixture removed; branch coverage of `check`, `readers` and `versions` is 95 percent or more and the lane fails below it; the lanes run on Linux, macOS and Windows on the oldest and newest Python and are green on the Story's pull request; the sandbox gate runs every command of Keep and fails on any attempt to reach the network or to start a process; a skipped test with no written reason fails. Each command of Keep, given `--version`, prints the one line.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-release-keep-passes-its-gates/epic-knowledge-packs-release-keep-passes-its-gates.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions of the first release, `knowledge-packs:AD-3`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md

## Notes

- Unknown: The three-system runs are read on the Story's pull request: who confirms that they are green?
