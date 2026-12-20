---
title: 'Register GraphStore as CAP-18 plugins (Story 4.1)'
type: feature
ticket: 1
created: '2026-08-24'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context:
  - src/shared/packages/pyforge-core/src/pyforge/core/hooks.py
  - src/shared/packages/pyforge-core/README.md
warnings: []
deferred: []
baseline_revision: 'e96b852227b36bb28cbc62cd44dd5071057081fe'
---

<intent-contract>

## Intent

**Problem:** Compile and recall still construct `FlatFileGraphStore` in-process. Swapping the recall store (steward S-28.1 PG driver) would fork those callers instead of loading a second plugin on the shared SCRIBE-CAP-18 contract.

**Approach:** Publish a scribe-owned `HookSpec` on `pyforge.core.hooks`. Wrap today's `FlatFileGraphStore` as the default plugin. Reserve a second plugin slot for the durable PG driver without implementing PostgreSQL/pgvector. Resolve the store through the registry; keep `compile.py`/`recall.py` on the `GraphStore` protocol.

## Boundaries & Constraints

**Always:**
- Consume `pyforge.core.hooks` (`HookSpec`, `HookPlugin`, `PluginRegistry`, `ENTRY_POINT_GROUP`). Do not add `pluggy` or a station-local `pyforge.scribe.hooks` / `pyforge.scribe.plugins` entry-point group.
- Default backend remains `FlatFileGraphStore` (injected `store_path`). Tests that pass `store=` keep working.
- `compile.py` and `recall.py` (and CLI recall) obtain a store via a factory that uses the protocol only — no engine client imports outside a concrete adapter.
- Recall / memory completeness is never published via `publish_verdict` as a PR quality-gate verdict. Warden owns PR-gate verdicts.
- Write specs under `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/` literally. `BMAD_ACTIVE_PROJECT=pyforge-scribe` only — never `scripts/bmad-switch`.

**Block If:** none.

**Never:**
- Do not implement PostgreSQL, pgvector, SQL, or a SQLite-over-RWX driver (steward Epic 28 / SCRIBE-CAP-14).
- Do not change GraphStore protocol methods or FlatFile persistence format.
- Do not make Scribe a Kedro project. Do not invent scorecard metrics. Do not drain other stories.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Default plugin | Registry loads `pyforge.core.hooks`; no extra plugins | Factory returns a `FlatFileGraphStore` at the given path; compile/recall behave as today | No error |
| Reserved PG slot | Second plugin registered in-process with owner `steward` on the same spec name (test double, not PG) | Factory can select it; compile/recall still talk only to `GraphStore` | Unknown owner → `PluginError` |
| Injected store | `compile_graph(..., store=existing)` | Plugin path is not required; existing store is used | No error |
| Second verdict | Plugin calls `publish_verdict` for Warden's process / a spec it does not own | `SecondVerdictError` | Owner-matched publish of a non-gate payload is unused here |
| No competing gate | Factory / recall path | No `publish_verdict` of recall completeness as a PR gate | Asserted by test (no call / no Warden verdict) |
| Parallel group | `pyproject.toml` would declare `pyforge.scribe.hooks` | Forbidden — only `pyforge.core.hooks` | Core conformance already fails this |

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-core/src/pyforge/core/hooks.py` — **read-only**. `HookSpec`, `PluginRegistry.register`/`load_entry_points`/`invoke(..., spec_name=)`, `publish_verdict`/`SecondVerdictError`, `ENTRY_POINT_GROUP = "pyforge.core.hooks"`. `invoke` filters by `spec_name` only (all matching plugins run).
- `src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store.py` — keep `GraphStore` + `FlatFileGraphStore`. Add plugin wrapper + constants: `GRAPHSTORE_HOOK_SPEC = HookSpec(name="pyforge.scribe.graph_store", owner="scribe")`; `PG_GRAPHSTORE_OWNER = "steward"` (reserved slot for S-28.1); `FlatFileGraphStorePlugin` with `hook_spec`/`owner="scribe"`; `call("around", context)` reads `context["store_path"]`, writes `context["store"]`.
- `src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store_plugins.py` — **new** factory `open_graph_store(store_path, *, registry=None, owner="scribe")`: `load_entry_points()` when no registry is passed; register `FlatFileGraphStorePlugin` only if no matching scribe-owner plugin is present; select by `owner` and call that plugin's `around` (do not `invoke` the whole spec). Never import psycopg/pgvector.
- `src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:127-130` — when `store is None`, call `open_graph_store(store_path or default_store_path(repo_root))` instead of constructing `FlatFileGraphStore` here.
- `src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py:279` — `recall_cmd` uses `open_graph_store(default_store_path(repo_root))` instead of `FlatFileGraphStore(...)`.
- `src/shared/packages/pyforge-scribe/pyproject.toml` — `[project.entry-points."pyforge.core.hooks"]` `scribe-graphstore-flatfile = "pyforge.scribe.graph_store:FlatFileGraphStorePlugin"`. Do **not** declare a PG entry point (class does not exist).
- `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plugins.py` — **new**; covers every matrix row.
- Existing `tests/unit/test_graph_store.py`, compile/recall tests — **read-only unless** a constructor path breaks; keep injecting `store=` in compile tests.

## Tasks & Acceptance

**Execution:**
- `src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store.py` -- add HookSpec constants + `FlatFileGraphStorePlugin` wrapping the existing adapter -- default SCRIBE-CAP-18 plugin
- `src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store_plugins.py` -- factory + reserved steward-owner slot (no PG impl) -- callers stay protocol-only
- `src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py` -- default store via factory -- no fork to swap backends
- `src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py` -- recall uses factory -- same default plugin
- `src/shared/packages/pyforge-scribe/pyproject.toml` -- declare flatfile on `pyforge.core.hooks` -- canonical group only
- `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plugins.py` -- unit-test the I/O matrix -- including fake second plugin, not Postgres

**Acceptance Criteria:**
- Given the existing GraphStore port, when this story completes, then today's flat-file backend is the default plugin on `pyforge.core.hooks`.
- Given a second in-process plugin registered for the reserved steward owner (stand-in for S-28.1), when the factory selects that owner, then compile/recall still use the GraphStore protocol and no PostgreSQL/pgvector code is added.
- Given recall completeness, when the factory or recall path runs, then it is not published as a PR quality-gate verdict.

## Design Notes

`invoke` runs every plugin with the same `spec_name`. The factory therefore **selects by `owner`** (default `scribe`; reserved `steward` for PG) and calls that plugin's `around` itself rather than invoking the whole set. S-28.1 later adds a real class and an entry point named e.g. `scribe-graphstore-pg`; this story only reserves the owner string and proves a second plugin can register without forking callers.

Do not wrap `FlatFileGraphStore` in a second persistence format. The plugin is a registration/lifecycle adapter around the existing class.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).

## Spec Change Log

- 2026-08-24 review: Code Map told the factory to `invoke(..., spec_name=)` which would run every plugin on the spec. Amended Code Map to match Design Notes (select by owner, call `around` on the selected plugin). Avoids re-deriving a factory that would construct both flat-file and a future PG store in one compile. KEEP: owner-based selection; no PG implementation.

## Review Triage Log

### 2026-08-24 — Review pass
- intent_gap: 0
- bad_spec: 0
- patch: 6: (high 0, medium 3, low 3)
- defer: 0
- reject: 12
- addressed_findings:
  - `[medium]` `[patch]` spy that `compile_graph` without `store=` calls `open_graph_store`
  - `[medium]` `[patch]` spy that `recall_cmd` calls `open_graph_store`
  - `[medium]` `[patch]` register default FlatFile plugin only if no scribe-owner plugin is already present after entry-point load
  - `[low]` `[patch]` missing `store_path` in around context raises `PluginError`
  - `[low]` `[patch]` extend no-`publish_verdict` source scan to `compile.py` and `graph_store.py`
  - `[low]` `[patch]` Code Map no longer documents `invoke` for store resolution

### 2026-10-08 — Review pass (follow-up)
- verdicts: 28 findings — high 0, medium 2, low 3, false 2, maybe-false 0; routed: patch 2, defer 18, reject 6
- findings:
  - `[medium]` `[patch]` `PYFORGE_GRAPHSTORE_OWNER` unset in tests when `owner=` omitted — added `test_open_graph_store_honors_pyforge_graphstore_owner_env`.
  - `[medium]` `[patch]` No test that scribe-owner flatfile is not double-registered — added `test_open_graph_store_skips_flatfile_when_scribe_plugin_present`.
  - `[medium]` `[defer]` Runtime `load_entry_points()` + register-if-missing guard still untested — evidence: no `load_entry_points` in scribe tests; in-process guard now covered.
  - `[medium]` `[defer]` Diff bundles PG/plane entry points and protocol/format changes beyond Story 4.1 — pre-existing on main from Stories 28.1+ / semantic recall; not introduced by this follow-up.
  - `[medium]` `[defer]` CLI `graph compile` stale_count line untested at CLI boundary — location: `src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py`.
  - `[medium]` `[defer]` CLI `capture --transcripts` warning forwarding untested — location: `src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py`.
  - `[low]` `[defer]` Empty `PYFORGE_GRAPHSTORE_OWNER` could select wrong owner — location: `src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store_plugins.py`.
  - `[low]` `[defer]` Duplicate hook_spec+owner plugins pick first match — location: `src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store_plugins.py`.
  - `[low]` `[defer]` DSN injected into context for all owners — location: `src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store_plugins.py`.
  - `[low]` `[reject]` SKILL.md not updated for env vars — fix adds docs surface beyond 4.1; agent contract lives in AGENTS.md / station skill elsewhere.
  - `[low]` `[reject]` Index build lacks compile store lock — separate concurrency story; compile lock already landed elsewhere.
  - `[false]` `[reject]` `_IN_FLIGHT_STORY_STATUSES` `"review"` vs `"in-review"` — ledger uses `in-review`; compile module includes it (verified in tree).
  - `[false]` `[reject]` `_index_refresh_declared` paths not anchored — out of 4.1 graph-store scope.
  - `[medium]` `[defer]` `query_similar` on protocol vs spec Never — steward/semantic stories; spec 4.1 frozen as historical contract.
  - `[medium]` `[defer]` `compiled_at` JSON field vs spec Never — staleness story scope.
  - `[medium]` `[defer]` `scribe-graphstore-pg` in pyproject vs spec Code Map — S-28.1 shipped PG plugin; test encodes current estate.
  - `[low]` `[defer]` `_RecordingStore` omits `query_similar` — tests do not call semantic path on double; defer until double needs semantic matrix row.
  - `[low]` `[defer]` PluginError uncaught in compile/cli — acceptable fail-fast for misconfigured hooks.
  - `[low]` `[defer]` Non-ISO `compiled_at` in persisted JSON — flat-file robustness, not 4.1 plugin registration.
  - `[low]` `[defer]` Failed entry-point load aborts default store — core hooks loading policy, not scribe-specific.
  - `[medium]` `[reject]` Split entire branch diff to 4.1-only — retrospective; work already merged incrementally on main.
  - `[low]` `[reject]` Concurrent index vs compile on graph.json — operational concern, not SCRIBE-CAP-18 registration defect.
  - `[low]` `[reject]` Atlas owner undocumented in factory docstring — plane driver is Story 2.6+ scope.
  - `[medium]` `[reject]` Staleness doc vs `_apply_staleness` implementation — compile staleness story, not factory.
  - `[low]` `[reject]` Source-text-only `publish_verdict` scan — runtime test `test_factory_and_recall_do_not_publish_verdict_as_pr_gate` covers primary path.

## Auto Run Result

Status: done

Summary: Follow-up review on already-landed SCRIBE-CAP-18 graph-store wiring. Closed two verification gaps: env-driven owner selection and in-process “register flatfile only if no scribe plugin” guard.

Files changed (this run):
- `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plugins.py` — env owner + duplicate-registration guards
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md` — surface reconcile for test path
- this spec — follow-up triage log and run result

Review: 2 medium patches applied; 18 deferred (mostly later-story scope on main); 6 rejected as out of scope or false. Prior pass (2026-08-24) patches remain in tree.

Follow-up review recommendation: false (follow-up pass; no high patches).

Verification: `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` — 424 passed, 11 skipped; `python scripts/spec_surface_reconcile.py` — OK.

Residual: Entry-point load + conditional flatfile registration at runtime is still unintegration-tested; PG/plane/protocol evolution intentionally lives in later stories (28.1, semantic recall). Production CLI compile/recall default owner `scribe` unless `PYFORGE_GRAPHSTORE_OWNER` is set.

## Criteria from v6 epics.md (Story 4.1)

As a scribe operator,
I want `FlatFileGraphStore` (and the Epic 28 PG driver) as plugins on the shared contract,
So that swapping a recall store does not fork scribe.

**Type:** feature • **Effort:** M • **Deps:** — (cross-station: steward:S-32.1) • **FR/AD:** canopy:FR-45 • canopy:AD-21
**Given** the existing `GraphStore` port **When** this story completes **Then** today's flat-file backend is the default plugin
**And** the durable PG driver (steward S-28.1) registers as a second plugin, not a fork
**And** recall completeness is not published as a PR quality-gate verdict
