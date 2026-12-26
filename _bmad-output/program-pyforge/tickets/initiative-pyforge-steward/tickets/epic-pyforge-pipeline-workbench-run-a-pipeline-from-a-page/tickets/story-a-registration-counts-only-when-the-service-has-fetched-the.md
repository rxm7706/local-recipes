---
id: 1
type: story
title: "A registration counts only when the service has fetched the project"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-5, DJKDRO-CAP-6, DJKDRO-CAP-10, E01-L01, E01-L04, E01-L16]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: ['174.30', '175.7', '175.8', '177.5']
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A registration counts only when the service has fetched the project

## Description

A person registers a project, and the service accepts it only after it has fetched the repository once. An address that nobody can read or that is outside the rules, and a directory that leads out of the checkout, are each refused with the reason.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the fetch at registration, with each refused address and the link that leads out, pass (this Story's part of `P0-015`); the cases of `P0-015` at a fetch, which 174.13 built, stay green; an address that the service could fetch once becomes a registered project; an address that nobody can read is refused, and no project stands in the list for it; a repository whose project directory is a link that points outside the checkout is refused, and so is a project directory given as a path that leads out of the checkout; a file address, a private network address and an address on a host that no administrator listed are each refused, and so is one that is neither HTTPS nor SSH; each of these refusals gives its code, the reason and one next act, on the page and in the API (INV-30); the Story writes into the folder's `README.md`, for each success that Epic 176 covers, the command and the exit code that prove it; a project that was registered before the service could fetch it, and whose repository cannot be fetched, stays in the list, marked 'Not read yet' with the reason, its reported runs stay and go on arriving, and no run starts here until a fetch has worked; for such a project the service tries once when the release with `E01` first starts, and again when someone asks (ruling 92); every sample of this Story that tries to reach a host that nobody listed runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 78); on the disposable machine, `pixi run test-machine 176.1`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there; the scan of the page, in both themes, finds nothing; the keyboard walk ends; the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, lines 1, 4 and 16
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-6`, `pyforge-pipeline-workbench:AD-46` and `pyforge-pipeline-workbench:AD-47`, and section Before the first run
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-015`, and section QA Infrastructure Setup (Pre-Implementation), the hostile-project suite
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Information Architecture and State Patterns
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, state `register`
- ticket — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Constraints, the one on the command and the exit code of a `DJKDRO` success

## Notes

- The designer redraws the sketches that the epic names when the epic is taken up (ruling 46); until then the text of `EXPERIENCE.md` wins. From this Story on a project that somebody registers stands in the list only after the fetch, so the check of 175.7 that says otherwise is rewritten here.
- The contracts that the spine gives to `E01` stand since Epic 174: `job-spec.schema.json` and `door.openapi.json` (174.11), `environment-key.md` (174.14), `snapshot.schema.json` and `plan.schema.json` (174.15), `fixed-request.schema.json` (174.17), the `executor` protocol (174.8) and the record of a run made here (174.20). A Story of this epic that changes one changes its file.
- Stories of other epics that this one names: 174.13, *A commit of a listed branch is fetched in a job and kept for one project*; 175.7, *An administrator registers a project on a page, and nobody else can*; 174.11, *A job speaks to the service through one door, under checked names*; 174.14, *A package lock becomes an environment that belongs to one project*; 174.15, *A check job says what a project holds, and the service loads none of it*; 174.17, *A requested run is fixed first, and then claimed by memory*; 174.8, *A job runs in a sealed container and is stopped at its limits*; 174.20, *A run's end comes from its container, and a killed run gets an end state*.
- Check beyond the criteria: an SSH host whose key has changed since it was listed is refused (source: test design, `P0-015` and the hostile case `repository`; `pyforge-pipeline-workbench:AD-46`).
