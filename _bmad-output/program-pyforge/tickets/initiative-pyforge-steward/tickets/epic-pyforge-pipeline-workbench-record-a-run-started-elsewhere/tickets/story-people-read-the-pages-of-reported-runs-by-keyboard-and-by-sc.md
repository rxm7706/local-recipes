---
id: 11
type: story
title: "People read the pages of reported runs by keyboard"
parent: epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere
covers: [PPLWKB-CAP-11]
invariants: [INV-19, INV-24]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [6, 7, 9, "174.33"]
refined: true
hitl: true
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# People read the pages of reported runs by keyboard

## Description

People walk the list of runs, the page of a reported run, the Access page and the small page of a project by keyboard, and sign the record. What they find is fixed in this Story. The walk by screen reader is waived for release Run (ruling 109).

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a walk or the scan finds a fault, and each fault is fixed here and gets a test; the tests of `P0-003` for these pages stay green; the scan of Runs, of a reported run, of Access and of a project's small page finds nothing in both themes, and the keyboard walk of the four ends; the screen-reader walks with NVDA and with VoiceOver are waived for release Run under ruling 109, and with them what the listener was to say, the node that failed and why and which facts of a reported run the service checked and which it was only told (INV-24); all of it is due at release Watch; the keyboard walk leaves a signed record in `evidence/<commit>/reviews/` of the product's folder, which the operator commits (ruling 113), with its commit, date, pages and result (INV-19); each page works with scripts off, live updates excepted, and no request leaves for another origin; the build check on the tokens passes; `pixi run check-record`, the command of 174.33, exits 0 on the record of the walk; `pixi run test`, the task of 174.1 in the product's folder, exits 0 at the commit that the record names; once a fault has given this Story a test, `pixi run test 177.11` exits 0 too, and a run that then collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants (INV-19 and INV-24), and section OKRs, The bar for the interface
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-51`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario P0-003, the section Interface and access, and gate QG-006
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Accessibility Floor
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Colors

## Notes

- Unknown: The operator says who walks the pages of reported runs by keyboard, and signs the record.
- Decision: 2026-12-25 — ruling 109 of `docs/dreams/pyforge-pipeline-workbench.md`: "No screen-reader walk in release Run; dated waiver, due at the next release." The operator owns the waiver; its reason, in the lead session's reading of the answer, is that the operator has no Windows or Mac machine to walk on in release Run; it expires at release Watch. The question about the two machines has left the Unknown line.
