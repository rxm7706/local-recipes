---
id: 3
type: story
title: "The store trial says what rows cost and which values come back changed"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [DJKDRO-CAP-18, REPEAT-R02]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [2]
refined: false
hitl: true
risk: high
flag-exempt: standalone-product
---

# The store trial says what rows cost and which values come back changed

## Description

The store trial runs on the first form of the row path. A results file in the product's folder gives the measured value and pass or fail for each row of the trial, and a person reads it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the trial's harness pass: a planted slow save, a planted changed value and a planted partial part are each reported as failed (this Story's part of `P0-006`); tables of 10,000, 100,000 and 1,000,000 rows, whose columns hold not-a-number, infinities and missing values, are saved and loaded from an ordinary and a generator node, under all three of Kedro's runners, alone and four at once; both private places that `pyforge-pipeline-workbench:AD-20` names are listened to, and the results say which hears every finished node; then each failure case of the spine's *The store trial* runs, one at a time; the results give for each row of the test design's store-trial table its measured value, its pass line (proposed) and pass or fail, and for the killed gateway the result against the pass line that the test design proposes; they propose, from the three sizes, at which dataset sizes a save warns and refuses (`E04` line 15); they name the commit and the lock digest of the release under test, and no person and no machine; the whole trial runs on the virtual machine alone, marked disposable, and never on the workstation; every sample of this Story that fills a disk, floods, forks, kills, reads the host or reaches outside runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, the Releases table, the row Repeat
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, line 15
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What must be proved first, *The store trial*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Dependencies & Test Blockers, *The trials: pass line, fail line, what falls*, *Store trial*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-19` and `pyforge-pipeline-workbench:AD-20`

## Notes

- Unknown: the architect says how the trial tries a replay before `E07` has built one, since the trial comes before `E04`
- The thresholds are the ones that the spine and the test design mark *proposed*; this Story sets no new one.
