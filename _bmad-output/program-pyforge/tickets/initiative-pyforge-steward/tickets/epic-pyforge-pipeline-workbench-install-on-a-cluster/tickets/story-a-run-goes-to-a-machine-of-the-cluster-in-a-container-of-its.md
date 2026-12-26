---
id: 3
type: story
title: "A run goes to a machine of the cluster in a container of its own, and its record says where"
parent: epic-pyforge-pipeline-workbench-install-on-a-cluster
covers: [DJKDRO-CAP-36, DJKDRO-CAP-10]
invariants: [INV-4, INV-5, INV-25, INV-26, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [1, 2]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A run goes to a machine of the cluster in a container of its own, and its record says where

## Description

Runs spread over the cluster's machines. Each runs in a container of its own under its limits, and its record names what a cluster changes in what the service can promise.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of runs that go to two machines of the cluster, of a hostile project that reaches for the service's secrets and database, and of five projects that each pass one limit pass; runs that are started together spread over the machines of the cluster, and each runs in a container of its own that holds no credential of the service or of another project, with its time, processor, memory, disk and process limits, as the decision of this epic's first Story sets them; the run record says that the run ran on the cluster and names each guarantee that the cluster weakens (INV-25); a run on a cluster fixes its request and writes to the same ledger as a run on one machine; a run that a limit ends says which limit it was and one next act (INV-30); where the registry names a flag for a run on the cluster, that call answers `capability_off` while the flag is off, and no run goes elsewhere in its place (INV-26); every hostile sample and every sample that passes a limit runs on a cluster of virtual machines marked disposable, never on the workstation; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-a-cluster/epic-pyforge-pipeline-workbench-install-on-a-cluster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E11: Install on a cluster, *Delivers*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-4, INV-5 and INV-25
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-3`, `pyforge-pipeline-workbench:AD-7`, `pyforge-pipeline-workbench:AD-26`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state parts

## Notes

- Unknown: the designer says how a cluster stands among the places where a run executes, which no sketch holds
