---
id: 6
type: story
title: "An agent says why a run failed, compares two and finds the run behind a version"
parent: epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door
covers: [DJKDRO-CAP-25, E10-L03, E10-R01]
invariants: [INV-7]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [3]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An agent says why a run failed, compares two and finds the run behind a version

## Description

An agent reads why a run failed, compares it with the run before and finds the run that wrote a dataset version, all within its person's rights.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of each of the three acts, by an agent whose person may and may not read, pass; for a failed run an agent reads its state, the node, the error and the log lines, each as data (E10-L03); it compares a run with the one before it and gets each output as equal, different or not comparable, as `E07` gives it (E10-R01); it finds the run or the upload that made a dataset version; it gets nothing that its person may not read, as for a thing that does not exist (INV-7); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E10: Let an agent work through the same door, the ten tasks and line 3
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E07: Replay a run and see what changed
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-48`, `pyforge-pipeline-workbench:AD-63`

## Notes

- The comparison is `E07`'s, of release Repeat, and the versions are `E19`'s, of release Run.
