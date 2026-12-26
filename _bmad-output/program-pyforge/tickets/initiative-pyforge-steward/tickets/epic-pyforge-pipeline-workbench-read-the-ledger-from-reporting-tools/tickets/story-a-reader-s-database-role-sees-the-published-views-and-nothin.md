---
id: 4
type: story
title: "A reader's database role sees the published views and nothing else"
parent: epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools
covers: [PPLWKB-CAP-34, E13-L05]
invariants: [INV-7, INV-14]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A reader's database role sees the published views and nothing else

## Description

A command on the machine makes a PostgreSQL role for one grant holder, and that role reads the published views its holder may see and nothing else in the database.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a reader role that reaches for the store's own tables, for the service's tables and for another project's view pass; a command on the machine makes a PostgreSQL role for one grant holder and leaves an audit event; that role reads the published views of the datasets on which its holder holds a grant; it is refused the ledger, the row tables, the service's tables and each view of a dataset on which its holder holds none (INV-7, INV-14); the role can write, change and create nothing; granting a right changes the right of the holder's role in the same operation; no role, password or connection string stands in a log, a page or a run record; where the registry names a flag for a reader role, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools/epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E13: Read the ledger from reporting tools, line 5
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-7 and INV-14
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-36`, `pyforge-pipeline-workbench:AD-44`, `pyforge-pipeline-workbench:AD-59`

## Notes

- Unknown: the architect says how a reporting tool on another machine reaches the database, which the spine has listen on a local socket, and how that connection is protected
