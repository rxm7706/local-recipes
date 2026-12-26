---
id: 12
type: story
title: "People change a parameter, run and find the result without help"
parent: epic-pyforge-pipeline-workbench-start-a-run-from-a-typed-form
covers: [PPLWKB-CAP-11, E03-M1, E03-M3]
okrs: [OKR-3, OKR-13]
invariants: [INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [5, 6, 7, 8, 9, 10, 11]
refined: false
hitl: true
risk: medium
flag-exempt: planning-ledger-only   # a person's act, which changes no code
---

# People change a parameter, run and find the result without help

## Description

Watched people who have not seen the console change a parameter, start a run and find what it made, and others walk the pages of this epic by keyboard and by screen reader. The record says what they could do.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test and changes no code, because it is a person's act; a fault that it finds gets a Story of its own, with its test. A signed record of watched sessions with 10 people, at least two of them by keyboard only and one with a screen reader, says how many changed a parameter, ran and found the result within 5 minutes, less the time the pipeline and its first install take, with no help, beside the bands of OKR-3 (E03-M1) and the bar of 8 of 10 for the task (OKR-13, E03-M3; bands proposed); the first rounds use people of the estate, and their results do not count for OKR-3; while the estate is the only user, what the sessions show is a finding and fails no build; walks with NVDA in Firefox and with VoiceOver in Safari (proposed), and a keyboard walk, finish every step on every page of this epic, and the scan finds nothing in either theme; each walk leaves a signed record with its commit, date, pages and result, and none names a fault that is still open (gate `QG-006`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-start-a-run-from-a-typed-form/epic-pyforge-pipeline-workbench-start-a-run-from-a-typed-form.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the rows OKR-3 and OKR-13 and What counts while the estate is the only user
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Testing with Outside People
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Accessibility Floor
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-006`

## Notes

- Unknown: the product manager says which epic counts the design's task of fixing a refused run
