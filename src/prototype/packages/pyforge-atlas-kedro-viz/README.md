# pyforge-atlas-kedro-viz — kedro-viz DAG mirror of pyforge-atlas

> The **real** DAG's kedro-viz view is continuously published from CI at
> <https://rxm7706.github.io/local-recipes/dashboard/kedro-viz/> (`/dashboard/kedro-viz/` on Pages; Epic 12/FR-62) — this
> stub-mirror prototype below is for offline/dependency-free exploration only.

A **dependency-free Kedro project that mirrors the _shape_ of the shipped
`pyforge-atlas` DAG** (`src/shared/packages/pyforge-atlas`) so it can be explored
with `kedro viz` and smoke-run with `kedro run` **without installing
pyforge-atlas's heavy stack** (pandas, DuckDB, Dagster, Vizro, …). Every node is
a stub passthrough and every dataset is a `MemoryDataset`; the value is the DAG
structure — pipeline grouping, node names, dataset flow, and storage layers.

It is **generated, not hand-maintained**: `tools/regenerate_from_atlas.py`
statically parses (AST — no imports, so none of pyforge-atlas's deps are needed)
each real `pyforge-atlas/.../pipelines/<name>/pipeline.py` `create_pipeline()`
and emits the matching stub pipelines + catalog + registry here. Re-run it
whenever pyforge-atlas changes so the viz never drifts.

## Regenerate + run

```bash
pixi run -e pyforge-atlas regenerate-kedro-viz-proto   # re-mirror + render docs/dag.svg (dag.drawio needs graphviz2drawio)
pixi run -e pyforge-atlas kedro-run-proto              # <1 s smoke run (77 stub tasks)
pixi run -e pyforge-atlas kedro-viz-proto              # interactive DAG in the browser
pixi run -e pyforge-atlas capture-kedro-viz-proto      # snapshot the REAL kedro-viz UI (dark), full + per-pipeline → docs/kedro-viz-*.png + gallery.html
# static SPA export: `cd` here, then `kedro viz build`  (build/ is gitignored)
```

Both `kedro` and `kedro-viz` are already in the `pyforge-atlas` pixi env.

## The DAG (mirrors pyforge-atlas — 77 nodes across 7 pipelines)

| Pipeline | Nodes | What it mirrors in pyforge-atlas |
|---|---|---|
| `core` | 13 | conda-forge enumeration + dependency graph / feedstock health / downloads |
| `vcs_health` | 19 | VCS & feedstock health signals |
| `pypi_intelligence` | 15 | PyPI intelligence + the recommend chain |
| `vulnerability` | 14 | KEV / EPSS / CWE feeds + advisory matching |
| `seed_gaps` | 9 | read-only seed-freshness gap reports |
| `universal_sbom` | 6 | purl export, universe SBOM, inventory-match |
| `derived_artifacts` | 1 | regenerated downstream artifacts |

Node counts include the zero-input **extraction** stubs the generator adds for
each free/raw input so `kedro run` executes end-to-end on MemoryDatasets.

## Rendered images

Two flavors, both under `docs/`:

**1. The actual kedro-viz UI (dark, full + per-pipeline)** —
`capture-kedro-viz-proto` drives the **live `kedro viz run` server** (its API can
filter per pipeline; the static `kedro viz build` export can't route `?pid=`) and
screenshots the real kedro-viz SPA in headless Chrome (playwright), selecting each
pipeline through the in-app dropdown. Pixel-faithful to `kedro viz`; dark theme +
feature-tour popup pre-seeded into kedro-viz's own localStorage:

- **`docs/kedro-viz-dag.png`** — the full `__default__` DAG (77 nodes / 81
  datasets / 2 params). Dense at fit-to-view — use the gallery to zoom.
- **`docs/kedro-viz-<pipeline>.png`** — one per pipeline (`core`, `vcs_health`,
  `pypi_intelligence`, `vulnerability`, `seed_gaps`, `universal_sbom`,
  `derived_artifacts`). Each auto-fits, so node names are legible.
- **`docs/kedro-viz-gallery.html`** — a **self-contained** dark viewer (no CDN):
  pipeline tabs + zoom buttons + scroll-to-zoom + drag-to-pan + double-click-reset,
  so the large pipelines can be zoomed and panned to read every node name. Open it
  directly in a browser.

**2. Static Graphviz renders** — `regenerate-kedro-viz-proto` also renders
always-accurate vector images (via Graphviz `dot` + `graphviz2drawio`), a cleaner non-native layout that stays legible when
zoomed and never goes stale:

- **`docs/dag.svg`** — the full DAG (zoomable; dataset ellipses colored by
  storage layer, function nodes clustered per pipeline). Plus
  **`docs/dag-<pipeline>.svg`** — one per pipeline.
- **`docs/dag.drawio`** — the same DAG as an **editable** diagrams.net file (open
  in draw.io, the VS Code Draw.io Integration extension, or diagrams.net web). Written only where `graphviz2drawio`
  is installed: no estate environment carries it since the task moved to `pyforge-atlas` (steward Epic 159, ruling 8),
  so a regeneration there prints `graphviz2drawio unavailable` and keeps the committed file.

Dataset **layers** (the kedro-viz left rail) are copied from the real
`pyforge-atlas` catalog's `kedro-viz.layer` metadata (`raw` API feeds → `atlas`
compute → `views` → `derived`), falling back to a dataset-name heuristic.

## What it is NOT

- **Not pyforge-atlas.** The real ported logic lives in
  `src/shared/packages/pyforge-atlas`; this is only a viz/docs stub of its shape.
- **No IO.** Every dataset is a `MemoryDataset` — no DB, network, or DuckDB.
- **The outputs are machine-authored.** `pipelines/*.py`, `pipeline_registry.py`,
  `conf/base/catalog.yml`, and `conf/base/parameters.yml` are emitted by the
  generator — edit `tools/regenerate_from_atlas.py`, never the outputs.
