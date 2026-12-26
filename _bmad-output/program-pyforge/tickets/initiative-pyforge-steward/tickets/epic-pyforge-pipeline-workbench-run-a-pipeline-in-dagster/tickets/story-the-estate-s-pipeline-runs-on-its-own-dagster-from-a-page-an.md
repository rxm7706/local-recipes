---
id: 9
type: story
title: "The estate's pipeline runs on its own Dagster, from a page and by its timer"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster
covers: [DJKDRO-CAP-32, E23-M1, E23-M2]
okrs: [OKR-11, OKR-12]
invariants: [INV-24, INV-25]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, src/shared/packages/pyforge-atlas/src/pyforge/atlas/orchestration/definitions.py, docs/dreams/pyforge-pipeline-workbench.md]
after: [2, 5, 6, 8]
refined: false
hitl: true
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The estate's pipeline runs on its own Dagster, from a page and by its timer

## Description

The estate plugs in its own Dagster, starts one pipeline of the reference project from a page and hands its timer over. The record shows what Dagster did and what it could not give.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a run finds a fault, because it is a run of the estate's own Dagster that a person reads; each fix made here comes with a test. With the estate's Dagster daemon started, an administrator turns the part on and the owner of the reference project picks Dagster; a run of one of its pipelines asked for on a page executes in Dagster, and its record names each guarantee that Dagster does not give; a timer that was handed over starts its pipeline once at each of its times and never twice, over a span that the record names; no line of the project's nodes or catalog changes; the share of the project's runs in a week that have a record here, Dagster's among them, set against the count of its runs that the project keeps without the product's hook, is on record against the bands of OKR-11 (E23-M1), and the share in a month that start from the page, a timer or the API, as the record has it, against the bands of OKR-12 (E23-M2); the signed record has the commit, the date and the result, and names no person and no machine; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E23: Run a pipeline in Dagster, Done when
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, OKR-11 and OKR-12
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section The estate's Dagster translation, behind a sign-in
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section The reference project
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 39

## Notes

- Unknown: atlas says how its Dagster comes to call the client's `run` command: that change is atlas's own, with a Dream entry, a requirement line and a Story in atlas's initiative, and none is minted
