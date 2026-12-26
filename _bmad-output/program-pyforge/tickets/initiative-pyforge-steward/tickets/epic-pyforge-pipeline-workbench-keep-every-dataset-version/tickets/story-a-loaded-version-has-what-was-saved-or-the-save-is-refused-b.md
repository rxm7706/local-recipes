---
id: 7
type: story
title: "A loaded version has what was saved, or the save is refused by column"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [DJKDRO-CAP-10, DJKDRO-CAP-18, E04-L07, E04-L08]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md]
after: [5]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A loaded version has what was saved, or the save is refused by column

## Description

A project that loads a version gets back the values, the order, the names, the types and the missing values that it saved. Where the store cannot give a column back unchanged, it refuses the save and names the column.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a typed round trip and of each refused column pass (this Story's part of `P0-006`); a generated test over every type on the store's list gives back the saved values, row order, column names, column order, types and missing values, with not-a-number and missing kept apart (E04-L07); it passes with pandas 2 and pandas 3, and under each of Kedro's three runners; the column descriptor and the canonical rows are written down as `columns.schema.json` (`pyforge-pipeline-workbench:AD-33`); a column of a type that is not on the list, two columns of one name, a name that is neither text nor a whole number and text with a zero character are each refused, and the refusal names the column and one next act (E04-L08, INV-30); a mixed-type table of 100,000 rows (proposed; the store trial sets the size) comes back with the same values, row order, column names and types; where the registry names a flag for keeping rows in PostgreSQL, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, Done when, and lines 7 and 8
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-33`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Explicitly deferred decisions, the row on the closed list of logical types
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-006`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Repeat: E04, E05, E07, E17

## Notes

- Unknown: the epic's owner says the closed list of logical types, whether polars stands beside pandas and whether an index that is not a range is kept, once the store trial ends
