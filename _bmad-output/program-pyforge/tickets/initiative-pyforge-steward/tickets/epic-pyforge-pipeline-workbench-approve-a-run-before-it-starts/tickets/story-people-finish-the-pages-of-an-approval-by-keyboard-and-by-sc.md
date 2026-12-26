---
id: 9
type: story
title: "People finish the pages of an approval by keyboard and by screen reader"
parent: epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts
covers: [DJKDRO-CAP-11]
invariants: [INV-19, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [4, 5, 6, 7, 8]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# People finish the pages of an approval by keyboard and by screen reader

## Description

People walk every page of this epic by keyboard and by screen reader and sign the record, and what they find is fixed.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a walk finds a fault, and each fault is fixed here and gets a test; the tests of `P0-003` for the epic's pages stay green; the pages are `Waiting for you`, the page of one request, the part of the project settings that says which runs wait, the run's page while it waits and after a no, and the receipt of an approved run; the scan of each, in both themes, finds nothing (INV-19); a keyboard walk through each ends, and a screen-reader walk is made on both pairs of the test design, and every step can be finished, the fresh sign-in included; each walk leaves a signed record with commit, date, pages and result, and none names a failure (`QG-006`); each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts/epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-19
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0-003, and Exit Criteria, gate QG-006
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Accessibility Floor
