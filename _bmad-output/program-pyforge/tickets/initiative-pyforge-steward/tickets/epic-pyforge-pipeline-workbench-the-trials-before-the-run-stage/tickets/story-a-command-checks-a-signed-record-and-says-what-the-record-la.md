---
id: 33
type: story
title: "A command checks a signed record, and says what the record lacks"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [1]
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A command checks a signed record, and says what the record lacks

## Description

A walk, a trial or a review that a person did leaves a dated file, which the operator commits. A command reads that file and says whether it is whole, whether the operator committed it, whether what it looked at has changed since, and whether a failure in it is still open.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a whole record, and of one planted record for each thing that can be missing or wrong, pass; `pixi run check-record <path>`, a task that this Story adds to the product's folder, takes a record, or a folder of records, under `evidence/`; it exits 0 only when each record gives the commit that was looked at, the date, the pages, steps or rows with a result for each, and the paths of the folder that it rests on, when `git` gives the accepted author for the commit that last changed the record, and when no failure in it is still open; it exits with another code, and names the record, the reason and one next act, for each of these planted cases: a field that is missing, a record that is not committed or was changed since its commit, a record that another author committed, a failure that is still open, a path that the record rests on and that has changed since the commit looked at, a record that names no path, a commit looked at that is no ancestor of the one that the command runs on, a folder that holds no record, and a path that does not exist; with `--rows` a row may read fail, because in a trial a failed row is an answer; with or without `--rows`, a row without a result fails the command, and so does a row of a trial that reads "not run there" for every host; a row that a gate lets miss, which is the row on what a job uses (`QG-008`), reads fail with the name of what holds without it and is not counted as an open failure, and no other row may (proposed); the accepted author is a setting that whoever runs the command gives, the command refuses to run without it, and no file of the folder names a person or an address; the folder's `README.md` gives the form of a record, says that signed means committed by the operator (ruling 113), and says what the command cannot tell; the commit that a record is judged against is a setting, and without it the commit that the command runs on; on the record that 174.1 left in `evidence/` it finds each field and the accepted author, and exits 0 when it is given the commit that the record names, because that record speaks for one push; without that setting the one thing that it may report of that record is a path that has changed since the commit looked at (proposed); `pixi run test 174.33`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 103 and 113
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, and section NFR Test Coverage Plan, its first paragraph
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-56`

## Notes

- Operator, ruling 113: "Your own commit (Recommended)", line: "A dated file committed by you; the gate command checks the author of that commit."
- What the command cannot tell: an agent session on the operator's machine commits under the operator's name (ruling 113). The test design lists it among the ways to a green result without judging.
- For the architect to confirm, and it stops nothing: the command asks `git`, whose data lies outside the product's folder, while `pyforge-pipeline-workbench:AD-56` has the folder read nothing outside it. It is written here as proposed. If the folder later moves without its history, the authors of its commits go with that history, and the architect says what then stands in their place.
