---
type: epic
title: "Atlas runs on Vizro 1.0.1 and Kedro 1.9.0 (ATLAS-REQ-79, ATLAS-REQ-80)"
parent: initiative-pyforge-atlas
covers: [ATLAS-REQ-79, ATLAS-REQ-80, ATLAS-REQ-61]
sources: [docs/dreams/pyforge-atlas.md]
companions: []
after: []
status: done
risk: medium
refined: true
---

# Atlas runs on Vizro 1.0.1 and Kedro 1.9.0 (ATLAS-REQ-79, ATLAS-REQ-80)

## Description

Minted 2026-12-24 from the station Dream's entry of that date, "Atlas runs on Vizro 1.0.1 and Kedro 1.9.0". Steward's Epic 180 moves the floors and the lock of the environments that carry atlas to `kedro` 1.9.0 and `vizro` 1.0.1. Vizro 1.0 removed `vm.AgGrid`, which atlas named on 22 lines, and answers a failing page load with HTTP 200 and a notification; Kedro had deprecated the call atlas's MCP runner made; and `kedro-skills` 0.3.0 had renamed the one skill atlas's tasks named.

## Outcome

Atlas's dashboard builds and renders every page under Vizro 1.0.1. A page whose data fails on opening, over the fixture data or a missing data root, is caught by a test, not by a reader; the page-load test runs no filter's or reset's callback. Atlas's pipelines run on Kedro 1.9.0 through a Kedro session and the MCP runner with no deprecated call, and the kedro-skills tasks name the skills 0.3.0 ships. Where `kedro-dagster`'s hook ops run, the pipeline span carries the run's name; `after_pipeline_run` raised there until atlas Story 6.3 (`DW-AD23-2`, residual 1), which also measured that no job atlas defines runs those ops (`DW-atlas-6-3`).

## Requirements

- ATLAS-REQ-79 (FR-79): Atlas's dashboard shall build and render every page on the `vizro` the lock holds, with no error notification on a page load ← ATLAS-CAP-8
- ATLAS-REQ-80 (FR-80): Atlas shall run its pipelines and its MCP runner on the `kedro` the lock holds, with no deprecated Kedro call ← ATLAS-CAP-9
- ATLAS-REQ-61 (FR-61): Atlas shall audit the kedro-skills guidance against its architecture invariants and adopt only the passing content ← ATLAS-CAP-70

## Done when

- Stories 59.1 and 59.2 are done.
- Both halves of atlas's suite pass in `-e pyforge-atlas` on the lock steward's Epic 180 writes.
- A test opens each page's data as a browser does and fails on an error notification; it is shown red on a page whose loader raises.
- The dashboard renders headless under Vizro 1.0.1, with a screenshot kept as evidence.
- Atlas's tests pass with Kedro's deprecation warning raised as an error.
- `kedro-skills-audit` and `kedro-skills-install` name the ids `kedro-skills` 0.3.0 ships.

## Boundaries

- Non-goal: the floors and the lock, which steward's Epic 180 owns; `kedro-datasets` 10.0.0, which conda-forge does not have; the six other skills `kedro-skills` 0.3.0 ships; a redesign of any page.
- The tracked copy of the catalog skill keeps the audited 0.1.1 text and its Atlas overrides: no text of 0.3.0 lands in atlas's skill folders without an audit (ATLAS-CAP-70).
- Not closed here, and closed since by atlas Story 6.3 (Epic 6): `kedro-dagster`'s after-op fires `after_pipeline_run` without `run_result`, which `AtlasObservabilityHooks` declared, so the hook raised in that op (`DW-AD23-2`, residual 1). Story 6.3 ran the op, made the hook declare no argument, and found that no job atlas defines holds the op: on a Dagster run of an atlas job no pipeline hook fires (`DW-atlas-6-3`, open).
- The four screenshots of the headless render are the building session's files, outside the repository; the epic's retrospective says where.
- Touch point: `pixi.toml` holds the two kedro-skills tasks in the atlas feature; steward's Epic 180 edits the same file for the floors.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
- dream — docs/dreams/pyforge-atlas.md, the entry of 2026-12-24, "Atlas runs on Vizro 1.0.1 and Kedro 1.9.0"

## Notes

- Decision: 2026-12-24, two Stories. 59.1 is the dashboard on Vizro 1.0.1 with the page-load test; 59.2 is the Kedro call and the kedro-skills tasks. They touch different modules and can be reviewed apart. Both wait for steward Story 180.1, which writes the lock they run on.
