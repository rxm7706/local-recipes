---
id: 30
type: story
title: "Both trials are read, and each failed row has its replacement"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R25, TRIAL-R25.2, TRIAL-R26]
invariants: [INV-4, INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md]
after: [28, 29]
refined: true
hitl: true
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md", "docs/dreams/pyforge-pipeline-workbench.md"]
flag-exempt: planning-ledger-only   # it changes the spine, the PRD and tickets, and no code
---

# Both trials are read, and each failed row has its replacement

## Description

The operator reads each row of both trials and decides what falls where a row failed. The spine, the PRD and each Story that rests on a changed decision are then brought to match, before anything else of release Run is built.

## Requirements

Verify: It adds no test: it changes the spine, the PRD, tickets and, where ruling 10 comes back, the Dream, and no code. Each failed row of `containment-trial.md` and of `reference-run.md` has the operator's decision with its date, and the spine's decision that the row names reads as the replacement and no longer as before; where no row failed, the spine says that both trials have been read and passed; the PRD's `E01` line 6 and its run states say whether the run engine can read how much disk a run uses; each Story that rests on a changed decision has been written again before its build, with the decision on its ticket's memlog, and none still rests on the old text; a row that failed by a fault of the code, and each replacement that changes what this epic has built, gets a Story of its own here, which this Story names in its `after`: that Story mends or builds, and a person then runs the row again on each host on which it runs; this Story ends only when each row of both files reads pass, or is a miss that gate `QG-008` allows, or when the stop rule of ruling 43 holds; if the time from claim to first node was over 60 seconds at the 95th percentile, ruling 10 has gone back to the operator with the figures, and the answer stands in the Dream as a ruling; the estimate for Run stands beside the size above which the operator cuts Run (ruling 36), and the disk size of the reference machine is set (ruling 35); no replacement gives project code a credential of the service, or a run a way past a limit that INV-5 and line 6 of `E01` hold it to (INV-4, INV-5); if a run cannot be isolated on one machine, the stop rule of ruling 43 holds instead, and the record ships alone; the operator has said "continue" in a signed record, `evidence/trials/reading.md` of the product's folder, which gives for each failed row the decision and its date; `pixi run check-record`, the command of 174.33, exits 0 on that record and, now without `--rows`, on both trial files, so that no failure in them is still open; no Story that waits for this one starts before

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 6; section Shared nouns and seams, the states of a run; section Deferred decisions and risks, *Decisions someone must take*; and section Invariants, INV-4 and INV-5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What must be proved first, the last two columns of both trials, and section Explicitly deferred decisions
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Dependencies & Test Blockers, *The trials: pass line, fail line, what falls*, the columns *Falls, then*
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 10, 35, 36, 43 and 55
- ticket — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Notes, the open questions on `pyforge-pipeline-workbench`

## Notes

- Unknown: The operator reads each row of both trials, decides each failed one, sets the size above which release Run is cut, and says whether to continue.
- Operator, ruling 36, on the size at which Run is cut: "Set it with the estimate"
- This is the Story that reads the trials. It changes the spine, the PRD, tickets and, where ruling 10 comes back, the Dream, and no code. It waits for no answer, because it produces three that the ticket asks for: whether the run engine can read how much disk a run uses, what follows if a container costs too much (ruling 10), and above which size Run is cut (ruling 36).
- Check beyond the criteria: each row that the spine puts off until a trial ends has its answer or a new date (source: the spine, section Explicitly deferred decisions).
