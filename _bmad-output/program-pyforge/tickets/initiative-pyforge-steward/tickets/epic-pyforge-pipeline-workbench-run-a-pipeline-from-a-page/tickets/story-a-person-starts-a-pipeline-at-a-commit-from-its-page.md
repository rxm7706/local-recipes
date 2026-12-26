---
id: 3
type: story
title: "A person starts a pipeline at a commit from its page"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-5, DJKDRO-CAP-11, E01-L02, E01-L03]
invariants: [INV-1, INV-2, INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/run-form.html]
after: [2]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A person starts a pipeline at a commit from its page

## Description

A person opens a pipeline's form from the small page of its project, which the list of projects leads to, sees the commit that it will use, and presses Run. The service reads the project in a container of its own and fixes the commit before the run waits or queues.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the form, of the operation that reads a branch or a tag and of a second press pass (this Story's part of `P0-024`, `P0-025` and `P1-031`); the cases on a fixed request and on the check job, which 174.17 and 174.15 built, stay green; a person reaches the form of a pipeline from *Projects* through the tab Pipelines of its project, which joins the row of 177.5 here and lists the pipelines of the newest commit read, picks a commit, presses Run and gets the run's address; a request that names a branch or a tag is resolved to a full commit id before the run waits or queues, and after the branch has moved the run still uses the old commit; an operation reads a branch or a tag and answers with its commit, and the form shows that commit; the pipelines and parameters on the form were read in a container, in the project's own environment: a sample whose import writes a marker leaves it in the container only, and Kedro is absent from the loaded modules of each service process (INV-1); the values that the job gets equal those of the stored fixed request (INV-2), which is the proof of its clause on parameters (ruling 101); a request that carries parameter values is refused, because they come with release Watch; a second press after a lost answer returns the same run; each state of the form that this Story has, ready, no parameters, reading a commit, the branch moved, the project cannot be read and no answer from the service, shows the words and actions of `EXPERIENCE.md`; `pixi run test 176.3`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there; reading a branch or a tag for the form, and asking for a run, answer `capability_off` while the flag `run-here` is off (ruling 82); the scan of the page, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, lines 2 and 3, and section Invariants, INV-2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-6`, `pyforge-pipeline-workbench:AD-11`, `pyforge-pipeline-workbench:AD-14`, `pyforge-pipeline-workbench:AD-15` and `pyforge-pipeline-workbench:AD-47`, and section A run, end to end
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-024`, `P0-025` and `P1-031`, and section Invariant coverage map
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Component Patterns, State Patterns and Fill in a typed form
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/run-form.html, states `ready`, `empty`, `reading`, `moved`, `unreadable` and `lost`

## Notes

- The form is reached from *Projects* through the small page that a project has in release Run, because the full page of one project comes with `E03`. The route is the design's proposal; the designer settles it when the sketch is redrawn (ruling 46).
- Stories of other epics that this one names: 174.17, *A requested run is fixed first, and then claimed by memory*; 174.15, *A check job says what a project holds, and the service loads none of it*.
- Check beyond the criteria: an owner-set variable that changes after the request does not reach the run, which gets the value that was fixed (source: test design, `P0-025`; `pyforge-pipeline-workbench:AD-15`).
