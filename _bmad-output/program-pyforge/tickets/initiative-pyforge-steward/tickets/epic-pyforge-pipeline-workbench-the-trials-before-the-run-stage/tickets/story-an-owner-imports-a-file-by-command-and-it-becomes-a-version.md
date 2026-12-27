---
id: 16
type: story
title: "An owner imports a file by command, and it becomes a version"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R14]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [6, 11]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An owner imports a file by command, and it becomes a version

## Description

An owner imports a file for a dataset from the command, and the store records it as a version made by that person. It is the first row of the ledger, and the input files of the reference run come in this way.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of an import by command, of the version that it makes and of each import that is refused pass (this Story's part of `P1-016`); after the command the ledger holds one row for that version, which is held, names the person and carries the digest `file-v1` of the bytes; the stored bytes have that digest, and no process of the service opened the file to read what is in it; an import with a sign-in that was confirmed more than 10 minutes ago is refused; an import that brings a token in place of a sign-in is refused; a person who is not an owner of the project, made by the test suite, is refused; each refused import leaves no row in the ledger; one audit event names the person, the dataset, the digest and the reason; the version is marked as an import (`pyforge-pipeline-workbench:AD-64`); before it takes a file the command says that no personal data may be put in until its removal is decided (ruling 112), and a test reads that sentence; `pixi run test 174.16`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E19: Keep the files a run reads and writes, line 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-30`, `pyforge-pipeline-workbench:AD-31`, `pyforge-pipeline-workbench:AD-33`, `pyforge-pipeline-workbench:AD-35`, `pyforge-pipeline-workbench:AD-43`, `pyforge-pipeline-workbench:AD-64`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P1-016`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 12 and 19

## Notes

- Check beyond the criteria: an import that breaks off after the bytes and before the ledger row leaves no row, and the bytes are swept (source: `pyforge-pipeline-workbench:AD-35`).
