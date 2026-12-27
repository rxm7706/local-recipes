---
id: 1
type: story
title: "atlas's runs report themselves to the workbench once an address and a token are set"
parent: epic-atlas-reports-its-runs-to-the-pipeline-workbench
covers: [ATLAS-REQ-81]
after: []
refined: false
hitl: false
risk: medium
surface: ["src/shared/packages/pyforge-atlas/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/**/*-result.md", "_bmad-output/projects/pyforge-atlas/implementation-artifacts/**", "pixi.toml", "pixi.lock", "environment.yaml", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md"]
flag-exempt: no-new-user-surface   # the hook is silent until an address and a token are set outside the tracked files; no command, page or option of atlas's is added
---

# atlas's runs report themselves to the workbench once an address and a token are set

## Description

Atlas's lock names the client package of PyForge Pipeline Workbench, `pyforge-pipeline-workbench-client`, and atlas's settings add its reporting hook to the hooks they already have. A person who has set an address and a token sees atlas's runs in the workbench. For everybody else nothing changes: without both, the hook sends nothing.

## Requirements

Verify: a test builds atlas's hooks from its settings and finds the reporting hook beside the four that stand there, and fails with the hook taken out; with no address and no token, and with only one of the two, a run of a small atlas pipeline opens no connection, shown by a test in which every connection raises; with both set to a stand-in service on the loopback address, the run sends its start, the state of each node and its end, and the stand-in answers; with the stand-in stopped, and with one that takes the connection and never answers, the run ends with the exit code that it has without the hook, at most 5 seconds later; no tracked file holds the address or the token; the lock names the client from its folder in this repository, by a path entry as the estate's own packages have; both halves of atlas's suite pass in `-e pyforge-atlas`

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-reports-its-runs-to-the-pipeline-workbench/epic-atlas-reports-its-runs-to-the-pipeline-workbench.md
- dream — docs/dreams/pyforge-atlas.md, the entry of 2026-12-26, "Atlas reports its runs to PyForge Pipeline Workbench, and counts them itself"
- dream — docs/dreams/pyforge-pipeline-workbench.md, rulings 51, 106 and 110
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E16, and OKR-11

## Notes

- needs: steward:177.3
- Steward's Story 177.3 builds the client package and its hook, so this one starts after it is done (ruling 106).
- The path entry is an exception to ATLAS-CAP-72, which takes every component from conda-forge: release Run of the product is published on GitHub alone and in no package index (`docs/dreams/pyforge-pipeline-workbench.md`, ruling 110). When that release is out, the entry may name its file instead, and conda-forge once a later release goes there. Proposed by the product's spine (`pyforge-pipeline-workbench:AD-28`); atlas's architect confirms it.
- The four hooks stand in `src/shared/packages/pyforge-atlas/src/pyforge/atlas/settings.py`. Kedro runs hooks last in, first out, so this Story also says where the new one stands and why.
- The service reads atlas's Dagster runs as `lost`, because no job of atlas holds the step that reports an end (`docs/dreams/pyforge-pipeline-workbench.md`, ruling 39). That is known and is no fault of this Story.
- The lock changes, so `environment.yaml` is made again in the same pull request.
