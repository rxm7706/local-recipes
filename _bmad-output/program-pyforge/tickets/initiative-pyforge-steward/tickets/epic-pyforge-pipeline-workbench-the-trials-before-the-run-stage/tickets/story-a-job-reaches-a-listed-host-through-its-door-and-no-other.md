---
id: 12
type: story
title: "A job reaches a listed host through its door, and no other"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R09]
invariants: [INV-17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md]
after: [6, 11]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A job reaches a listed host through its door, and no other

## Description

A job reaches a host and port that an administrator has listed, through its door, and no other. Every other connection is refused and stands on record.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a job's connection to a listed, an unlisted, a refused and a silent host pass (this Story's part of `P0-013`); a sample that calls one listed and one unlisted host gets the answer of the first, is refused the second, and the record names the second host with its port; a listed host on a port that is not listed is refused; a private, a loopback, a link-local and a service address are each refused, unless that exact address is listed; a name whose answer changes after it was checked leads to no address that was not checked; a host that redirects to another leads on only when both are listed; the log of the test network shows no packet to an address that nobody listed, neither from the job nor from the service (INV-17); each connection is on record with its outcome, the refused ones included, and a listed host that does not answer stands there by name and port as not reached; a run job is refused a host that stands on the list of the install alone; every sample of this Story that tries to reach a host that nobody listed runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 78), and every host that it can reach is a sink on a test network; on the disposable machine, `pixi run test-machine 174.12`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 9; and section Invariants, INV-17
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-10`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario `P0-013`; and section QA Infrastructure Setup (Pre-Implementation), *Hostile-project suite*, case `egress`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md, section Testability Concerns and Architectural Gaps, *Blockers to Fast Feedback*

## Notes

- Check beyond the criteria: the same refusals hold over IPv6 and for the address at which a cloud host answers with its metadata (source: the test design, Hostile-project suite, case `egress`).
- Of the six seams of `pyforge-pipeline-workbench:AD-72` (ruling 81) this Story needs the replaceable name resolver and the way to add a test certificate, both of which it builds. Which Story builds which is the product owner's reading.
