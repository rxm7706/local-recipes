---
id: 6
type: story
title: "A team's dashboard keeps answering while its dataset is written, and its figures lead back to their runs"
parent: epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools
covers: [PPLWKB-CAP-34, E13-M1]
okrs: [OKR-14]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [2, 3, 5]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product
---

# A team's dashboard keeps answering while its dataset is written, and its figures lead back to their runs

## Description

A person holds a dashboard of a reporting tool on a published dataset that is kept as rows while a run writes it again, and people find the run behind five of its figures. What they find is fixed in this Story.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a session finds a fault, and each fix made here comes with a test; a reporting tool that holds a reader role shows a dashboard on a published dataset that is kept as rows while a run writes that dataset again, and the record names its project: the reference project only if its keeper has had a dataset of it kept as rows, which no Story does (PRD, section Scope and non-goals: none needs rows today); the dashboard keeps answering all the way and then shows the new version; the record names the tool, its version and the commit of the release under test; a signed record of watched sessions with five figures, with commit, date and result, gives the minutes from a figure on the tool's dashboard to the run that made it, beside the bands of OKR-14 (proposed) (E13-M1); while the estate is the only user, what the sessions show is a finding and fails no build; the record names no person and no machine; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools/epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E13: Read the ledger from reporting tools, *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the row OKR-14 and *What counts while the estate is the only user*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Testing with Outside People

## Notes

- Unknown: the product manager says how a person gets from a figure on another tool's dashboard to the run that made it
