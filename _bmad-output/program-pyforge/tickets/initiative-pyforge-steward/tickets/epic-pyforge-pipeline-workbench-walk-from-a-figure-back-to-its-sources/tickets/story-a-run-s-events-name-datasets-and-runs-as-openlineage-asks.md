---
id: 4
type: story
title: "A run's events name datasets and runs as OpenLineage asks"
parent: epic-pyforge-pipeline-workbench-walk-from-a-figure-back-to-its-sources
covers: [DJKDRO-CAP-28, E29-L04]
invariants: [INV-24]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, docs/reference/library-llms-full.md]
after: [1]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run's events name datasets and runs as OpenLineage asks

## Description

The events that a run record turns into name each dataset by OpenLineage's rules and each run by the product's own id, so that two events about one dataset join.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of two events for one dataset and of the run's id pass; one function turns a run record into OpenLineage events, the same one that the evidence bundle uses (`pyforge-pipeline-workbench:AD-37`); a stored dataset is named by the install's address and by project and dataset, and an outside one by the naming rules of OpenLineage (E29-L04); each run is named by the product's own id, not by Kedro's run id; two events for one dataset carry the same name, so that they join; each event passes the standard's own schema, checked with no network; no event leaves from inside a run, and a job holds nothing with which to send one; a fact that was reported stands in the event as the answer to the open question on it says (INV-24); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-walk-from-a-figure-back-to-its-sources/epic-pyforge-pipeline-workbench-walk-from-a-figure-back-to-its-sources.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E29: Walk from a figure back to its sources, line 4
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-18`, `pyforge-pipeline-workbench:AD-37`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Extension points

## Notes

- Unknown: the architect says whether reported runs are sent and how an event marks a reported fact
- `E08` builds the function that turns a run record into events. Where it already does all of this, the revisit of Story 195.1 folds this Story into the next one, because a test that passes before the change is no proof.
