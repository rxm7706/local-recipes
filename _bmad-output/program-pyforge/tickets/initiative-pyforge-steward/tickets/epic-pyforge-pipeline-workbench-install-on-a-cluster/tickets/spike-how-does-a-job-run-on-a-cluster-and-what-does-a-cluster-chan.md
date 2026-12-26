---
id: 1
type: spike
title: "How does a job run on a cluster, and what does a cluster change in the guarantees?"
parent: epic-pyforge-pipeline-workbench-install-on-a-cluster
covers: [DJKDRO-CAP-36]
invariants: [INV-2, INV-4, INV-5, INV-6, INV-9, INV-17, INV-25]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: ['204.1']
refined: false
hitl: true
risk: high
flag-exempt: planning-ledger-only
---

# How does a job run on a cluster, and what does a cluster change in the guarantees?

## Description

The spine gains the decision on how a job runs on a cluster, how it reaches the service without a shared host and which guarantees a run keeps there, before any of the cluster is built.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. It adds no test: the decision and its trial record are the result. The spine holds a decision, written before the next Story of this epic starts, that says: how the executor meets the four calls of `pyforge-pipeline-workbench:AD-26`; how a job reaches its door without a shared host, with the token, the registry and the second supervisor that the spine puts off; where the database, the kept files, the logs and the environments stand; and what the chart asks of a cluster; for each of INV-2, INV-4, INV-5, INV-6, INV-9 and INV-17 it says whether a run on the cluster keeps it, or names what is weakened, in the words of `pyforge-pipeline-workbench:AD-7`, so that each run can carry it (INV-25); a trial record says for one hostile sample and for one machine taken away what was seen, and names no person and no machine; every sample of the trial runs on a cluster of virtual machines marked disposable, never on the workstation

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-a-cluster/epic-pyforge-pipeline-workbench-install-on-a-cluster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Shared nouns and seams, Extension points, the row *Where a run executes*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, *How far they reach*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-7`, `pyforge-pipeline-workbench:AD-8`, `pyforge-pipeline-workbench:AD-9`, `pyforge-pipeline-workbench:AD-10`, `pyforge-pipeline-workbench:AD-26`, `pyforge-pipeline-workbench:AD-59`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E11, and section Explicitly deferred decisions, the row on a door without a shared host

## Notes

- Unknown: the operator says whether a run on a cluster must keep every guarantee of a run in the product's own container, or may name a weakening
