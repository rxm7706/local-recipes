---
id: 15
type: story
title: "A person connects the estate's own identity provider once, and the record says what held"
parent: epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need
covers: [PPLWKB-CAP-19, REPEAT-R05]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [6, 7]
refined: false
hitl: true
risk: medium
flag-exempt: planning-ledger-only
---

# A person connects the estate's own identity provider once, and the record says what held

## Description

Before the release is called done, a person connects the product to the estate's own identity provider, signs in, and moves a person out of a group.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test, because the test lanes use a stub and this pass is a person's act against the estate's own provider, and it changes no code. It runs on the host that steward names and never on the workstation, and it does not start until a host with a route to the provider is named, since the disposable machine of the test design has none: an administrator connects the estate's provider, a person signs in through it, a group of it gives a role, and a person who is moved out of that group loses the access; a dated record says what held and what did not, and names no person, no machine, no address and no credential; each thing that did not hold is a fault with a Story or a fix before the release is called done

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need/epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E05: Give each person the access they need, Done when
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-43`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Interworking & Regression, the row Identity provider, git hosts, package indexes

## Notes

- Unknown: steward says which host runs the pass, since the disposable machine of the test design has no route to a real network
