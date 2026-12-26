---
id: 10
type: story
title: "A run whose process is gone reaches its true end, whatever was killed"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-5, E01-M2]
okrs: [OKR-5]
invariants: [INV-6]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html]
after: [5]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run whose process is gone reaches its true end, whatever was killed

## Description

Whichever is killed, the runner, its container, the supervisor or the machine, the run reaches its true end state once the service is up. While the supervisor is silent, the page gives a run's state only with the time at which it was last known.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the machine kill, of the record of the kill test and of the words "as of" pass; the cases of `P1-003` and `P0-020` that 174.20 built stay green; with the runner, the container, the supervisor and then the container, and the machine killed in turn, the page and the API show an end state within the Passable band of OKR-5 (proposed), counted from when the service is up (INV-6); a run whose container is gone and left no exit record reads Lost, with the time when it was last seen and the time when it was declared lost; a run that exits with code zero before its pipeline has ended reads Failed, with the reason `ended_early`; when the last heartbeat of the supervisor is over 30 seconds old, the page says "as of" that time and no longer Running alone; the kill test records the longest time that a run whose container was killed still showed `running`; a person or a session starts it by hand on the disposable machine until the estate has a runner of its own there (rulings 48, 59 and 60), and no scheduled job and no self-hosted runner is set up for it here; every sample of this Story that kills a process, a container or a machine runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; on the disposable machine, `pixi run test-machine 176.10`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there; the scan of the page, in both themes, finds nothing; the keyboard walk ends; the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-6, and section OKRs, OKR-5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-11` and `pyforge-pipeline-workbench:AD-17`, and section Repair, and section Run states
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-020` and `P1-003`, and section NFR Test Coverage Plan, the measure of OKR-5
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Component Patterns and State Patterns
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html, state `lost`

## Notes

- New against 174.20, which built the repair table: the measure of the kill test, the kill of the engine and of the host, and the words "as of" on the page when the heartbeat is old.
- No sketch shows an old heartbeat: the words are those of `pyforge-pipeline-workbench:AD-17` and of EXPERIENCE.md, State Patterns. The state `lost` of `watch.html` shows a browser that lost its connection, not a run that is Lost.
- Stories of other epics that this one names: 174.20, *A run's end comes from its container, and a killed run gets an end state*.
- Check beyond the criteria: a run that was claimed and whose hello nobody acknowledged is started once more, and no project code has run before that (source: test design, `P1-003`; the spine, Repair; `pyforge-pipeline-workbench:AD-11`).
- Of the six seams of `pyforge-pipeline-workbench:AD-72` (ruling 81) this Story needs the named failure points in the supervisor and the gateway. Which Story builds which is the product owner's reading.
