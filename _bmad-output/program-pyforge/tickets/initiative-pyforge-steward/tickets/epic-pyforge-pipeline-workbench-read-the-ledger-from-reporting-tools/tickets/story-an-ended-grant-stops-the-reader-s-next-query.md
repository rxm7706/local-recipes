---
id: 5
type: story
title: "An ended grant stops the reader's next query"
parent: epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools
covers: [DJKDRO-CAP-34, E13-L06]
invariants: [INV-7]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [4]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# An ended grant stops the reader's next query

## Description

WHEN a grant ends, the database refuses that reader's next query, on a connection that is already open too.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a grant that ends while a tool is connected pass; a reader role holds an open connection and has read its view; the grant of its holder is ended, and the next query on the same connection is refused; a new connection with that role is refused the view too; a grant that ends for a person, for a group and for a project each stops the reader in this way; the right of the role changes in the operation that ends the grant, and the audit record holds both; the other readers of the same view go on reading; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools/epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E13: Read the ledger from reporting tools, line 6
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E05: Give each person the access they need, *Done when* and line 5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-36`, `pyforge-pipeline-workbench:AD-43`, `pyforge-pipeline-workbench:AD-44`

## Notes

- Unknown: the architect says when a reader's role learns that its holder left a group at the identity provider: the service reads groups again on a request to it, and a query on the database is none
