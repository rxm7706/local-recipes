---
type: epic
title: "Atlas reports its runs to PyForge Pipeline Workbench, and counts them itself (ATLAS-REQ-81, ATLAS-REQ-82)"
parent: initiative-pyforge-atlas
covers: [ATLAS-REQ-81, ATLAS-REQ-82]
sources: [docs/dreams/pyforge-atlas.md, docs/dreams/pyforge-pipeline-workbench.md]
companions: []
after: []
risk: medium
refined: false
---

# Atlas reports its runs to PyForge Pipeline Workbench, and counts them itself (ATLAS-REQ-81, ATLAS-REQ-82)

## Description

Minted from the station Dream's entry of 2026-12-26, "Atlas reports its runs to PyForge Pipeline Workbench, and counts them itself", on the operator's rulings 105 and 106 of `docs/dreams/pyforge-pipeline-workbench.md`: "One new epic in atlas with two Stories: the reporting hook in its lock and settings, and the counter of ruling 105." Atlas is the reference project of `pyforge-pipeline-workbench`. For one week the product compares the runs that it has on record with the runs that atlas counted without it. That week is Story 177.10 of the product's release Run.

## Outcome

A person who has set an address and a token sees each Kedro run of atlas in PyForge Pipeline Workbench, started from a terminal, by an agent's tool or by a job. Atlas also keeps a count of its runs that owes nothing to that product. Without an address and a token atlas behaves as before, and a workbench that is off or silent costs a run at most 5 seconds.

## Requirements

- ATLAS-REQ-81 (FR-81): Where a PyForge Pipeline Workbench address and token are set, atlas shall report each Kedro run there through the product's client ← ATLAS-CAP-12
- ATLAS-REQ-82 (FR-82): When a Kedro run of atlas starts, atlas shall add one line to a count file of its own, without the workbench ← ATLAS-CAP-12

## Done when

- Stories 60.1 and 60.2 are done.
- Both halves of atlas's suite pass in `-e pyforge-atlas` on the lock that names the client package.
- A run without an address and a token opens no connection, shown by a test.
- Both Stories have landed before the measured week of the product's Story 177.10 begins.

## Boundaries

- Non-goal: a change of any node or of the catalog, which would count against OKR-10 of the product; a step that reports the end of a Dagster job; the week itself and its record, which are the product's Story 177.10.
- Touch point: `pyforge-pipeline-workbench`, whose Story 177.3 builds the client package and the hook. Atlas imports that package and nothing else of the product. The product's folder imports nothing of atlas.
- Touch point: `pixi.toml`, `pixi.lock` and `environment.yaml`, which each station's lanes share.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
- dream — docs/dreams/pyforge-atlas.md, the entry of 2026-12-26, "Atlas reports its runs to PyForge Pipeline Workbench, and counts them itself"
- dream — docs/dreams/pyforge-pipeline-workbench.md, rulings 51, 105, 106 and 110
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-27` and `pyforge-pipeline-workbench:AD-28`

## Notes

- Decision: 2026-12-26, two Stories, as ruling 106 has them. The second waits for the first, because both change `settings.py`.
- Open question: atlas's architect: does the path entry to the client's folder stand until release Run of the product is out, as an exception to ATLAS-CAP-72 (`pyforge-pipeline-workbench:AD-28`)? Story 60.1 can build it as proposed.
