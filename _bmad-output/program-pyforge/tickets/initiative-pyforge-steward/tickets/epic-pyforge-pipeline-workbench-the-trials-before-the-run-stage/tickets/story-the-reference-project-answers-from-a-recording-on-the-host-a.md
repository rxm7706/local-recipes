---
id: 27
type: story
title: "The reference project answers from a recording, on the host and here"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R22]
okrs: [OKR-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md, src/shared/packages/pyforge-atlas/conf/base/globals.yml, src/shared/packages/pyforge-atlas/conf/base/catalog.yml, src/shared/packages/pyforge-atlas/tests/integration/test_plain_run_fresh_root.py]
after: [20, 21, 23]
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The reference project answers from a recording, on the host and here

## Description

The pipeline `seed_gaps` of the reference project gets the same recorded answers of its outside sources on the host and in a run here. A comparison says for each output whether the two are equal.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the harness, a run on the host compared with itself and one with a changed answer, pass, and whether the outputs of a run here equal those of the host is for 174.29 to say (`P1-001`); a server that replays one recording answers both outside sources of `seed_gaps`, on the host and here, and its own log shows that each was asked in each place; the project finds that server through its own address variables, and `git diff` shows no changed line in its nodes and its catalog; two runs on the host against the recording compare as equal, and with one answer changed the comparison names the output that differs; outputs are compared by digest, and row by row where the digests differ (OKR-10, band proposed); a run here reaches the server through its door, with the server's exact address on the project's list; the four input files that other pipelines write are generated at a small scale, no file of the project's own data folder is copied, and a secret scan of the recording finds nothing; the harness takes the reference project at one pinned commit from a place that it is given when it starts, and no path into this repository stands in the product's folder; `pixi run test 174.27`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, OKR-10; and section Scope and non-goals, *What the estate's own project needs first*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Structural seed and operations, *The reference project*, and section What must be proved first, *The reference run*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P1-001`; section QA Infrastructure Setup (Pre-Implementation), *Reference project*; and section NFR Test Coverage Plan, *Measures*, OKR-10
- test — src/shared/packages/pyforge-atlas/tests/integration/test_plain_run_fresh_root.py, how the project's own suite serves recorded answers
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), ruling 51

## Notes

- Operator, ruling 51: "Reference project: pyforge-atlas"
- It changes no line of the reference project, whose addresses are variables.
- The reference project keeps DuckDB 2.0.1 with Ibis 12.0.0, as its floors and the lock have them, and nothing changes for the trials (ruling 104).
