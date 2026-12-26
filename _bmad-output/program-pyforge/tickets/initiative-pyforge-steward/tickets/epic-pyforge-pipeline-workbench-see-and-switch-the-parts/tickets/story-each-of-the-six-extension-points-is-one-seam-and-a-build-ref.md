---
id: 1
type: story
title: "Each of the six extension points is one seam, and a build refuses code that goes round it"
parent: epic-pyforge-pipeline-workbench-see-and-switch-the-parts
covers: [PPLWKB-CAP-21, E17-L01]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: ['187.1', '175.1', '187.5']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# Each of the six extension points is one seam, and a build refuses code that goes round it

## Description

Where a run executes, where data lives, what a person looks at and what leaves the product are four interfaces. What starts a run when nobody is there and what an agent can reach are operations. A rule in the build keeps all other code from a part.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the import rule, with a planted reference that goes round a seam, pass; each part registers by name in one module for its point, and an import contract refuses any other reference to it; a planted one fails the build (E17-L01, `pyforge-pipeline-workbench:AD-7`); the container executor, the two storage backends and the Kedro-Viz viewer are each reached only through their interface; the timer asks for a run only through the operation that requests one; the exporter interface has a part of the test suite until `E08` brings the bundle, and no part stands at the point for an agent until `E10`; each part states its flag, a schema for its settings and what it weakens, from the closed list of `pyforge-pipeline-workbench:AD-7`; the tests of the earlier releases stay green; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-see-and-switch-the-parts/epic-pyforge-pipeline-workbench-see-and-switch-the-parts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E17: See and switch the parts, Delivers and line 1
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Shared nouns and seams, Extension points
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Design paradigm and boundaries, Extension points
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-7`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Contract index
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 15 and 24

## Notes

- Unknown: the architect says whether this epic writes the exporter interface, as PRD `E17` asks, or `E08` does, as the spine's contract index has it
- The viewer comes with `E02` and the timer with `E18`, both in release Watch.
- Operator, ruling 24, on plug-ins in the first release: "Seams first".
- Stories of other epics that this one names: 175.1, *A capability is switched by its flag, and off removes no check*.
