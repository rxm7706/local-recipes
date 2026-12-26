---
id: 15
type: story
title: "People finish the pages of the install by keyboard"
parent: epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in
covers: [DJKDRO-CAP-11]
invariants: [INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [10, 11, 12, 13, 14]
refined: true
hitl: true
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# People finish the pages of the install by keyboard

## Description

People walk every page of the install by keyboard and sign the record, and what they find is fixed. Every step on those pages can be finished by keyboard (INV-19). Whether each can be finished by screen reader is not checked in release Run, because that walk is waived (ruling 109).

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a walk finds a fault, and each fault is fixed here and gets a test; the tests of `P0-003` for the epic's pages stay green; the pages are sign-in, 'Not here', set-up, Your page, the list of projects, the form that registers one, and the label at the foot of every page of a trial install; the scan of each, in both themes, finds nothing (INV-19); a keyboard walk through each ends, with focus in the design's order, from the skip link to the page in reading order, and no trap; the screen-reader walks with NVDA and with VoiceOver are waived for release Run under ruling 109 and are due at release Watch; the keyboard walk leaves a signed record in `evidence/<commit>/reviews/` of the product's folder, which the operator commits (ruling 113), with commit, date, pages and result, and it names no failure (`QG-006`); every page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; `pixi run check-record`, the command of 174.33, exits 0 on the record of the walk; `pixi run test`, the task of 174.1 in the product's folder, exits 0 at the commit that the record names; once a fault has given this Story a test, `pixi run test 175.15` exits 0 too, and a run that then collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-19
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0, row P0-003
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section NFR Test Coverage Plan, Interface and access, and Exit Criteria, gate QG-006
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Accessibility Floor
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Colors

## Notes

- Unknown: The operator says who walks the pages of the install by keyboard, and signs the record.
- Decision: 2026-12-25 — ruling 109 of `docs/dreams/pyforge-pipeline-workbench.md`: "No screen-reader walk in release Run; dated waiver, due at the next release." The operator owns the waiver; its reason, in the lead session's reading of the answer, is that the operator has no Windows or Mac machine to walk on in release Run; it expires at release Watch. The question about the two machines has left the Unknown line.
