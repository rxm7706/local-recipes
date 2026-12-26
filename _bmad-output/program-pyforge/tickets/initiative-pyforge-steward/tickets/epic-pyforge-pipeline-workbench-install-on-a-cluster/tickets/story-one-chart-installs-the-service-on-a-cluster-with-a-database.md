---
id: 2
type: story
title: "One chart installs the service on a cluster, with a database and a sign-in that are there already"
parent: epic-pyforge-pipeline-workbench-install-on-a-cluster
covers: [DJKDRO-CAP-36, DJKDRO-CAP-10, E11-L01]
invariants: [INV-11, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# One chart installs the service on a cluster, with a database and a sign-in that are there already

## Description

A platform engineer installs the service on Kubernetes from one chart, and gives it a PostgreSQL server and an identity provider that the team already runs.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of an install with an existing PostgreSQL server and an existing identity provider pass; one chart installs the service on a cluster; given an existing PostgreSQL server and an existing identity provider, it uses both and brings neither a second time, and a person signs in through the provider (E11-L01); the recovery administrator signs in too, as `E05` line 1 says; the install makes its own secrets, the chart and its values hold no secret that an install uses, and a start with an example value is refused with the reason and one next act (INV-11); the service serves no plain HTTP on an address that is not loopback (`pyforge-pipeline-workbench:AD-54`); the test installs on a cluster of virtual machines marked disposable, never on the workstation; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-a-cluster/epic-pyforge-pipeline-workbench-install-on-a-cluster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E11: Install on a cluster, *Delivers* and line 1
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, Supported versions, the row on the database
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-43`, `pyforge-pipeline-workbench:AD-54`, `pyforge-pipeline-workbench:AD-58`, `pyforge-pipeline-workbench:AD-59`

## Notes

- Unknown: the product manager says whether the chart brings a database and a sign-in when none is given, which PostgreSQL versions a team's own server may have, and how an install on a cluster is upgraded, backed up and restored; the architect says how the database roles of `pyforge-pipeline-workbench:AD-59` are made on a server that the team owns
