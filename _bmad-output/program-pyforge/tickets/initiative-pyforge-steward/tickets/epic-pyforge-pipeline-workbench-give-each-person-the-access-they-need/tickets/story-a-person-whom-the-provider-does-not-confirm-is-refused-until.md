---
id: 7
type: story
title: "A person whom the provider does not confirm is refused until it does"
parent: epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need
covers: [DJKDRO-CAP-10, DJKDRO-CAP-11, DJKDRO-CAP-19, E05-L07, E18-L03.2, E21-L04.2]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [2, 6]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# A person whom the provider does not confirm is refused until it does

## Description

While the identity provider does not confirm a person, the service refuses that person and says so. Runs go on, and the recovery account still gets in.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a provider that does not answer pass (this Story's part of `P1-012`); with the stub provider switched off, runs that go on keep going, and people whom it cannot confirm are refused until it answers again (E05-L07); a start of a timer of a provider's user that meets the switched-off provider is listed as a missed time and pauses nothing, and three starts in a row that are refused because the person left the group that gave the grant pause the timer, with the reason on the project's page (E18-L03.2); while the provider does not answer, the console names the identity provider as the part that is down and says what still works (E21-L04.2); the page says that the identity provider did not confirm the person and that runs go on, with the one act to try again, as the design words it; the API's answer carries a reason and one next act (INV-30); the recovery administrator still signs in; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need/epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E05: Give each person the access they need, line 7
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-43`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-012`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section State Patterns, *A page*, The identity provider does not confirm
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, the tokens and section Components
