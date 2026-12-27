---
id: 1
type: story
title: "Release Match's gates run on the folder"
parent: epic-pyforge-machine-setup-release-match-passes-its-gates
covers: [MCHSTP-CAP-1]
invariants: [INV-1, INV-2, INV-3, INV-4, INV-5, INV-6, INV-7, INV-8, INV-9, INV-10, INV-11, INV-12, INV-13, INV-14, INV-15, INV-16]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: ["215.2", "216.4", "218.3", "219.1"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", ".github/workflows/pyforge-machine-setup.yml", ".gitignore", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Release Match's gates run on the folder

## Description

The gates of the test design as one command and as jobs, each row of its table *Quality gates* and each way of its table *Ways a gate can pass having judged nothing*. They read files of the folder: `gates/lines.toml`, `gates/risks.toml`, `gates/waivers.toml` and `gates/records/`. In this checkout the lines gate also reads the PRD. A test needs the markers of the test design; this Story adds each that is missing.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml gate-release` exits 1 and names the three rehearsal records of 220.4 and nothing else; every other gate passes, alone and in its job; and each of these, shown once, is named beside them: one test removed, one line taken out of `gates/lines.toml`, a marker that names no line, one fixture of a code or of an ending removed, a skipped test with no written reason, coverage below the floor, each protection of the false-green set taken out, a marker value printed in clear and in base64, a command that opens a socket or writes outside its places in the sandbox, a lane that collects no test, a system's job skipped, a stand-in of another version, a trial's record missing or for another version of `mise`, a waiver past its date, a waiver for R-01, a risk missing from `gates/risks.toml`, a dependency under a licence that the rule bars, one with a known vulnerability, and a publishing step added to the workflow. `gh pr checks` lists the three systems' jobs as pass.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-release-match-passes-its-gates/epic-pyforge-machine-setup-release-match-passes-its-gates.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
