---
id: 10
type: story
title: "A week of the reference project's runs stands beside the project's own count"
parent: epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere
covers: [PPLWKB-CAP-8, E16-M1]
okrs: [OKR-11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [6, 7, 8, '174.23', '174.33']
refined: true
hitl: true
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A week of the reference project's runs stands beside the project's own count

## Description

The keeper of the reference project lets a week pass and reads the runs that the service holds beside the project's own count of them. The share of its runs that are on record then stands as a figure, whoever started them. The weekly job is run once on the operator's machine in that week, and its run on GitHub's runner is not counted.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. A test of the weekly check, given runs counted and runs on record, passes; before the week begins atlas has landed its two Stories, the reporting hook in the project's lock and settings, and the counter, a hook of atlas's own that adds one line to a file at the start of each run and uses nothing of the product (rulings 105 and 106); runs of the reference project from a terminal, from an agent's tool and from its weekly job, run once on the operator's machine in that week, all stand in one list, each marked as reported; the job's runs on GitHub's runner stand in neither count, and the record says so; when the week ends, the weekly check records which share of the runs that the project counted without the product's hook is on record, with both counts, the commit and the dates (the band of OKR-11 is proposed); the keeper records for each run of that week that failed or ran long whether the hook was the cause, and the count of runs that failed or ended more than 5 seconds (proposed) later because of it is 0; the counts, the dates and the keeper's entries stand in one signed record in `evidence/<commit>/reviews/` of the product's folder, which the operator commits (ruling 113), on which `pixi run check-record`, the command of 174.33, exits 0; the diff of this Story changes no file of `pyforge-atlas`; the weekly check is a program in the product's folder, and it reads the project's own count as a file that it is given; the token of the reference project stands in no tracked file and in no recorded result; `pixi run test 177.10`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E16: Record a run started elsewhere, and section OKRs, OKR-11 with its counter-metric
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Deferred decisions and risks, the row Who counts the runs for Runs on record
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section The reference project
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario P1-002, and the row of OKR-11 under Measures
- ticket — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Boundaries, the touch point `pyforge-atlas`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 51

## Notes

- Unknown: The keeper of the reference project: the measured week begins once atlas's Stories 60.1 and 60.2 have landed; say when it begins.
- needs: atlas:60.*
- The hook in the lock and settings of `pyforge-atlas` is a change of atlas's own, in atlas's initiative; this Story reads its result and changes no line there. The service of the week is the one that 174.23 starts.
- Stories of other epics that this one names: 174.23, *The root step starts each part of the service under an account of its own*.
