---
id: 6
type: story
title: "The minutes from the chart's install to a finished sample run are on record"
parent: epic-pyforge-pipeline-workbench-install-on-a-cluster
covers: [PPLWKB-CAP-36, E11-M2]
okrs: [OKR-1]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [2, 3]
refined: false
hitl: false
risk: low
flag-exempt: standalone-product
---

# The minutes from the chart's install to a finished sample run are on record

## Description

At each release a timed script says how long a cluster takes from the install command to a finished sample run.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test of the timed script passes: an install whose sample run does not finish gives no number of minutes; at each release the script installs from the chart on a clean cluster and records the minutes from the install command to a finished sample run, downloads included, beside the bands of OKR-1 (proposed) (E11-M2); the record names the commit of the release and what the cluster was made of, and no person and no machine; the install runs on a cluster of virtual machines marked disposable, never on the workstation; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-a-cluster/epic-pyforge-pipeline-workbench-install-on-a-cluster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the row OKR-1 and the reference machine
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E11: Install on a cluster, *Moves*

## Notes

- Unknown: the product manager says on which clean cluster OKR-1 is measured: the PRD names one reference machine and no reference cluster
