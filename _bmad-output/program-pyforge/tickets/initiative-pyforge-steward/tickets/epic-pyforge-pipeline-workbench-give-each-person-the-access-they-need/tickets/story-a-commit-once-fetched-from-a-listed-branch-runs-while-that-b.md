---
id: 13
type: story
title: "A commit once fetched from a listed branch runs while that branch is listed and not blocked"
parent: epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need
covers: [PPLWKB-CAP-10, PPLWKB-CAP-40, E05-L11]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [12, '176.17']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A commit once fetched from a listed branch runs while that branch is listed and not blocked

## Description

A commit that the service fetched from a listed branch can still run after the branch moved, until the branch leaves the list, the commit is blocked or the project's address no longer holds it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of which commits run pass (this Story's part of `P0-016` and `P0-030`); a commit on a branch of the runner's own is refused from the page, from the API and by a timer (E05-L11); a commit that was fetched from a listed branch still runs after a force-push took it off, while that branch stays on the list; it is refused once its branch left the list, and once an owner blocked it; after a new repository address it runs only if a listed branch at that address holds it; each refusal names its reason and one next act (INV-30); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need/epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E05: Give each person the access they need, line 11
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, lines 16 and 23
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-46`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-61`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-016` and `P0-030`

## Notes

- 176.2 and 176.17 built the parts on the branches and the new address; the part on a replay is 189.3.
- Stories of other epics that this one names: 176.17, *An owner moves a project to a new repository address, and nobody else can*.
