# T12 estate prior art for replaceable parts — digest

Paths are relative to the root of this repository. Static reading only; nothing was run.
Aliases: `PC/` = `src/shared/packages/pyforge-core/src/pyforge/core/`; `A/` = `src/shared/packages/pyforge-atlas/`; `AP/` = `A/src/pyforge/atlas/`; `DP/` = `src/shared/packages/django-pyforge/src/django_pyforge/`; `PF/` = `src/platform/`; `PI/` = `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/`.
The brief's path `A/dashboard/` does not exist; the dashboard is at `AP/dashboard/`.

## Q1 Dashboard

Build and pages
- `build_dashboard()` returns a `vm.Dashboard` subclass, registers each page's data function in Vizro's `data_manager`, and builds offline without starting a server. — AP/dashboard/app.py:1-14, :1004-1028, :1330 [high]
- A page is a frozen `PageDef` (id, title, cli, kind, note, filters, one optional chart, access_column). — AP/dashboard/app.py:92-127 [high]
- Registration is a literal tuple, `PAGE_INVENTORY`, of 34 pages (22 bsl-shell, 4 report-artifact, 3 grounded-data, 2 no-bsl-shell, 2 live-scan-artifact, 1 factory); no plug-in or auto-discovery path was found. — AP/dashboard/app.py:130-423 [high]
- A feature flag (`pyforge.atlas.board_projections`) swaps some entries for `PROJECTED_PAGES` variants. — AP/dashboard/app.py:427, :577-590 [high]
- The common page shape is a provenance/legibility Card, an AgGrid fed by a lazily registered loader, then the declared filters and chart. — AP/dashboard/app.py:708-734 [high]
- A filter is built only when the data has rows, and a declared column the loader does not return raises. — AP/dashboard/app.py:653-699 [high]

Data
- Loaders do not use the Kedro catalog: they hard-code Parquet relative paths that "mirror" `catalog.yml`, read them as Ibis/DuckDB tables, and query them through Boring Semantic Layer (BSL) models. — AP/dashboard/data.py:1-16, :28-99; AP/semantic/models.py:43-48 [high]
- The data root is the atlas member's `data/`, overridable by `PYFORGE_ATLAS_DATA_ROOT`. — AP/dashboard/data.py:127-142 [high]
- A missing Parquet yields an empty typed frame, never invented rows. — AP/dashboard/data.py:11-15 [high]
- Two live-scan pages start a `pixi run` subprocess from a Dash action (path must exist; argv list; 900 s timeout), then rewrite the page's cached Parquet. — AP/dashboard/scan_submit.py:194-246; app.py:737-770 [high]

Serving, guards, tests
- The only live serve path is task `dashboard-serve`: Vizro's `.run()` on 127.0.0.1:8050, foreground, no base path, no daemon. — scripts/dashboard_serve.py:19-32; pixi.toml:3085-3088 [high]
- No sign-in, session or role check exists in `AP/dashboard/`; `access_column` only makes the static export refuse. — AP/dashboard/app.py:124-127; AP/dashboard/static_export.py:25-28 [high]
- The platform host does not mount Vizro, and a test asserts that it does not; the host's `/stations/atlas/board/` is a Django JSON view over five fixture rows with role filtering. — PF/tests/test_host_board_row_isolation.py:217-231; src/shared/packages/django-atlas/src/django_atlas_portal/board.py:27-46 [high]
- The published form is a static export of the same Dashboard object (vendored plotly.js, filters and Run buttons dropped, tables capped), flag-gated, built by a weekly CI job and mounted on GitHub Pages at `/dashboard/vizro/`. — AP/dashboard/static_export.py:1-37; pixi.toml:3062-3064; .github/workflows/kedro-viz-publish.yml:37-38; .github/workflows/pages.yml:156-168 [high]
- Tests: an offline object-build gate, controls/provenance/parity tests, and a Playwright e2e that spawns a real server on a free port over fixture Parquet. — A/tests/integration/dashboard/test_dashboard_dryrun.py:1-20; test_dashboard_e2e.py:47-61; pixi.toml:3090-3093 [high]

Conventions in DESIGN.md and EXPERIENCE.md
- DESIGN fixes: reads only through BSL models (pyforge-atlas:AD-8); honest-empty; a data build stamp on every page (pyforge-atlas:AD-17); agent-legible header card (NFR-8); a closed set of `kind` values; write-path CLIs surfaced as latest-report only; one "non-authoritative" badge. — PI/DESIGN.md:67-102 [high]
- EXPERIENCE fixes: honest-empty states the gap (no endless spinner); every CLI flag becomes a visible Filter; the dashboard never triggers a write; navigation follows triage, detail, remediation; report pages show "as of" and distinguish no-report / available / failed. — PI/EXPERIENCE.md:34-58 [high]

## Q2 Orchestrator

- Only `orchestration/definitions.py` may import `dagster`/`kedro_dagster`; it is described as replaceable glue. — AP/orchestration/definitions.py:1-9; A/AGENTS.md:23-26 [high]
- `KedroProjectTranslator` translates the project (env from `KEDRO_ENV`, default `local`) into one `__default__` job; every other job is an op subset of it. — AP/orchestration/definitions.py:95-100, :789-857 [high]
- The glue adds schedules, three bootstrap profiles, a retry policy (2 retries, exponential) and a per-op `dagster/max_runtime` tag. — AP/orchestration/definitions.py:11-20, :250-372 [high]
- `dagster/max_runtime` is enforced only by a Dagster daemon, which has not been brought up. — AP/orchestration/definitions.py:233-238 [high]
- The executor is `in_process` and is load-bearing: run-admission file locks are taken inside a hook op, so a multiprocess, k8s or celery executor would drop them before the first node. — A/conf/base/dagster.yml:8-26; AP/admission.py:75-78 [high]
- Twelve UTC schedules are defined (weekly bootstrap Sunday 02:00, ten cadence jobs hourly to weekly, a Monday wiki lint); the Phase P job deliberately has none. — AP/orchestration/definitions.py:115-224, :827-896 [high]
- Four sensors exist (PyPI feed, VCS feed, fleet inventory, new wiki document); they ship STOPPED and the upstream ones default to an offline no-op source. — AP/orchestration/definitions.py:388-412, :859-902 [high]
- `defs` is built at import; no task or chart found starts `dagster dev`, a webserver or a daemon (the webserver is only a declared dependency). — AP/orchestration/definitions.py:913-916; pixi.toml:2458, :3025-3027 [high for pixi.toml and src; medium elsewhere]

Who launches a run today
- Kedro CLI (`pyforge atlas run`), MCP tools, the bootstrap task and the weekly CI job; not Dagster. — AP/__main__.py:25-37; pixi.toml:3004-3007; .github/workflows/kedro-viz-publish.yml:252-255 [high]

Run admission (`admission.py`)
- A Kedro hook takes one `flock` file lock per dataset in `pipeline.all_outputs()`, sorted order, before the run; releases after the run or on error. — AP/admission.py:12-20, :813-851 [high]
- Default is reject-fast with the holder named; `--params admission_wait_seconds=N` opts into one shared-deadline poll, not an ordered queue. — AP/admission.py:19-20, :518-602, :786-790 [high]
- It assumes many concurrent runs are fine when output sets are disjoint, one writer per dataset, and a single machine (NFS `flock` called unreliable). — AP/admission.py:22-37 [high]
- The lock store is the sibling `<data_root>.locks`, so two checkouts sharing a data root contend. — AP/admission.py:79-90, :219 [high]
- Hook order relies on `tryfirst=True`, because Kedro registers plugin entry points after `settings.HOOKS`. — AP/admission.py:38-49; A/src/pyforge/atlas/settings.py:16-21 [high]
- Documented gaps: a raising later hook or a failed Dagster run can leave locks held until process exit (DW-AD23-2). — AP/admission.py:50-74 [high]
- A plain run leaves out `query_plane_cache` and `universal_sbom`; `catalog_index` is also kept out of `__default__`. — AP/pipeline_registry.py:11-18, :39-43 [high]

## Q3 Analytical store

DuckDB uses
- In memory for dashboard and BSL reads, and for scanning the estate Parquet cache. — AP/semantic/models.py:43-48; AP/query_plane_cache.py:18-27 [high]
- File-backed `atlas.duckdb` ("query plane") has one writer module with a file lock; readers open `read_only=True`; any other file name is refused. — AP/duckdb_writer.py:1-7, :18-20, :47-67 [high]
- Live PostgreSQL is reached by `ATTACH ... (TYPE POSTGRES, READ_ONLY)` on that handle. — AP/live_attach.py:53-74 [high]
- One boot script opens the in-process face and, only when the stack is up, a `duckdb-server` HTTP/Arrow face fixed on port 3000. — AP/query_plane_boot.py:1-35; pixi.toml:3033-3035 [high]
- The platform setting `QUERY_PLANE_ESTATE_DSN` defaults to `duckdb:atlas.duckdb`, refuses PostgreSQL DSNs, and is handed to DB-GPT and Langflow. — PF/config/settings/base.py:818-821; PF/config/estate_dsn.py:4-46; PF/dbgpt_integration/tasks.py:99-101 [high]
- The other "estate" store, the `query_plane_estate` Parquet (zstd), has a raw source that nothing produces yet (Story 36.3). — A/conf/base/catalog.yml:1549-1561; AP/pipeline_registry.py:13-16 [high]
- Web pods are asserted never to mount the writer's `.duckdb` file. — PF/tests/test_chart_invariants.py:926 [medium: docstring only read]

Parquet and dating
- The catalog uses 53 `pandas.ParquetDataset`, 16 `IncrementalParquetDataset`, 3 `DegradingParquetDataset` and many custom types under `data/<layer>/<name>/`; no entry sets Kedro `versioned:`. — A/conf/base/catalog.yml (counted by grep), :1-20 [high]
- Time is carried inside data: a per-row `fetched_at` with a TTL from `params:ttls.<name>`, and an append-only `SnapshotHistoryDataset` keyed on `snapshot_at`. — AP/datasets/incremental_parquet.py:49-75; AP/datasets/snapshot_history.py:49-60; A/conf/base/catalog.yml:603-609 [high]
- Provenance kinds are `file-mtime`, `row-fetched-at`, `snapshot-at`, `live-fetch` or `unavailable` with a reason; a Kedro-versioned dataset reports unavailable. — AP/provenance.py:94-130, :140-178, :241, :270, :298 [high]

BSL, Ibis, readers
- BSL `SemanticModel` builders are the metric layer, with Ibis expressions bound to a table the caller supplies, so metric definition is separate from data location. — AP/semantic/models.py:1-18, :29 [high]
- Readers differ: dashboard = BSL over Parquet paths; MCP `read_atlas_dataset` = Kedro `catalog.load` of any dataset name, returned whole; CLI = Kedro project commands, with no CLI verb mapped to the dataset read. — AP/dashboard/data.py:1-9; AP/mcp/tools.py:66-69, :155-215 [high]
- The natural-language tool returns a "not configured" or "deferred" receipt with `chart: None`; no live call is made. — AP/nl/query.py:1-19, :85-127 [high]

## Q4 Agent faces and skills

Atlas MCP server
- 13 tools on the official `mcp` SDK server (not FastMCP, not `kedro-mcp`): eight `run_<pipeline>_pipeline`, `read_atlas_dataset`, `list_atlas_pipelines`, `list_atlas_datasets`, `query_vizro_ai`, `query_trending_candidates`. — AP/mcp/server.py:49-145; AP/mcp/__init__.py:1-30 [high]
- `run_*` calls `KedroSession.run` synchronously and returns a receipt (pipeline, triggered_at, output names), never data. — AP/mcp/tools.py:128-152; AP/mcp/session.py:65-86 [high]
- Read results come in an envelope: `schema_version, dataset, provenance_kind, build_stamp, build_stamp_newest, reason, value`. — AP/mcp/tools.py:207-215 [high]
- Kill-switch flags gate triggers and reads. — AP/mcp/session.py:52-62; AP/mcp/tools.py:143-145, :188 [high]

Host mount and long runs
- `/stations/<name>/mcp` is POST-only; before any call it verifies a bearer RS256 assertion with audience `mcp:<station>` (401 missing/bad, 403 wrong station, 503 no verifier key), then rate-limits by `sub` (429, fail-closed), then routes to the sidecar or the in-process app. — DP/mcp_http.py:197-261; DP/mcp_auth.py:121-167 [high]
- The portal adds `start_run_pipeline` and `get_run` (both also take an `assertion` argument): start commits a `RunState` row and a handle (24 h), enqueues a Celery task, and get returns status/result to the same subject only. — DP/mcp_start_get.py:20-39; DP/supervisor.py:488-572, :1278-1299; DP/tasks.py:100-158 [high]
- Bounds default to 5 running per subject and 100 queued per station. — DP/supervisor.py:96-99, :378-420 [high]
- Atlas has no `STATION_VERBS` row, so start applies no role or flag check of its own (the flag check happens inside the run). — DP/station_cli.py:241-260, :318-328 [medium]
- **Deployed topology:** compose and chart set `MCP_HOST_SIDECAR_BASE_URL`, so the host proxies station MCP to the sidecar (the atlas skills still name that URL); the sidecar installs only the marshal portal and serves every other station, atlas included, an identity stub with one tool `station_face`. — PF/compose/compose.yml:188; PF/deploy/charts/platform/templates/_helpers.tpl:409-410; PF/mcp_host/settings.py:34-37; PF/mcp_host/app.py:5-10, :112-113; PF/compose/mcp-host/Containerfile:21, :27; DP/mcp_dual_era.py:64-77 [high as written; not run]

Kedro and Vizro agent tooling
- `kedro-mcp`, `kedro-skills`, `vizro-ai`, `vizro-mcp`, `vizro-e2e-flow` are declared in `local-recipes`; only `kedro-skills` is also in the `pyforge-atlas` env. — pixi.toml:2490-2491, :2508-2510, :2943; docs/reference/library-llms-full.md:446-451, :483-484, :1035 [high]
- The one MCP manifest lists only `conda_forge_server`; no config for `kedro-mcp`, `vizro-mcp` or `vizro-e2e-flow` was found in `.agents/`, `.claude/`, `.cursor/`, `.gemini/`, `.vscode/`, `conf/`, `src/`, `scripts/` or `.github/`. — .agents/mcp/servers.toml:19-22 [high]
- `kedro-mcp` is never imported (AST test plus absent-module test). — A/tests/unit/mcp/test_kedro_mcp_absent.py:1-12; A/AGENTS.md:23-26 [high]
- `kedro-skills` was run once: it installed the `catalog-config` skill (recorded version 0.1.1) and an AGENTS.md block in the atlas member. — A/.agents/skills/.installed.json:1-30; A/AGENTS.md:105-114 [high]
- The only `vizro_ai` use is a guarded import probe. — AP/nl/query.py:70-82 [high]

Skill layouts
- Station content skill: `.agents/skills/pyforge-atlas/` holds `SKILL.md`, `skill-brief.yaml`, versioned folders `0.1.x/pyforge-atlas/{SKILL.md, context-snippet.md, metadata.json, provenance-map.json}` and an `active` symlink; `.claude/skills/pyforge-atlas` links to it. — .agents/skills/pyforge-atlas/active/pyforge-atlas/SKILL.md:1-30 [high]
- Persona skill: `.agents/skills/bmad-agent-atlas/{SKILL.md, customize.toml, transcripts/}`; the persona may only consult the content skill, run `pyforge atlas` verbs and POST to the atlas MCP URL. — .agents/skills/bmad-agent-atlas/SKILL.md:63-80; customize.toml:7-40 [high]

## Q5 Feature flags

- One flagd JSON tree, `{"flags": {...}}`, with 110 flags, all `state: ENABLED`; default variant `on` 57, `off` 52, `local-recipes` 1 (the string flag `cutover_root`). — PF/config/flags.json (parsed) [high]
- Each entry has `state`, `variants`, `defaultVariant`, `metadata{owner, story, created, on_everywhere, cleanup_by}`; example `pyforge.atlas.vizro_static_boards`. — PF/config/flags.json:288-302 [high]
- A sibling `flag-overlays.json` picks variants per `dev`/`staging`/`production` (`PYFORGE_ENVIRONMENT`). — PF/config/flag-overlays.json:22, :134, :246; PC/flags.py:87-90 [high]
- Path resolution: `PYFORGE_FLAGS_PATH`, `FLAGD_OFFLINE_FLAG_SOURCE_PATH`, `/etc/pyforge/flags.json`, then walk up for the checkout tree. — DP/flags.py:47-59 [high]
- The host provider is OpenFeature flagd in FILE mode, configured in `AppConfig.ready()`; `evaluate_boolean(key, default)` reads it. — DP/apps.py:18-25; DP/flags.py:143-166, :197-200 [high]
- Station code asks via `read_boolean`, `kill_switch_on` (default ON), `require` (raises `FlagOff`) or `disabled_help`; agents can call an MCP `get_flag` mounted as station `flags`. — PC/flags.py:498-579; DP/mcp_http.py:124-133 [high]
- `read_boolean` returns the default with one stderr warning when the tree or key is missing or malformed; an unknown environment or bad overlay raises. — PC/flags.py:498-526 [high]
- `kill_switch_on` reads ON with no warning when no tree is in reach. — PC/flags.py:552-562 [high]
- The host provider raises `RuntimeError` for a named tree that is missing or unparsable; with no tree found it configures nothing. — PF/tests/test_openfeature_file_flags.py:310-327; DP/flags.py:189-194 [high]
- Reload without restart: the FILE watcher polls every 500 ms; `read_boolean` re-reads the file on each call. In a checkout with overlays the host pins a rendered copy, so host edits need a restart. — DP/flags.py:84-99, :143-149; PF/tests/test_openfeature_file_flags.py:391-404 [high]
- Tests cover both states with testing-kit helpers: `installed_flags`, `flag_states(key)`, `flagd_tree`, `assert_flag_off_verb`. — src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/flags.py:50-165; A/tests/integration/dashboard/test_vizro_static_export_flag.py:39-45 [high]
- The Dream requires: a `type: feature` story carries a `flag:` block (key, provider, per-environment default, scope, fallback, cleanup date) or a closed-list `flag-exempt:`; verification runs both states; OFF keeps old behaviour and frozen exit codes; an OFF CLI verb stays listed and refuses; cleanup 90 days after ON everywhere; a gate reds missing blocks, unknown keys, unread keys and overdue flags. — docs/dreams/feature-flag-governance.md:99-117, :130-135, :145-158; pixi.toml:1608-1609 [high]

## Q6 Ways of plugging in

| Mechanism | Contract | Declared | Loaded | Example |
|---|---|---|---|---|
| Station port | `invoker(method, url, headers, body) -> bytes`, one per process; `STATION_REMOTE=1` switches to HTTP | PC/station_port.py:17-77 | DP/station_port.py:1-40; wired PF/platformapp/users/apps.py:22-24 | host ASGI invoker, PF/config/station_port.py:12-52 |
| Entry-point group `pyforge.core.hooks` (the only custom group found; the rest is `project.scripts`) | `HookPlugin`: `hook_spec`, `owner`, `call(point, context)`; points before/after/around; a bad target raises; only the spec owner may publish a verdict | each station `pyproject.toml` (atlas :89-94, warden :33-43, steward :57-63, scribe :40-43, herald :67-71, mason :35-37, marshal :61-62, doctor :47-49, core :21-22); contract PC/hooks.py:36-174 | `load_entry_points()` called only by scribe graph_store_plugins.py:47 and marshal adapters/harness_bmadloop.py:2559-2561; others register in code (warden refuses the shared group, scanner_plugins.py:207-211) | store swap: `open_graph_store` picks a plugin by owner or `PYFORGE_GRAPHSTORE_OWNER`, scribe graph_store_plugins.py:25-60; protocol graph_store.py:60-72 |
| Portal discovery and mount | `PortalConfig(AppConfig)`: station_name, mount_token, mcp_token, urlconf, work_class, optional `mcp_asgi_app()` | DP/portals.py:13-29 | DP/discovery.py:11-16; DP/urls.py:13; PF/config/urls.py:43. Installed via a host tuple plus `station_apps.STATION_APPS`, PF/config/settings/base.py:31-58 | src/shared/packages/django-atlas/src/django_atlas_portal/apps.py |
| Portal MCP face | `mcp_asgi_app()` returns a Streamable HTTP ASGI app; ImportError skips it | DP/portals.py:27-29 | DP/mcp_http.py:136-154, :264-276; lifespans PF/config/asgi.py:196-197 | django_atlas_portal/mcp_asgi.py:16-31 |
| Per-station FastAPI | `register_station_api(station, version)` at `/stations/<s>/api/v<N>/`; routes must carry that prefix | PF/config/station_api.py:27-59, :155-182 | PF/config/asgi.py:137-151; routes are hard-coded if-branches for warden and herald (:147-152); herald optional import | `register_station_api("warden", 1)`, :186 |
| Supervised-run runner registry | `register_runner(station, tool, fn(payload))`, process-local dict | DP/supervisor.py:108, :343-353 | DP/tasks.py:140 | atlas registers when its MCP app is built, django_atlas_portal/mcp_asgi.py:10-31 |
| Kedro hooks | pluggy `@hook_impl`; `settings.HOOKS` plus auto-registered plugin entry points (LIFO); no `kedro.hooks` entry point declared by atlas | A/src/pyforge/atlas/settings.py:54-62 | Kedro session; kedro-dagster fires them from ops | four hooks: project TTL, observability, validation, admission; `cap18.py` wraps them as audit-only `pyforge.core.hooks` plugins (cap18.py:1-14) |
| Queue declaration | `route_task` table: queue per station, `priority`, `builds`; `TOOL_ROUTES`/`TASK_ROUTES` overrides | DP/queues.py:44-105 | Celery `task_routes`; worker `-Q` list PF/compose/compose.yml:243, :283 | mason build goes to `builds` (4 h limit), DP/queues.py:80-96 |

## Q7 Reverse-proxied and non-Django applications

- One ASGI callable routes HTTP in this order: station MCP, herald webhook forward, station FastAPI, Langflow bare health, `/langflow/*`, `/api/*` FastAPI, else Django; websockets and lifespan are dispatched in the same file. — PF/config/asgi.py:131-159, :162-213, :228-253 [high]
- Langflow is "Pattern A": an in-process FastAPI mount with its own PostgreSQL schema; DB-GPT is "Pattern B": a sidecar reached by Celery over REST. A registry records the choice and `asgi.py` raises if a Pattern-A engine has no mount. — PF/config/engine_patterns.py:1-36; PF/config/asgi.py:69-87; PF/dbgpt_integration/tasks.py:1-38 [high]
- Base path for Langflow is set by extending `root_path` only; stripping `path` lost the prefix in redirects. — PF/config/asgi.py:103-124 [high]
- The host applies no sign-in gate to `/langflow/`; Langflow's own login is the only one, and auto-login is forced off. — PF/config/settings/base.py:744-751 [high]
- Host sign-in is django-allauth OIDC with no local passwords; session and CSRF cookies are HttpOnly; no `SESSION_COOKIE_PATH` or `FORCE_SCRIPT_NAME` setting was seen in base settings. — PF/config/settings/base.py:238-252, :394-396, :624-668 [medium for the absence]
- Across the sidecar proxy only an allowlist of headers is forwarded, Authorization is replaced by the verified assertion, and `set-cookie` is dropped from responses. — DP/mcp_http.py:71-98, :298-311 [high]
- Chart ingress sends `/` to the one web service. — PF/deploy/charts/platform/templates/ingress.yaml:24 [high]
- mybmad is only a link tile to its own process, never a Django mount. — DP/sidecars.py:1-38 [high]
- No code proxies Vizro or any other Dash app. — PF/config/asgi.py:131-159 [high]
- The unifying strategy puts Vizro in Lane 3 (`python-board-engine`, Vizro over BSL, behind the front door), says "Lane 3 is reverse-proxied Vizro, not a React analytics SPA", HTMX owns actions, and Django views must not import Kedro or Vizro. — docs/dreams/pyforge-unifying-strategy.md:179-182, :196, :336, :419-421 [high]
- The same document records that the real Vizro board is asserted absent from the host. — docs/dreams/pyforge-unifying-strategy.md:622 [high]

## Q8 Airflow

- No Airflow or `kedro-airflow` in `pixi.toml`, station manifests, the Kedro catalog or package imports. — searched pixi.toml, src/shared/packages/*/{pyproject,pixi}.toml, src/ [high]
- Names appear only as data in an atlas seed list and in a mapping test. — A/conf/base/seeds/discovery_aoss_free_python_seed.json:107-146; A/tests/unit/pipelines/pypi_intelligence/test_mapping_tiers.py:100-139 [high]
- Planning rules it out as the refresh mechanism, and a test asserts it. — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md:425; A/tests/unit/test_query_plane_parquet_cache.py:90-107 [high]
- The atlas PRD excludes `airflow-server` for a SQLAlchemy conflict with the orchestrator. — PI/prd-pyforge-atlas-2026-07-17/prd-pyforge-atlas-2026-07-17.md:1178; PI/brief-pyforge-atlas-2026-07-25/brief-pyforge-atlas-2026-07-25.md:526 [high]

## Contradictions (between documents, or between a document and the code)

1. "Reverse-proxied Vizro" (docs/dreams/pyforge-unifying-strategy.md:419) and "the Vizro/BSL dashboard shares this pod" (PF/deploy/charts/platform/values.yaml:14, :41) versus no route in PF/config/asgi.py and a test asserting Vizro is not mounted (PF/tests/test_host_board_row_isolation.py:217-222).
2. BSL is declared the single read interface for dashboard, MCP reads and agents (AP/semantic/models.py:1-5), but MCP `read_atlas_dataset` returns raw `catalog.load` (AP/mcp/tools.py:155-215).
3. `build_definitions` says ops run through `KedroSession.run` (AP/orchestration/definitions.py:777-779); the same module and settings say kedro-dagster calls `Node.run()` directly (definitions.py:22-28; A/src/pyforge/atlas/settings.py:33-39).
4. The atlas Dream says `kedro-mcp` is "genuinely wired into `pyforge.atlas.mcp.server`" (docs/dreams/pyforge-atlas.md:2275-2278); the code says it is not imported anywhere (AP/mcp/__init__.py:1-6, :21-23).
5. The library doc says `kedro-skills` is exact-pinned with no floor (docs/reference/library-llms-full.md:447-451); pixi.toml:2943 sets `>=0.3.0`, and the installed record says 0.1.1 (A/.agents/skills/.installed.json:2).
6. `vizro-ai` is marked deprecated (pixi.toml:2508) but stays declared and is listed without that note (docs/reference/library-llms-full.md:483).
7. DP/urls.py:3-4 says station names never come from a host-side roster; PF/config/settings/base.py:31-40 is a host tuple of the eight portals.
8. Flags "without a redeploy/restart" versus the pinned rendered copy in a checkout host (DP/flags.py:91-96).
9. PI/DESIGN.md:81-82 says `PageDef` stays five fields and :108-111 that the BSL models do not exist; code has more fields and the models (AP/dashboard/app.py:105-127; AP/semantic/models.py). PI/EXPERIENCE.md:26 says no real pages are built; PI/DESIGN.md:11-12 says all 19 are in the inventory.

## Open questions

- Which process is meant to host atlas MCP in a deployment, given the sidecar stub?
- How does a separate Celery worker get the atlas runner? Registration happens only when the ASGI side builds the MCP app (django_atlas_portal/mcp_asgi.py:29); local and test settings run tasks eagerly (PF/config/settings/local.py:73), compose runs a separate worker (PF/compose/compose.yml:243). No worker-side registration was found by grep.
- Are the synchronous `run_*` tools meant to stay beside `start_run_pipeline` on the HTTP face? They run outside the supervisor's bounds.
- No planning document read fixes a port, base path or sign-in hand-off for a proxied Vizro; is there one?

## Could not verify

- Nothing was executed (no tests, builds or services), so all runtime statements come from source and docstrings.
- The Celery worker gap and the sidecar stub are static readings.
- Whether the MCP SDK runs synchronous tools off the event loop.
- What the installed `kedro-mcp`, `vizro-mcp`, `vizro-e2e-flow` packages provide (not inspected).
- Which CI lane runs the atlas dashboard tests (not traced).
- Per-clone `.mcp.json` files are untracked and absent from the worktree; the primary checkout was not read.
