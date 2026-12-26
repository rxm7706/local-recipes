---
id: 5
type: story
title: "The first administrator signs in from a command with a second factor"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R03]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [4]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The first administrator signs in from a command with a second factor

## Description

The machine's administrator makes the first administrator's account by command, and that person signs in from a command with a password and a second factor and calls an operation of the service over its HTTP API. No page is needed for it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the account that a command makes and of a sign-in by command with a second factor pass (this Story's part of `P0-017`); a sign-in with the password alone is refused, and so is one with a wrong second factor; with both, the command calls an operation over the API and shows its answer; the same call without a sign-in is refused, and changes nothing; on an install with no account, a command that only the machine's administrator can run makes the one local account of the install, the first administrator's, with its password and its second factor, and a second run of it makes no second account (the spine, *Before the first run*, step 1); the operation that the command called stands in the audit chain under that person; `openapi.json` exists in its first form, is generated from the operations and describes the call that the command made; `pixi run test 174.5`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in, line 5; and section Scope and non-goals, *First, the trials*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-43`, `pyforge-pipeline-workbench:AD-47`, and section Contract index
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P0-017`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), ruling 29

## Notes

- Operator, ruling 29, on accounts for people other than the first administrator: "One local account only"
- The command calls the API, so the first form of `openapi.json` is generated here. 175.8, *Every operation refuses a caller without a grant, by every way in*, takes it over for `E22`.
- Check beyond the criteria: the service keeps the time at which the sign-in was confirmed, because an import asks for one that was confirmed in the last 10 minutes (source: `pyforge-pipeline-workbench:AD-43`).
