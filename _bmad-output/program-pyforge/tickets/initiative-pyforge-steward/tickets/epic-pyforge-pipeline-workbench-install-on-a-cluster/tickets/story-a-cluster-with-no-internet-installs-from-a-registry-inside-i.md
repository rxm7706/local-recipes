---
id: 4
type: story
title: "A cluster with no internet installs from a registry inside its network"
parent: epic-pyforge-pipeline-workbench-install-on-a-cluster
covers: [PPLWKB-CAP-36, E11-L02]
invariants: [INV-17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [2]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# A cluster with no internet installs from a registry inside its network

## Description

WHERE a cluster has no route to the internet, the chart installs the service from a registry that stands inside its network.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of an install with the outside network blocked pass; with the outside network blocked and logged, the chart installs from a registry inside the network, the service answers and a person signs in (E11-L02); the log shows no call to a host that no administrator listed (INV-17); nothing that the install needs is fetched from outside the network; the test runs on a cluster of virtual machines marked disposable, never on the workstation; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-a-cluster/epic-pyforge-pipeline-workbench-install-on-a-cluster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E11: Install on a cluster, line 2
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-17
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 11

## Notes

- Unknown: the architect says how a release's images reach a registry inside a network and how their signature is checked there
