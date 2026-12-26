---
id: 5
type: story
title: "A machine taken away during a run leaves a true end state, and the other runs go on"
parent: epic-pyforge-pipeline-workbench-install-on-a-cluster
covers: [DJKDRO-CAP-36, E11-M1]
okrs: [OKR-5]
invariants: [INV-6]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [3]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A machine taken away during a run leaves a true end state, and the other runs go on

## Description

A machine of the cluster is taken away while a run is on it. The service moves that run to a true end state, and the runs on the other machines go on.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test that takes a machine away during a run passes; the run that was on the machine reaches a true end state, moved by the service and not by the run, within the Passable band of OKR-5 (proposed), counted from when the service is up (INV-6); the runs on the other machines go on and end as they would have, and a queued run still starts; no run stays `running` once its processes are gone; the nightly test that kills processes takes a machine away too, and the measured time stands on record beside the bands of OKR-5 (E11-M1); the test runs on a cluster of virtual machines marked disposable, never on the workstation; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-a-cluster/epic-pyforge-pipeline-workbench-install-on-a-cluster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E11: Install on a cluster, *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-6
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the row OKR-5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-17`

## Notes

- Unknown: the product manager says whether the machine that is taken away may be one that runs the service or its database
