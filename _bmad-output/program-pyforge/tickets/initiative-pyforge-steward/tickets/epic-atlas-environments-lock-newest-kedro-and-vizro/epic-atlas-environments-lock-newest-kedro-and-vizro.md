---
type: epic
title: "Atlas's environments lock the newest Kedro and Vizro (STEWRD-REQ-88)"
parent: initiative-pyforge-steward
covers: [STEWRD-REQ-88, STEWRD-CAP-167]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
status: done
risk: medium
refined: true
---

# Atlas's environments lock the newest Kedro and Vizro (STEWRD-REQ-88)

## Description

Minted 2026-12-24 from the station Dream's entry of that date, "The atlas-family environments lock the newest Kedro and Vizro, and dagster waits for typer". The operator ruled that the estate starts from the newest versions conda-forge has, for all libraries, and that the environments that carry atlas move as a separate effort. Those four environments locked `kedro` 1.6.0 and `vizro` 0.1.60 because the atlas member's own manifests floored them loosely, and the estate refresh does not move a member's floors.

## Outcome

The four environments that carry atlas lock `kedro` 1.9.0, `vizro` 1.0.1 and `kedro-telemetry` 0.9.0, by floors the manifests declare, and a test holds the lock to them. The upstream to-do list says why `dagster` stays at 1.13.28 and that `kedro-mcp` does not import, and the library catalog says what is installed.

## Requirements

- STEWRD-REQ-88 (FR-89): `pixi.lock` shall hold `kedro` 1.9.0, `vizro` 1.0.1 and `kedro-telemetry` 0.9.0 or later in each environment that carries atlas, by declared floors. ← STEWRD-CAP-167
- STEWRD-CAP-167: `docs/governance/pin-policy.yaml` shall declare every held package once, so the estate's library and BMAD pins move on one policy-driven, measured, repeatable path.

## Done when

- Stories 180.1 and 180.2 are done.
- `pixi.lock` holds `kedro` 1.9.0, `vizro` 1.0.1 and `kedro-telemetry` 0.9.0 or later in `pyforge-atlas`, `pyforge-container`, `pyforge-foundry-full` and `pyforge-foundry-full-stack`, on each platform they lock; the test that says so fails on the lock as it stood.
- `pixi lock --check` exits 0 under the pinned pixi, an install from the lock passes in a clean clone, and `environment.yaml` is as its export writes it.
- The lock's diff holds no mover the Dream entry does not name.
- `upstream-todos-check` and `llms-full-check` exit 0 with the two items and the catalog's lines in place.

## Boundaries

- Non-goal: atlas's own code, which atlas's Epic 59 moves; the floors other member packages declare in their own manifests; the lab environment's floors; `recipes/`; a cap on `typer`, `fastmcp` or `dagster`.
- `dagster` keeps the floor `>=1.13.28` with no cap. When its command-line packages accept the estate's `typer`, the floor is raised to that release and the lock written again: a lock keeps a record its spec allows.
- Left for the operator's ruling: in `pyforge-atlas` on linux-64, nine libraries the atlas member floors are locked below conda-forge's newest (`pandas`, `pydantic`, `pandera`, `numpy`, `filelock`, `openlineage-python`, `opentelemetry-api`, `opentelemetry-sdk`, `a2a-sdk`); on osx-arm64-min `pydantic` is at the newest already, and on win-64 `opentelemetry-api` and `opentelemetry-sdk` are. The Dream entry gives each version and the trial that failed with all of them raised, and names what it did not compare at all: what the atlas feature of the root `pixi.toml` declares for itself, and `python`, held at 3.14.10. `flask-caching` moved back from 2.5.1 to 2.4.1, since `vizro` 1.0.1 asks for it below 2.5.
- Touch point: the four knowledge bases under `.claude/docs/` (Kedro, its ecosystem, Kedro-Viz, Vizro) belong to the pyforge-pipeline-workbench planning change. The pyforge-pipeline-workbench change, merged as `f41c55f5` before this close, carries their corrected lines on what atlas's environments hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
- dream — docs/dreams/pyforge-steward.md, the entry of 2026-12-24, "The atlas-family environments lock the newest Kedro and Vizro, and dagster waits for typer"

## Notes

- Decision: 2026-12-24, two Stories. 180.1 moves the floors and the lock and adds the test that reads the lock; 180.2 records what would not move and brings the catalog up to date. The lock moves in one Story so its diff can be read against one list of movers.
- Decision: 2026-12-24, `dagster` stays at 1.13.28 and `kedro-mcp` stays declared. Both are this session's decisions, recorded on the Dream entry with their reasons; the operator's words cover the move, not these two holds.
