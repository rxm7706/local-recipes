---
id: 2
type: story
title: "An owner says on which branches a commit may run"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-6, DJKDRO-CAP-10, DJKDRO-CAP-11, E01-L16.2]
invariants: [INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An owner says on which branches a commit may run

## Description

An owner adds a branch to a project's list and takes one off, and only a commit of a listed branch runs. A commit of any other branch is refused with the reason, whichever way it was asked for.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of adding and removing a branch, and of a commit that a removed branch held, pass (this Story's part of `P0-016`); the cases of `P0-016` on the fetch, which 174.13 built, stay green; an account that may only start runs, made by the test suite, can neither add nor remove a branch, by any way in; a project that has just been registered lists its default branch alone; an owner adds a branch on the settings page, and a commit that only this branch holds then runs; the owner takes the branch off, and a new request for that commit is refused unless another listed branch held it; a commit of a branch that was never listed is refused, also when it is asked for by its id; a commit that was once fetched from a branch still runs after a force-push has taken it off, while that branch stays on the list; each refusal names the commit, says that it is on no branch that the project lists, and gives one next act, on the page and in the API (INV-30); `pixi run test 176.2`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there; adding a branch answers `capability_off` while the flag `project-setup` is off, and a branch can still be taken off then (ruling 82); the scan of the page, in both themes, finds nothing; the keyboard walk ends; the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31)

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 16, and section E05: Give each person the access they need, line 11
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-44` and `pyforge-pipeline-workbench:AD-46`, and section Run states
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-016`, and section QA Infrastructure Setup (Pre-Implementation), the hostile-project suite
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Information Architecture and State Patterns
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, state `psettings`

## Notes

- Stories of other epics that this one names: 174.13, *A commit of a listed branch is fetched in a job and kept for one project*.
- Check beyond the criteria: a branch that leaves the list while a run of its commit is `queued` ends that run as `cancelled` at the claim (source: `pyforge-pipeline-workbench:AD-15`; the spine, Run states).
