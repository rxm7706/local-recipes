---
id: 5
type: story
title: "Each sign-in is on record, and an address that keeps failing is refused"
parent: epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in
covers: [DJKDRO-CAP-2, DJKDRO-CAP-4, DJKDRO-CAP-10, E22-L09, E22-L10]
invariants: [INV-16, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [4]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Each sign-in is on record, and an address that keeps failing is refused

## Description

Each sign-in and each refused sign-in stands in the audit record with who and when, and no role of the service can change or delete it before its retention period ends. An address that keeps failing to sign in, or keeps sending a wrong token, is refused and told why.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the sign-in events and of the limit on failed attempts pass (this Story's part of `P0-009`); each sign-in leaves one audit event with who and when, and so does each refused sign-in, by the page and by every other way in (E22-L09); within one minute from one address the eleventh failed sign-in is refused, and so is the eleventh request that presents a token that the service does not know, which before any kind of token exists is every token, at the value of 10 a minute (proposed) (E22-L10); a wrong set-up code counts like a failed sign-in, so that the set-up page of 175.4 stands under the same limit (ruling 87); that count stands where the service reads a presented token, so that the token kinds of 175.13 and 177.1 pass through it; a caller from another address is not refused by that count; that refusal names the reason and one next act, on the page and in the API's answer (INV-30); an administrator through every way in, and the database roles of `web`, the supervisor and the gateway, each fail to change or delete a sign-in event before its retention period ends, and the database part of `P0-009` passes with the new events (INV-16); `pixi run test 175.5`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in, lines 9 and 10
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-16 and INV-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-45`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-47`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0, row P0-009

## Notes

- Stories of other epics that this one names: 177.1, *A project's reporting token can report on that project and do nothing else*.
- Check beyond the criteria: many refused sign-ins that arrive at once leave one unbroken chain of audit events (source: `pyforge-pipeline-workbench:AD-45`; test design, `P0-009`).
