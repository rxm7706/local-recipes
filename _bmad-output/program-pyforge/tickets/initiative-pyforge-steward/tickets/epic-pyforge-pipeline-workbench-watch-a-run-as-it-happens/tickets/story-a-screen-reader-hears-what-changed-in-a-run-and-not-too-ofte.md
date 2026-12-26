---
id: 8
type: story
title: "A screen reader hears what changed in a run, and not too often"
parent: epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens
covers: [DJKDRO-CAP-11, E02-L09]
invariants: [INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [6]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A screen reader hears what changed in a run, and not too often

## Description

A person who listens to a run hears its nodes change state without a flood of messages. Log lines are never read out as they arrive.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of what is announced and how often, with a fake clock, pass (this Story's part of `P0-003`); a change of state is announced to a screen reader, and no two such messages come within the interval of `E02` line 9 (proposed); several changes in that time become one message that counts them; the name of a node that failed stands in a message; log lines are never announced as they arrive, and a count of new warnings and errors joins the polite message; `Pause updates` stops everything that changes by itself; a changed node, row or line does not move for a reader who asks for reduced motion; the scan of each page that this Story ships or changes, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E02: Watch a run as it happens, line 9
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Accessibility Floor, What is announced
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, row P0-003

## Notes

- Unknown: the product manager, with the designer, says whether a run that is refused, fails, is stopped or is lost, and a lost connection, are announced at once, as the design says, although `E02` line 9 allows one message in its interval
