---
companion-of: spec-pyforge-doctor
capability: CAP-77
---

# Live-proof-only surfaces

DOCTOR-CAP-77's catalog. Each row is a real, currently-existing surface where a dev
pass's own self-report is structurally not evidence — the only thing that
proves it is a real round-trip against something outside the repo. Every
"How to prove it live" cell names a mechanism that already exists; a surface
with none is marked so explicitly rather than left implying one exists.

**Surface globs** (added 2026-09-20, Story 26.1's amendment): the hand-authored repo paths
that *are* the surface, as `pathlib`-style globs relative to the repo root. `sources/
live_proof_surfaces.py` matches a PR's changed paths against this column and nothing else —
never a keyword pulled from the prose (the first attempt's "cluster"/"deck"/"docker"
substring fallback matched `docs/how-to/ocp-cluster-bringup.md`, `docs/how-to/
presentation-deck.md` and `recipes/docker/recipe.yaml`, none of them a live-proof surface).
A row with an empty cell is never diff-matched; it stays in the catalog as a documented
surface and is reported only when asked for by name. Adding or moving a surface means
editing this column, never the source module.

| Station | Surface | Why a static/self-report pass misses it | How to prove it live | Cost | Surface globs |
|---|---|---|---|---|---|
| herald | Live webhook host | `webhook_host.py`'s ASGI wiring can be structurally correct and still never actually accept a real signed request. | `HERALD_LIVE_WEBHOOK=1` opt-in; `test_webhook_live_smoke.py` (real `daphne`, signed POST over loopback, including Story 19.2's restart case); `docs/how-to/run-herald-live-backend-locally.md` and `herald-ship-local` for a persistent local host. | Opt-in only, never in the default gate — a real subprocess + real socket for the smoke test; the how-to path needs the local platform host and sidecar. | `src/shared/packages/pyforge-herald/src/pyforge/herald/webhook_host.py` |
| herald | PPTX export needs a real Chrome/Chromium | A missing browser is an environment fact, not something the code alone proves. | `chrome_available()` (`scripts/deck_export.py`) checks for a real binary before the `--pptx` targets run; skips with a named reason instead of crashing when absent (Story 23.3). | Cheap (a binary-existence check) — already solved, listed as the pattern the other rows should match. | `scripts/deck_export.py` |
| scribe | Postgres+pgvector cluster | Scribe's tests read/write a real database; a mock passes without proving the real schema or the vector extension work. | `scribe-pg-up` starts the local cluster first. "CI has a service container" is not a substitute for running this locally before trusting a red suite. | A real local Postgres process; not covered by `pr-preflight`. | `src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store_pg.py`, `src/shared/packages/pyforge-scribe/src/pyforge/scribe/embeddings.py` |
| atlas | Chromium/DuckDB/WASM pipeline | The pipeline's own correctness depends on a real headless-browser render and a real DuckDB/WASM runtime, neither reproducible from static review. | No single documented live-proof command as of this writing — **named gap, not a fabricated mechanism.** | Unknown; needs atlas's own scoping before a Doctor finding can cite a concrete proof step. | `src/shared/packages/pyforge-atlas/wasm/**`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/duckdb_writer.py`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/**` |
| warden | Live OSV-scanner / CISA-KEV / EPSS feeds | A compliance verdict is only as current as the live feed it queried; a stale local cache can pass while the real upstream data has moved. | `warden scan` queries the live feeds directly at scan time — the proof IS the scan, not a separate step. | Live network calls per scan; rate-limited by the upstream services. | `src/shared/packages/pyforge-warden/src/pyforge/warden/feeds.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/vuln.py` |
| guild (cross-station) | `guild-container` / `container` (docker, podman) | An image can build and even run locally while still being broken in the actual container runtime path the fleet ships through. | `pixi run -e <env> container` / `guild-container` build+run tasks (docker and podman variants both exist). | Needs a real Docker or podman daemon; not covered by `pr-preflight`. | `Containerfile`, `src/platform/Containerfile`, `src/platform/compose/**/Containerfile`, `.dockerignore`, `scripts/container-gates*` |

## Reference pattern already solved elsewhere in this Spec

DOCTOR-CAP-14 (installed-vs-upstream `bmad-method` drift) already does the thing
every row above should imitate for its own finding: a live query (npm
registry) that degrades silently and fails open when offline or unreachable,
never blocking or failing the check-suite on the network call alone
(DOCTOR-CAP-15). A DOCTOR-CAP-77 finding for any row above should follow this same
fail-open discipline once implemented — never treat "couldn't reach the live
surface" as itself a fail.
