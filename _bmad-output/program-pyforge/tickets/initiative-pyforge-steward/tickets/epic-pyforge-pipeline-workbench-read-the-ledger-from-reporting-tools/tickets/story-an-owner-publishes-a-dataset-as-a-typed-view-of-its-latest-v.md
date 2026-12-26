---
id: 1
type: story
title: "An owner publishes a dataset as a typed view of its latest version"
parent: epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools
covers: [DJKDRO-CAP-34, E13-L04]
invariants: [INV-7]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: ['204.1']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# An owner publishes a dataset as a typed view of its latest version

## Description

A published dataset stands in PostgreSQL as one view of its latest version, with that version's columns and types, so that a reporting tool reads it without knowing how the store keeps it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a first publication, of a version with a new column and of a replay after a publication pass; publishing a dataset is an operation of the service that leaves an audit event, and it makes one view for that dataset in the schema `published`, which the store owns; one view holds one dataset; the view holds the rows of the dataset's latest version, as many as the ledger row counts, with its column names, order and types; after a version that adds a column, the view shows the new column, taken from that version and from nowhere else (E13-L04); a version of a replay, a version of a failed run and a pending version never stand in a view (`E07` line 5, `pyforge-pipeline-workbench:AD-32`); a person with no grant on the project is refused to publish (INV-7); where the registry names a flag for publishing a dataset, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools/epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E13: Read the ledger from reporting tools, *Delivers* and line 4
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E07: Replay a run and see what changed, line 5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-32`, `pyforge-pipeline-workbench:AD-33`, `pyforge-pipeline-workbench:AD-36`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What the storage specification becomes, the row of typed views

## Notes

- Unknown: the product manager says who may publish a dataset and withdraw a publication, which datasets can be published, and whether a view names the run and version that it shows; the architect says how a view is built of a dataset that DuckLake holds
