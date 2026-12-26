---
id: 3
type: story
title: "The bundle holds what changed since the original or the run before"
parent: epic-pyforge-pipeline-workbench-export-a-run-as-evidence
covers: [PPLWKB-CAP-22, E08-L01, E08-L02]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [2]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The bundle holds what changed since the original or the run before

## Description

The bundle of a replay holds the comparison with its original, and the bundle of another run holds the comparison with the run before it. It is the comparison that the service already makes.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the comparison in a bundle pass (this Story's part of `P2-001`); the bundle of a replay holds the comparison with its original, and the bundle of another run the comparison with the run before it, each as `E07` makes it: each output equal, different with the changes in rows and columns, or not comparable with the reason (E08-L01); a run with no run before it says so in its bundle; the comparison is made once, by the job that `E07` built, and not a second way here; a person who may not read the rows of an output gets no row of it in the bundle (E08-L02); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-export-a-run-as-evidence/epic-pyforge-pipeline-workbench-export-a-run-as-evidence.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E08: Export a run as evidence, lines 1 and 2
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E07: Replay a run and see what changed
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-49`, `pyforge-pipeline-workbench:AD-50`, `pyforge-pipeline-workbench:AD-63`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Information Architecture, the row Export

## Notes

- Unknown: the product manager says which run counts as the run before, and whether the changed rows of a comparison are dataset rows that line 2 holds back
- The comparison is `E07`'s, of release Repeat.
- The sketch of the export page offers the comparison as a choice. Line 1 puts it in every bundle, and the Story follows the line.
