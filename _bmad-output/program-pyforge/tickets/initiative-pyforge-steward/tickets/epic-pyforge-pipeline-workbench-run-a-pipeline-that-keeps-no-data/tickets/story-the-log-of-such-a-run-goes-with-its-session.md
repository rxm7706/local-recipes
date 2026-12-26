---
id: 7
type: story
title: "The log of such a run goes with its session"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data
covers: [DJKDRO-CAP-31, E31-L07]
invariants: [INV-12, INV-29]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [6]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The log of such a run goes with its session

## Description

The log of a run that keeps no data can be read while its session is open. It goes with the session, out of the database and out of every backup.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the log of such a run pass. While the session is open, a person with a grant reads the log on the run page, with the value of each stored secret masked (INV-12); the log is held in an unlogged table that is dropped with the session; after the session has ended, a search of the database for a marked line of the log finds nothing (E31-L07); a backup taken while the session is open holds no line of it, because the backup is told to leave unlogged data out; no file of the container's log is left on the host; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E31: Run a pipeline that keeps no data, line 7
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-41`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-23`
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-12

## Notes

- Needs the backup of `E21`, which the store's wait on Story 192.11 holds.
