---
id: 13
type: story
title: "Three reviewers answer five questions from a bundle alone"
parent: epic-pyforge-pipeline-workbench-export-a-run-as-evidence
covers: [DJKDRO-CAP-22, E08-M1]
okrs: [OKR-6]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [12]
refined: false
hitl: true
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Three reviewers answer five questions from a bundle alone

## Description

Reviewers who had no part in a run get only its bundle and say who asked, who approved, what code, what data and what changed. The minutes go on record.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a session finds a fault, and each fix made here comes with a test; before the release that ships the bundle, 3 reviewers who had no part in the run each get only the bundle and are asked who asked, who approved, what code, what data and what changed; a signed record with commit, date, bundle and result gives the minutes of each reviewer beside the bands of OKR-6 (proposed) (E08-M1), and names no person; a question that a reviewer cannot answer from the bundle is named with the part that is missing; while the estate is the only user the result is a finding and fails no build; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-export-a-run-as-evidence/epic-pyforge-pipeline-workbench-export-a-run-as-evidence.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the row OKR-6 and What counts while the estate is the only user
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P2-001, and Measures
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Read a finished run as a receipt

## Notes

- Unknown: the operator says who the three reviewers are
