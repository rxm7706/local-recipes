---
id: 1
type: story
title: "A project's reporting token can report on that project and do nothing else"
parent: epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere
covers: [DJKDRO-CAP-8, E16-L02, E16-L10]
invariants: [INV-7]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: ['175.8']
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A project's reporting token can report on that project and do nothing else

## Description

A project owner can make, list and end a reporting token for one project through the API. The token lets a program report runs of that project and do nothing else.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of making, listing and ending a reporting token, and of what it may do pass (this Story's part of `P1-029`); a project owner makes, lists and ends such a token through the API, and a new one is shown once and stored as a hash; the permission check grants the token `report` on its own project alone, so it refuses the token `report` on another project, and `read`, `load` and `run` on any; the walk over the registry of operations (175.8) calls each one with the token, and each but the act that takes a report, which 177.2 adds, refuses it; a token expires after one year at most, a request for a longer life or for a right beyond reporting is refused, and the permission check grants `report` to a live token and refuses it to an expired one and to an ended one; making a token and ending one each leave an audit event; a signed-in person without a grant, an administrator without a grant and an anonymous caller are refused all three acts, tried with people and grants that the test suite makes in a database of its own (INV-7); each refusal answers with a code, its reason and one next act; making a token answers `capability_off` while the flag `reported-runs` is off, and a token can still be listed and ended then (ruling 82); the Story writes into the folder's `README.md` the command and the exit code that prove each of `DJKDRO-CAP-8`, `DJKDRO-CAP-10` and `DJKDRO-CAP-11` for this epic; the eleventh wrong, ended or expired reporting token within one minute from one address is refused by the limit of 175.5 (PRD `E22` line 10); `pixi run test 177.1`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E16: Record a run started elsewhere, lines 2 and 10
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-4`, `pyforge-pipeline-workbench:AD-5`, `pyforge-pipeline-workbench:AD-44` and `pyforge-pipeline-workbench:AD-47`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario P1-029
- ticket — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Constraints, on the first Story of an epic

## Notes

- No act takes a report yet. That a report with a wrong token is refused is shown by 177.2.
- Stories of other epics that this one names: 175.8, *Every operation refuses a caller without a grant, by every way in*; 175.5, *Each sign-in is on record, and an address that keeps failing is refused*.
- Check beyond the criteria: the value of a token stands in no log of the service (source: the spine, Consistency conventions, the row Service log).
