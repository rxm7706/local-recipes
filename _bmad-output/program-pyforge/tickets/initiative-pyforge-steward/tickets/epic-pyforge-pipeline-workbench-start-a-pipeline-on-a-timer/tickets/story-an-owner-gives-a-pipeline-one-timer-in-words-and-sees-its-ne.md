---
id: 1
type: story
title: "An owner gives a pipeline one timer in words and sees its next starts"
parent: epic-pyforge-pipeline-workbench-start-a-pipeline-on-a-timer
covers: [PPLWKB-CAP-16, PPLWKB-CAP-10, PPLWKB-CAP-11, E18-L01, E18-L06]
invariants: [INV-22, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: ['182.2', '183.4', '183.5', '183.6', '183.7']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An owner gives a pipeline one timer in words and sees its next starts

## Description

A project owner sets one schedule on a pipeline, chosen in words with a named time zone, with the values and commit that each start uses. A second timer and a very short interval are refused.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a saved timer, of a second one and of a short interval pass (this Story's part of `P1-011`); an owner chooses a schedule in words and a time zone, and the page writes out the next starts; the timer keeps the pipeline, the values and the commit, and a values request that the service would refuse from a person is refused here; where the open question on a branch is answered yes, a timer can name the newest commit of a listed branch instead of one commit, and that commit is read before each start (`pyforge-pipeline-workbench:AD-25`, `pyforge-pipeline-workbench:AD-15`); a second timer on the same pipeline is refused (E18-L01); an interval of 4 minutes is refused and one of 5 is accepted (E18-L06, the bound proposed); one page lists every timer of the project with when, next and whose rights; saving and changing a timer each leave an audit event; the same acts work through the API; where the registry names a flag for setting a timer, that call answers `capability_off` while the flag is off; the scan of each page that this Story ships or changes, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-start-a-pipeline-on-a-timer/epic-pyforge-pipeline-workbench-start-a-pipeline-on-a-timer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E18: Start a pipeline on a timer, lines 1 and 6
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-25`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-15`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Timers
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states timer and timers
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, row P1-011

## Notes

- Unknown: the product manager, with the designer, says whether a schedule can also be written as cron, as the design offers; the product manager, with the architect, says whether a timer may name the newest commit of a branch, as the spine says, although the PRD says that it asks for the same run each time
