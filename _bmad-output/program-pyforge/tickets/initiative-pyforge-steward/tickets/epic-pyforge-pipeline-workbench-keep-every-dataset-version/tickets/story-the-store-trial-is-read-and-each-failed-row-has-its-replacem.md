---
id: 4
type: story
title: "The store trial is read, and each failed row has its replacement"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [DJKDRO-CAP-18, REPEAT-R03]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md]
after: [3]
refined: false
hitl: true
risk: high
flag-exempt: planning-ledger-only
---

# The store trial is read, and each failed row has its replacement

## Description

The operator reads each row of the store trial and decides what falls where a row failed. The spine, the PRD and each Story that rests on a changed decision are brought to match before the rest of release Repeat is built.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. It adds no test: a person reads the results and changes the spine, the PRD and tickets, and no code. Each failed row of the store trial has the operator's decision with its date, and the spine's decision that the row names reads as the replacement and no longer as before; where no row failed, the spine says that the trial has been read and passed; if the save was too slow or held another door too long, the operator was asked whether `E15` moves before `E07`, and the answer stands in the Dream as a ruling; the closed list of logical types, polars beside pandas, an index that is not a range, the sizes at which rows warn and refuse and the partitions of the row table each have an answer or a new date (spine, *Explicitly deferred decisions*); each Story that rests on a changed decision has been written again before its build, with the decision on its epic's memlog; a person has said "continue" before any Story that waits for this one starts

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What must be proved first, *The store trial*, the columns *This falls* and *Then*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Explicitly deferred decisions
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Dependencies & Test Blockers, *Store trial*
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 20, 25, 27 and 55

## Notes

- It changes the spine, the PRD, tickets and, where the operator rules anew, the Dream, and no code.
- Operator, ruling 27, on `E04` in release Repeat: "Keep E04 in Repeat".
