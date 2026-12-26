---
id: 4
type: story
title: "Every act is a registered operation that leaves an audit event"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [PPLWKB-CAP-1, TRIAL-R02]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md]
after: [1]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Every act is a registered operation that leaves an audit event

## Description

Each act of the service is one function in a registry, which checks the caller's grant and adds one audit event to a single chain. No role of the service can change or remove that event.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the registry, of its grant check and of the one chain of audit events pass (this Story's part of `P0-009` and `P0-017`); a first operation, called through the registry, does its act and leaves one audit event that says who and when, names the database role that called, holds the hash of the event before it and gives the date until which it is kept; the same operation, on a project that the test suite makes, refuses an anonymous caller, a signed-in person without a grant and an administrator without a grant, all of whom the suite makes too, and changes nothing; each entry of the registry names the grant that it needs, the ways in that it accepts, its flag or that it carries none, by the table of `pyforge-pipeline-workbench:AD-5` (ruling 82), its refusal codes and its audit event, and an operation that leaves one of them out fails a test (`pyforge-pipeline-workbench:AD-4`); an act that fails halfway leaves neither its change nor an event; each of the roles of `web`, the supervisor and the gateway tries to change, to delete and to empty the audit events and to alter their table, and PostgreSQL 17 refuses each time; while these three roles add events at once, the chain stays single and unbroken; `operations.json` exists in its first form and is generated from the registry; Django's admin site is not installed (`pyforge-pipeline-workbench:AD-4`); `pixi run test 174.4`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, *First, the trials*, and section Invariants, INV-7, INV-8 and INV-16
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-2`, `pyforge-pipeline-workbench:AD-4`, `pyforge-pipeline-workbench:AD-44`, `pyforge-pipeline-workbench:AD-45`, `pyforge-pipeline-workbench:AD-58`, section Consistency conventions, *Changes*, and section Contract index
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios `P0-009` and `P0-017`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-architecture.md, section Testability Concerns and Architectural Gaps, *Blockers to Fast Feedback*

## Notes

- The database comes with this Story. A test may use a database of its own, so it does not wait for the root step. 175.8, *Every operation refuses a caller without a grant, by every way in*, takes `operations.json` over for `E22`.
- Check beyond the criteria: no role of the service can write an audit event straight into the table; the one function is the only way in (source: `pyforge-pipeline-workbench:AD-45`).
- Of the six seams of `pyforge-pipeline-workbench:AD-72` (ruling 81) this Story needs the one clock, of which it builds the first form, and the named failure point at the writing of an audit event. Which Story builds which is the product owner's reading.
