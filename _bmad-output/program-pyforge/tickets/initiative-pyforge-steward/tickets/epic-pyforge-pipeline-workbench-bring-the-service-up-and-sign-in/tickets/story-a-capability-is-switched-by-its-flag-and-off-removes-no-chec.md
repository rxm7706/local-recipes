---
id: 1
type: story
title: "A capability is switched by its flag, and off removes no check"
parent: epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in
covers: [DJKDRO-CAP-3]
invariants: [INV-20]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: ['174.4', '174.5']
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A capability is switched by its flag, and off removes no check

## Description

An administrator can switch a capability of the service off and on again by command, and while it is off each act that the registry gives to its flag is refused by every way in, while every check stays in force. The product needs no flag service for this.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of an act whose flag is off, of a change of a flag by command and of the checks that stay in force pass (this Story's part of `P0-027`); this Story, the epic's first, writes into the folder's `README.md` the command and the exit code that prove each success that the epic covers; one definitions file in the release, in the estate's flagd format, names each flag with its default, the five of ruling 82, all on at install, and code reads a flag through the OpenFeature SDK with the product's own provider; an administrator changes a flag by command, the change is a row in the database that wins over the default, and it leaves one audit event; a caller who is not an administrator is refused the change; one walk goes over the whole registry, and with each flag off in turn the acts that the registry gives to it answer `capability_off` by every way in that they accept, so that an operation which comes later is under it too; with each flag off in turn no act that was refused before is allowed, and the permission check and the audit event stay in force (INV-20); no flag turns off the permission check, the fixed request, the approval, the audit event, the ledger, the marks for observed and reported, the source printed on an export, sign-in, masking, limits or the list of hosts; the product's own fixture tests each capability with its flag on and with it off, and imports nothing of the estate; `pixi run test 175.1`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-20
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Shared nouns and seams, Extension points, What has a flag
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-4`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-5`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0, row P0-027
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, rulings 28 and 54

## Notes

- Operator, ruling 54: "Own flag fixture".
- It proves INV-20 (`pyforge-pipeline-workbench:AD-5`): off refuses the acts of a capability and removes no check. No line of the epic asks for flags, so `DJKDRO-CAP-3` stands for the half on checks, and no clause on grants belongs here.
- Each operation names its flag, or that it carries none, since 174.4, *Every act is a registered operation that leaves an audit event*. So nothing in Epic 174 has to wait for this Story.
