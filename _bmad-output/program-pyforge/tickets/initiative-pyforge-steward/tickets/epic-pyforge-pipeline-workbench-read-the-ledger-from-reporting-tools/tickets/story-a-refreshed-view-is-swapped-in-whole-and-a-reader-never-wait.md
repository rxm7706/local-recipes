---
id: 2
type: story
title: "A refreshed view is swapped in whole, and a reader never waits or sees half"
parent: epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools
covers: [PPLWKB-CAP-34, E13-L03]
invariants: [INV-7]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A refreshed view is swapped in whole, and a reader never waits or sees half

## Description

For each new latest version the store builds the new view beside the old one, with its indexes and read rights, and puts it in the old one's place in one step.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a reader that queries without a pause while a view is swapped pass; a new latest version of a published dataset builds a second view beside the first, with its indexes and read rights, and gives it the first one's name in one transaction, with no act by a person; a reader that queries without a pause during the swap gets no error, and each answer holds wholly the old version or wholly the new one, never none and never a part; after the swap the same role reads the new version, with the same rights as before and no more; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools/epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E13: Read the ledger from reporting tools, line 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-36`

## Notes

- Unknown: the architect says which indexes a view has
