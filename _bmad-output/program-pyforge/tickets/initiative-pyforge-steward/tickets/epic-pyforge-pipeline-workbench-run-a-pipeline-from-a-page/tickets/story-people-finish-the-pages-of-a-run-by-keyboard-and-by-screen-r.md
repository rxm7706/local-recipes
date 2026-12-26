---
id: 22
type: story
title: "People finish the pages of a run by keyboard"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-11]
invariants: [INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/receipt.html]
after: [6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
refined: true
hitl: true
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# People finish the pages of a run by keyboard

## Description

Every step on the pages of a run can be finished by keyboard. People walk the pages by keyboard and sign the record, and what they find is fixed here. The walk by screen reader is waived for release Run (ruling 109).

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a walk finds a fault, and each fault that a walk finds gets a test (this Story's part of `P0-003`); on every page of this epic and on the page of a reported run, the scan finds nothing in either theme, and a keyboard walk finishes every step (INV-19); the walks with NVDA and with VoiceOver, and with them the listener's naming of the node that failed and why, are waived for release Run under ruling 109 and are due at release Watch; the keyboard walk leaves a signed record in `evidence/<commit>/reviews/` of the product's folder, which the operator commits (ruling 113), with its commit, date, pages and result, and it names no fault that is still open (gate `QG-006`); the pages work with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; `pixi run check-record`, the command of 174.33, exits 0 on the record of the walk; `pixi run test`, the task of 174.1 in the product's folder, exits 0 at the commit that the record names; once a fault has given this Story a test, `pixi run test 176.22` exits 0 too, and a run that then collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-19, and section The bar for the interface
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-18` and `pyforge-pipeline-workbench:AD-51`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-003`, and section NFR Test Coverage Plan, Interface and access, and section Exit Criteria, `QG-006`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, sections Components and Colors
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections State Patterns and Accessibility Floor
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/receipt.html, states `succeeded` and `reported`

## Notes

- Unknown: The operator says who walks the pages of a run by keyboard, and signs the record.
- Each fault that is found gets a test. The watched session on the two kinds of run is 176.23, *People say what the service did not check of a reported run*.
- Decision: 2026-12-25 — ruling 109 of `docs/dreams/pyforge-pipeline-workbench.md`: "No screen-reader walk in release Run; dated waiver, due at the next release." The operator owns the waiver; its reason, in the lead session's reading of the answer, is that the operator has no Windows or Mac machine to walk on in release Run; it expires at release Watch. The question about the two machines has left the Unknown line.
