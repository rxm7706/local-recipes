---
id: 31
type: story
title: "The test lane scans the code, the lock and the files, and a planted finding fails it"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R29]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [1]
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The test lane scans the code, the lock and the files, and a planted finding fails it

## Description

The test lane of the product's folder also looks for unsafe patterns in the code, for known faults in what the lock holds and for secrets in every tracked file. A finding fails the lane. A finding that a person accepts needs a reason, an owner and the day on which it ends.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a planted unsafe call, of a planted lock with a package that has a known fault, of a planted secret and of a list of known faults that cannot be reached pass (this Story's part of the row *Security: supply* of the test design); `bandit` over the code of both packages, `osv-scanner` and `pip-audit` over the folder's lock, and a secret scan over each tracked file of the folder run in the lane that `pixi run test` starts, and a planted finding of each makes the lane exit with another code than 0; the secret scan also reads each earlier commit of the folder, so a secret that a later commit took out is still found; the planted secret is made by the test while it runs and stands in no tracked file; a scan that cannot reach its list of known faults is named as not run and fails the lane, and never reads as clean; a finding is accepted only by an entry in one file of the folder with its reason, its owner's part in the work and the day on which it ends, and an entry that lacks one of these, or whose day has passed, fails the lane; the lane writes the statement coverage of both packages to a file, which the gates of 178.14 read (`QG-007`); each direct dependency that either package declares names its floor, an environment of the product's lock holds each at exactly that floor and the lane passes there too, and a planted dependency without a floor, and a floor that this environment does not hold, each fail the lane; `pixi run test 174.31`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section NFR Test Coverage Plan, the row *Security: supply*, section Exit Criteria, `QG-007`, and section QA Infrastructure Setup, *No real data and no secrets*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-56`, and section Structural seed and operations, *Gates before a release*, People and supply
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 57, 63 and 74

## Notes

- 174.1 comes before this Story and pushes the first public commit, so it makes one secret scan of every file by hand before that push. From this Story on the lane does it at each change.
- The test design names no program for the secret scan. `gitleaks` and `detect-secrets` are two that would do; whoever builds this Story picks one and says which. That stops nothing.
- The search for names from the earlier private concept is no part of these scans. It runs on the operator's machine alone, and its list never enters the folder or the CI job (rulings 73 and 108).
