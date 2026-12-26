---
id: 18
type: story
title: "A run outside the product loads a store dataset and stops before it would save"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [PPLWKB-CAP-10, PPLWKB-CAP-18, E04-L17]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [12, '175.13', '177.3']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# A run outside the product loads a store dataset and stops before it would save

## Description

A person runs a pipeline on their own machine. With a token it loads store datasets from the service. Where a store dataset is among the outputs, the run stops before its first node and names it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a laptop run that loads and of one that would save pass (this Story's part of `P1-029`); a run outside the product with a store dataset among its inputs loads it with a token that may load, and keeps that one version for the whole Kedro run (`pyforge-pipeline-workbench:AD-29`); a run outside the product with a store dataset among its outputs stops before its first node, names the dataset and points to an override in `conf/local` (E04-L17); no token scope allows a save, and the API has no route for one (ruling 12); a token without the right to load is refused with its reason and one next act; where the registry names a flag for loading from outside the product, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, Delivers, Done when, and line 17
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-28`, `pyforge-pipeline-workbench:AD-29` and `pyforge-pipeline-workbench:AD-44`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-029`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), ruling 12

## Notes

- Operator, ruling 12, on runs outside the product: "Load only".
- Stories of other epics that this one names: 175.13, *A person makes, lists and ends API tokens that reach no further than their own rights*; 177.3, *A run in a terminal reports itself once its project has set an address and a token*.
