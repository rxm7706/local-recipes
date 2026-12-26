---
id: 1
type: story
title: "Revisit release Grow before any of it is built"
parent: epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake
covers: [PPLWKB-CAP-33]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, docs/dreams/pyforge-pipeline-workbench.md]
after: ['192.11']
refined: false
hitl: true
risk: medium
flag-exempt: planning-ledger-only
---

# Revisit release Grow before any of it is built

## Description

A person reads each epic and each Story of release Grow against what the releases before it showed and against what brings each part in, and keeps, changes or drops them. No Story of the release is built before this record exists.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test, because a person reads and decides, and nothing is built by it. For each of `E15`, `E13`, `E30`, `E11` and `E32` the record says whether what brings it in has happened, as the PRD names it: a dataset that passes the size the JSONB store accepts; a reporting tool that must read what runs wrote; a second person or an agent who asked what a column means and got no answer from `E28`; a team that outgrew one machine; a team that wants a part the product does not have; it gives the evidence for each, or says that there is none and what becomes of the epic; each epic and each Story of the release is read against what the releases before it showed, and is marked kept, changed or dropped, with the reason; each open question that the five epics name is answered, or stands with who answers it and by when; the order of the later releases is read as the operator has left it (PRD, decision *What comes after the first release*); the record is a dated line in the Notes of each of the five epics and a line in the ticket's memlog, written through `bmad-agent-po`, and no requirement or invariant line of a ticket is changed by hand

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake/epic-pyforge-pipeline-workbench-keep-large-datasets-in-ducklake.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, the table of the later releases and *What brings it in*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Deferred decisions and risks, the row *What comes after the first release*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E15: Keep large datasets in DuckLake to E32: Add a part that someone else wrote, the lines *Brought in by*
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 25

## Notes

- The operator asked that all releases be planned now and checked again with each release. These Stories are drafts until this one is done.
