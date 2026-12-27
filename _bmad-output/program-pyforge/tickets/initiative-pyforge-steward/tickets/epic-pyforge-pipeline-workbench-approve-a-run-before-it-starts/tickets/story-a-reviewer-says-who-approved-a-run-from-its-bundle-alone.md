---
id: 10
type: story
title: "A reviewer says who approved a run from its bundle alone"
parent: epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts
covers: [PPLWKB-CAP-24, E09-M1]
okrs: [OKR-6]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [8, 9]
refined: false
hitl: true
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A reviewer says who approved a run from its bundle alone

## Description

A reviewer who had no part in an approved run gets only its bundle and answers the five questions, who approved included. The minutes go on record.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless the session finds a fault, and each fix made here comes with a test; a reviewer who had no part in an approved run gets only its bundle and is asked who asked, who approved, what code, what data and what changed; a signed record with commit, date, bundle and result gives the minutes beside the bands of OKR-6 (proposed) (E09-M1), and names no person; while the estate is the only user the result is a finding and fails no build; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts/epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the row OKR-6 and What counts while the estate is the only user
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Measures

## Notes

- Unknown: the product manager says whether this is a session of its own or waits for the yearly one of OKR-6; the operator says who the reviewer is
