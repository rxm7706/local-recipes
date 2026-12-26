---
id: 23
type: story
title: "People say what the service did not check of a reported run"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-8, E16-M2]
okrs: [OKR-13]
invariants: [INV-24]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/receipt.html]
after: [22, '177.11']
refined: true
hitl: true
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# People say what the service did not check of a reported run

## Description

In watched sessions people get one run that was made here and one that reported itself, and say without help what the service did not check of the second. A signed record gives the count of those who did.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a session finds a fault, and each fault that a session finds gets a test (this Story's part of `P0-004`); a page that a fix changes passes the scan in both themes and the keyboard walk, works with scripts off, sends no request to another origin and passes the build check on the tokens; in watched sessions people get one run made here and one reported run, with no help, and a person passes by saying what the service did not check of the reported run, and fails by saying that they would sign for it (INV-24); a signed record in `evidence/<commit>/reviews/` of the product's folder, which the operator commits (ruling 113), with commit, date, pages and result says how many people took part, how many passed and whether that is 8 of 10 (OKR-13, band proposed), which is a finding and no grade while the estate is the only user; `pixi run check-record`, the command of 174.33, exits 0 on that record; `pixi run test`, the task of 174.1 in the product's folder, exits 0 at the commit that the record names; once a fault has given this Story a test, `pixi run test 176.23` exits 0 too, and a run that then collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, OKR-13, and section Invariants, INV-24
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-18` and `pyforge-pipeline-workbench:AD-51`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-004`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, sections Components and Colors
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections State Patterns and Testing with Outside People
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/receipt.html, states `succeeded` and `reported`

## Notes

- Unknown: The operator says who takes part in the watched sessions, and signs the record.
- The task is the design's *Tell a run made here from a reported one*. It needs both kinds of page, so it stands here and not in Epic 177, and it comes after the walks, so that people see pages whose faults are fixed.
