---
id: 11
type: story
title: "A run that floods the service is stopped, and the others go on"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-6, DJKDRO-CAP-10, E01-L18]
invariants: [INV-5, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html]
after: [5]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run that floods the service is stopped, and the others go on

## Description

A run that sends the service more log, files or events than its limits allow is stopped, and its page names the limit that it passed. The service and the other runs go on meanwhile.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the state `stopped` with the name of the quota on the page and in the API pass; the flood cases of `P1-010` that 174.22 built stay green; one sample for each quota of the door and of the log at which `pyforge-pipeline-workbench:AD-60` stops a run (values proposed), the written log, the kept files and the events among them, ends as `stopped`, and the page and the API name that quota (INV-5); the limit on rows is no part of this check, because a run can send none before `E04`; while each sample floods, another run saves its files and ends as `succeeded`, and the pages and the API go on answering; the page says that the service stopped the run and not that its code failed, and gives the limit and one next act (INV-30); every sample of this Story that fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 77); on the disposable machine, `pixi run test-machine 176.11`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there; the scan of the page, in both themes, finds nothing; the keyboard walk ends; the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 18, and section Invariants, INV-5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-23` and `pyforge-pipeline-workbench:AD-60`, and section Run states
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-010`, and section QA Infrastructure Setup (Pre-Implementation), the hostile-project suite, and section Backend/Architecture Dependencies (Pre-Implementation), the containment trial
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section State Patterns
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html, state `stopped`

## Notes

- New against 174.22, which built the quotas: the state `stopped` with the name of the limit on the page and in the API, and the act that comes next.
- A run can send no rows before `E04`, so `E01-L18` is met for rows only then.
- Stories of other epics that this one names: 174.22, *A door and a log hold a run to its quotas and name the one it met*.
- Check beyond the criteria: a run prints more than its log may hold while the supervisor is down, and neither its own log nor that of another run loses a line without a cut mark (source: test design, containment trial, the row *Flood the door; print 10 GB while the supervisor is down*).
