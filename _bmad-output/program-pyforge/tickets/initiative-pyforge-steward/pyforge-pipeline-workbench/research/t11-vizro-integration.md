# T11 Vizro, agent tooling, orchestrators and stores — digest

Short links: `VZ` = https://github.com/mckinsey/vizro/blob/main , `KDG` = https://github.com/stateful-y/kedro-dagster/blob/main , `KP` = https://github.com/kedro-org/kedro-plugins/blob/main , `K` = https://github.com/kedro-org/kedro/blob/1.9.0 , `DG` = https://github.com/dagster-io/dagster/blob/master , `AF` = https://github.com/apache/airflow/blob/3.4.1 , `DD` = https://github.com/duckdb/duckdb-web/blob/main/docs/2.0 , `DL` = https://ducklake.select/docs/stable/duckdb . Nothing was run; behaviour claims come from docs and source.

## Q1 Vizro today

- PyPI `vizro` is 1.0.1 (2026-11-24), 1.0.0 shipped 2026-10-20, and Python >=3.11 up to 3.15 is supported — https://pypi.org/pypi/vizro/json , VZ/vizro-core/CHANGELOG.md , accessed 2026-12-23 [confidence: high]
- The licence is Apache-2.0 — VZ/LICENSE.txt , accessed 2026-12-23 [confidence: high]
- The owner contacts are McKinsey addresses ("Vizro Team", security mail at mckinsey.com) — VZ/.claude-plugin/marketplace.json , VZ/SECURITY.md , accessed 2026-12-23 [confidence: high]
- No LF AI & Data project page exists for Vizro (404), while Kedro has one, and I did not establish who holds the Vizro name as a trademark — https://lfaidata.foundation/projects/vizro/ , accessed 2026-12-23 [confidence: medium]
- A maintainer wrote on 2026-10-22 that, with 1.0 out, the team is reducing active development on the public repository and moving to internal tracking; a search for that wording finds 15 issues closed that day — https://github.com/mckinsey/vizro/issues/1157#issuecomment-6341131313 , accessed 2026-12-23 [confidence: high]
- Commits to the repository numbered 19 in September, 33 in October, 6 in November and 5 in December 2026 — https://api.github.com/repos/mckinsey/vizro/commits?since=2026-09-01T00:00:00Z , accessed 2026-12-23 [confidence: high]
- The only core release after 1.0.0 is 1.0.1, which caps `dash-mantine-components<3` to stop a blank page on fresh installs — VZ/vizro-core/CHANGELOG.md , accessed 2026-12-23 [confidence: high]
- A dashboard is a Pydantic model tree: `vm.Dashboard` with pages, each holding components (Graph, Table on AG Grid, Figure, Card, Container, Tabs, Button, Text, ControlGroup), controls (Filter, Parameter) and actions — VZ/vizro-core/src/vizro/models , accessed 2026-12-23 [confidence: high]
- Built-in actions include `export_data` (CSV or XLSX), `set_controls` and `update_targets`; custom ones use `@capture("action")` — VZ/vizro-core/src/vizro/actions , accessed 2026-12-23 [confidence: high]
- It is defined in Python or as a dict loaded from YAML or JSON, with data named in `data_manager` and custom functions named by `_target_` import path; the docs warn that write access to that configuration amounts to arbitrary code execution — VZ/vizro-core/docs/pages/user-guides/extensions.md , accessed 2026-12-23 [confidence: high]
- It renders with Dash (>=4,<5) on Flask, using Dash pages — VZ/vizro-core/pyproject.toml , VZ/vizro-core/src/vizro/_vizro.py , accessed 2026-12-23 [confidence: high]
- In production the built `Vizro` object is a WSGI app (`gunicorn app:app`), and a sub-path is set with `url_base_pathname` or `DASH_URL_BASE_PATHNAME` — VZ/vizro-core/docs/pages/user-guides/run-deploy.md , accessed 2026-12-23 [confidence: high]
- `data_manager` and `model_manager` are module globals and `_reset()` clears Dash's global page registry, so one process holds one dashboard (my inference; no docs statement found) — VZ/vizro-core/src/vizro/_vizro.py , accessed 2026-12-23 [confidence: medium]
- Maintainers state that pages cannot be added at run time (2024-12-03) and that embedding a Vizro page inside another Dash app is unsupported, so composition belongs at the routing layer (2026-10-22) — https://github.com/mckinsey/vizro/issues/902 , https://github.com/mckinsey/vizro/issues/1476 , accessed 2026-12-23 [confidence: high]
- There is no built-in sign-in or role control; maintainers point to Flask or Dash layers such as `dash-auth` — https://github.com/mckinsey/vizro/issues/1157 , accessed 2026-12-23 [confidence: high]
- Data loaders receive only their declared arguments and the cache key is built from function and arguments, so per-user results need the identity in the arguments or caching off (inference) — VZ/vizro-core/src/vizro/managers/_data_manager.py , accessed 2026-12-23 [confidence: medium]
- Data passed as a function is reloaded on page refresh or parameter change; a DataFrame is fixed for the life of the process — VZ/vizro-core/docs/pages/user-guides/data.md , accessed 2026-12-23 [confidence: high]
- Caching (Flask-Caching) is off by default; `SimpleCache` is single-process only, multi-worker servers need FileSystem or Redis, the default timeout when on is 5 minutes, and entries are pickled — same URL, accessed 2026-12-23 [confidence: high]
- Theming is `vizro_dark` (default) or `vizro_light`, a replacement Bootstrap stylesheet, and custom CSS; custom components register with `add_type` and may wrap Dash or React components — VZ/vizro-core/docs/pages/user-guides/themes.md , .../extensions.md , accessed 2026-12-23 [confidence: high]
- 1.0.0 removed `AgGrid`, `RangeSlider`, `Layout`, the DataTable backing, `set_control`, `filter_interaction` and `Action.inputs`, requires `type` on every action and layout in YAML/JSON, and dropped Python 3.10 — VZ/vizro-core/CHANGELOG.md , accessed 2026-12-23 [confidence: high]

## Q2 Vizro with Kedro

- `vizro.integrations.kedro` exports exactly three functions — VZ/vizro-core/src/vizro/integrations/kedro/__init__.py , accessed 2026-12-23 [confidence: high]
- `catalog_from_project(project_path=None, **kwargs)` bootstraps the project, creates a `KedroSession` with `save_on_close=False` (other kwargs such as `env` pass through) and returns its `DataCatalog` — .../kedro/_data_manager.py , accessed 2026-12-23 [confidence: high]
- `pipelines_from_project(project_path=None)` returns Kedro's `pipelines` mapping — same file, accessed 2026-12-23 [confidence: high]
- `datasets_from_catalog(catalog, *, pipeline=None)` returns name to loader, each loader calling `catalog.release` then `catalog.load`; only datasets matching `type_regex="pandas"` are included — same file, accessed 2026-12-23 [confidence: high]
- Dataset-factory entries appear only if a `pipeline` is passed so that its dataset names can be resolved — same file, accessed 2026-12-23 [confidence: high]
- So Polars, Ibis, Spark and `MemoryDataset` outputs are not registered by the helper, and the loader exposes no load-version argument — same file, accessed 2026-12-23 [confidence: high]
- Supported range is `kedro>=0.19.9` with no upper bound (`vizro[kedro]` adds `kedro`, `kedro-datasets`); test fixtures are 0.19.9 and 1.0.0 projects — VZ/vizro-core/pyproject.toml , VZ/vizro-core/docs/pages/user-guides/kedro-data-catalog.md , accessed 2026-12-23 [confidence: high]
- The official example `kedro-scenario-planner` (merged 2026-10-23) runs a pipeline in-process with `SequentialRunner` from a button over a standalone `DataCatalog`; it has no Kedro project, session or Viz, and imports a private Vizro model — VZ/vizro-core/examples/kedro-scenario-planner , https://github.com/mckinsey/vizro/pull/1864 , accessed 2026-12-23 [confidence: high]
- I found no official starter or example joining a Kedro project, Kedro-Viz and Vizro; a code search of `kedro-starters` finds no "vizro" — https://github.com/kedro-org/kedro-starters , accessed 2026-12-23 [confidence: medium]

## Q3 Agent tooling

| Tool; version, date | Form | Exposes | Can / cannot | Clients; install |
|---|---|---|---|---|
| `vizro-mcp` 0.1.5, 2026-10-21 (needs `vizro>=1.0`, `mcp>=2`) | MCP, `mcp.run()` default (stdio) | Tools: `get_vizro_chart_or_dashboard_plan` (instructions), `get_model_json_schema` (model schema), `get_sample_data_info` (sample sets), `load_and_analyze_data` (read file or URL), `validate_dashboard_config` (validate, emit Python, PyCafe link), `validate_chart_code` (same for a chart). Prompts: `create_starter_dashboard`, `create_dashboard`, `create_vizro_chart` | Creates and validates; docs say it only reads data. No app run | Claude Desktop, Cursor, VS Code; `uvx vizro-mcp` or Docker |
| `vizro-e2e-flow` 0.1.9, 2026-12-04 | Agent skills plugin plus Playwright MCP | Skills: `dashboard-design` (plan), `dashboard-build` (implement, test), `designing-vizro-layouts`, `selecting-vizro-charts`, `writing-vizro-yaml`, `wiring-vizro-actions` (reference) | Agent writes, launches and browser-tests a dashboard with its own shell | Claude Code marketplace, Cursor, OpenCode |
| `vizro-experimental` 0.1.1, 2026-10-21 | In-dashboard chat (PydanticAI), not a client tool | One tool, `query_dataframe` (query registered data) | Reads dashboard data; APIs may change | `pip install "vizro-experimental[agent]"` |
| `vizro-ai` 0.4.2, 2026-08-10 | Library | Chart generation | Deprecated; final release | pip |
| `kedro-mcp` 0.1.2, 2025-11-06 (last commit same day) | MCP, stdio | Tools: `kedro_general_instructions`, `notebook_to_kedro`, `project_migration` (each returns a guidance file). Prompts: `convert_notebook`, `migration`, `general_usage` | Guidance only; no create, run or read tool | Cursor, VS Code Copilot, generic JSON; `uvx kedro-mcp@latest` |
| `kedro-skills` 0.3.0, 2026-11-12 (`kedro>=1.0`) | Static files | `kedro-catalog-config`, `kedro-parameters-and-config`, `kedro-llm-context-nodes`, `kedro-testing-pipelines`, `kedro-build-demo` (small verified demo), `kedro-explain-project`, `kedro-deploy-databricks` | Text only; any run happens in the agent's shell | Cursor, Copilot, Claude Code, Codex; `kedro skills install <id>` |
| Kedro-Viz 12.6.0 | — | No MCP, skill or agent feature found | — | — |

Sources: VZ/vizro-mcp , VZ/vizro-e2e-flow , VZ/vizro-experimental , VZ/vizro-ai/README.md , https://github.com/kedro-org/kedro-mcp , https://github.com/kedro-org/kedro-skills , https://pypi.org/pypi/kedro-skills/json , accessed 2026-12-23 [confidence: high; Kedro-Viz row and stdio default medium]

- None of these MCP servers starts a pipeline run or reads run results (the in-dashboard chat reads only registered data) — sources above, accessed 2026-12-23 [confidence: high]
- Kedro's docs frame the split as skills to tell an agent things and MCP to let it act — https://docs.kedro.org/en/stable/develop/vibe_coding_with_skills/ , accessed 2026-12-23 [confidence: high]
- I found no maintainer-published end-to-end path joining pipeline and dashboard: no Vizro skill mentions Kedro, `kedro-build-demo` does not mention Vizro, and Kedro's 2026-09-17 post mentions neither Vizro nor MCP — https://lfaidata.foundation/blog/2026/09/17/kedro-evolves-pipelines-as-reusable-and-callable-services-data-validation-and-ai-assisted-development/ , accessed 2026-12-23 [confidence: medium]

## Q4 Handing a run to Dagster

- `kedro-dagster` 0.8.1 (2026-10-02) is a third-party plugin (stateful-y, 24 stars) needing `kedro>=1.0`, `dagster>=1.10,<2`, Python 3.11–3.14 — https://pypi.org/pypi/kedro-dagster/json , accessed 2026-12-23 [confidence: high]
- Persisted datasets become assets with one IO manager each that calls the Kedro dataset's load/save; memory datasets pass between ops; nodes become ops or multi-assets; pipelines become jobs; parameters become resources and op config — KDG/docs/pages/explanation/data-flow.md , KDG/src/kedro_dagster , accessed 2026-12-23 [confidence: high]
- `conf/<env>/dagster.yml` holds `jobs` (pipeline filter, executor, schedule, loggers), namespace job factories, `executors`, `schedules`, `loggers`; environment variables are not interpolated there; `definitions.py` is generated and editable — KDG/docs/pages/reference/configuration.md , accessed 2026-12-23 [confidence: high]
- Executors: `in_process`, `multiprocess`, Dask, Docker, Kubernetes job, Celery, Celery-Docker, Celery-K8s — same URL, accessed 2026-12-23 [confidence: high]
- The plugin configures no run launcher; that is set in the Dagster instance's `dagster.yaml` (Default: new process; Docker: container per run; K8s: job per run) — DG/docs/docs/deployment/oss/dagster-yaml.md , accessed 2026-12-23 [confidence: high]
- Context, catalog, pipeline, node and dataset hooks are called, `on_pipeline_error` through a run-failure sensor, and pipeline-level hooks may run in different processes — KDG/docs/pages/explanation/hook-lifecycle.md , KDG/src/kedro_dagster/catalog.py , accessed 2026-12-23 [confidence: high]
- Lost: the `run_id` given to node hooks comes from a `KedroSession` created when definitions are translated, not from the Dagster run id — KDG/src/kedro_dagster/translator.py , accessed 2026-12-23 [confidence: high]
- Lost: the run resource declares a `runtime_params` field that I saw applied nowhere in the plugin modules I read (translator, nodes, catalog, pipelines, kedro, dagster, utils) — KDG/src/kedro_dagster/kedro.py , accessed 2026-12-23 [confidence: medium]
- GraphQL (`/graphql`): mutations `launchRun` (= `launchPipelineExecution`), `launchRunReexecution`, `terminateRun`, `terminateRuns`, `reportRunlessAssetEvents`; queries `runOrError`, `runsOrError`, `logsForRun`, `capturedLogsMetadata`, `capturedLogs`, `runConfigSchemaOrError`, `assetsOrError`; subscriptions `pipelineRunLogs`, `capturedLogs` — DG/python_modules/dagster-graphql/dagster_graphql/schema/roots , accessed 2026-12-23 [confidence: high]
- The docs say the GraphQL API is still evolving and may break — DG/docs/docs/api/graphql/index.md , accessed 2026-12-23 [confidence: high]
- The Python `DagsterGraphQLClient` has submit (job, config, tags, op or asset selection), status, terminate, reload and shutdown, no event or log methods, and accepts `headers`, `auth`, `path_prefix` — DG/python_modules/dagster-graphql/dagster_graphql/client/client.py , accessed 2026-12-23 [confidence: high]
- Statuses: QUEUED, NOT_STARTED, MANAGED, STARTING, STARTED, SUSPENDED (not yet written), SUCCESS, FAILURE, CANCELING, CANCELED; runs filter by tags, ids, job, status and time — DG/python_modules/dagster/dagster/_core/storage/dagster_run.py , accessed 2026-12-23 [confidence: high]
- The open-source webserver has no authentication; the request has been open since 2020-02-27 — https://github.com/dagster-io/dagster/issues/2219 , accessed 2026-12-23 [confidence: high]
- It does offer `--read-only` and `--path-prefix` — DG/python_modules/dagster-webserver/dagster_webserver/cli.py , accessed 2026-12-23 [confidence: high]
- Dagster Pipes is a protocol by which the orchestrator launches an external process, injects context, and reads back messages and logs — DG/docs/docs/integrations/external-pipelines/dagster-pipes-details-and-customization.md , accessed 2026-12-23 [confidence: high]
- `PipesDockerClient` injects context by environment variables, reads messages from container logs, fails on non-zero exit and stops the container in a `finally` block; `PipesK8sClient` also exists — DG/python_modules/libraries/dagster-docker/dagster_docker/pipes.py , accessed 2026-12-23 [confidence: high]
- A containerised `kedro run` fits, but per-dataset reporting needs code in the image calling `open_dagster_pipes()` and `report_asset_materialization` (also checks, custom messages, log); without it Dagster gets exit status and logs (inference) — DG/python_modules/dagster-pipes/dagster_pipes/__init__.py , accessed 2026-12-23 [confidence: medium]

## Q5 Handing a run to Airflow

- `kedro-airflow` 0.11.0 (2026-07-15) generates TaskFlow DAGs importing `airflow.sdk` and requires Airflow >=3.2.0 — KP/kedro-airflow/README.md , KP/kedro-airflow/RELEASE.md , accessed 2026-12-23 [confidence: high]
- Default is one `@task` per node; `--group-by memory|namespace` merges them, and unmerged in-memory datasets cannot cross workers — KP/kedro-airflow/kedro_airflow/plugin.py and README , accessed 2026-12-23 [confidence: high]
- Each task creates its own `KedroSession` and runs its nodes, so each task has its own session and save version — KP/kedro-airflow/kedro_airflow/airflow_dag_template.j2 , accessed 2026-12-23 [confidence: high]
- `env`, pipeline name and `conf_source` are fixed at generation, `project_path` is the working directory, `airflow.yml` sets DAG arguments, and the template passes no params, `conf` or run id to Kedro (runtime params need a custom template) — same file and README, accessed 2026-12-23 [confidence: high]
- Workers need the project packaged and installed in the executor environment — README, accessed 2026-12-23 [confidence: high]
- Airflow is 3.4.1 (GitHub release 2026-12-14); its public REST API is `/api/v2` with a JWT bearer token from `/auth/token`, issued by the configured auth manager — AF/airflow-core/docs/security/api.rst , accessed 2026-12-23 [confidence: high]
- Trigger with `POST /api/v2/dags/{dag_id}/dagRuns` (`dag_run_id`, `logical_date`, `conf`, `run_after`, `note`, `partition_key`, `bundle_version`) — AF/airflow-core/src/airflow/api_fastapi/core_api/datamodels/dag_run.py , accessed 2026-12-23 [confidence: high]
- Follow with `GET .../dagRuns/{dag_run_id}`; states are queued, running, success, failed; an experimental `.../wait` streams NDJSON — .../core_api/routes/public/dag_run.py , AF/airflow-core/src/airflow/utils/state.py , accessed 2026-12-23 [confidence: high]
- Logs: `GET .../taskInstances/{task_id}/logs/{try_number}`, JSON or NDJSON with a continuation token — .../routes/public/log.py , accessed 2026-12-23 [confidence: high]
- There is no cancelled state: `PATCH` accepts queued, success or failed, and failed terminates running tasks (teardowns excepted) and skips pending ones — .../datamodels/dag_run.py , AF/airflow-core/src/airflow/api/common/mark_tasks.py , accessed 2026-12-23 [confidence: high]
- Listeners (pluggy) report DAG-run running, success and failed, task running, success, failed and skipped, asset and import-error events; they are not isolated from Airflow's components — AF/airflow-core/docs/administration-and-deployment/listeners.rst , accessed 2026-12-23 [confidence: high]

## Q6 Observing without custom hooks

- Airflow needs the `apache-airflow-providers-openlineage` provider (2.21.2, 2026-12-08) plus a transport; it then emits DAG-run and task events, tasks carrying a parent-run facet — AF/providers/openlineage/src/airflow/providers/openlineage/plugins/listener.py , accessed 2026-12-23 [confidence: high]
- The OpenLineage run id is derived from DAG id, logical date and clear number; Airflow's `run_id` and `conf` sit in the Airflow DAG-run facet; other facets include processing engine, nominal time, job type, ownership, documentation and DAG bundle name and version — .../plugins/adapter.py , .../utils/utils.py , accessed 2026-12-23 [confidence: high]
- Inputs and outputs come only from extractors, operator methods, hook-level lineage or inlets/outlets, otherwise they are empty — AF/providers/openlineage/docs/guides/developer.rst , accessed 2026-12-23 [confidence: high]
- The Python extractor records source code and no datasets, and the Kedro DAG template declares no inlets or outlets, so a Kedro run shows as tasks without its datasets (inference) — .../extractors/python.py , accessed 2026-12-23 [confidence: medium]
- Dagster emits no OpenLineage by itself; OpenLineage removed its Dagster integration (issue closed 2025-10-03) — https://github.com/OpenLineage/OpenLineage/issues/3844 , accessed 2026-12-23 [confidence: high]
- The community `dagster-openlineage` 0.2.1 (2026-05-22) must be configured, as an event-log storage wrapper or a sensor — DG/docs/docs/integrations/libraries/openlineage.md , accessed 2026-12-23 [confidence: high]
- It emits pipeline and step events (steps with a parent facet, namespace from the repository name) and asset events whose job is the asset key, run id the Dagster run id and inputs the upstream keys; the sensor's asset events are off by default — https://github.com/dagster-io/community-integrations/tree/main/libraries/dagster-openlineage , accessed 2026-12-23 [confidence: high]
- Asset outputs carry schema, column-lineage and data-source facets only when Dagster metadata supplies them, and I saw no code-version facet — .../dagster_openlineage/adapter.py , accessed 2026-12-23 [confidence: high]
- With `kedro-dagster`, Kedro datasets are assets and so should appear, but without a schema facet since the plugin attaches previews, not `column_schema` (inference) — KDG/src/kedro_dagster , accessed 2026-12-23 [confidence: medium]

## Q7 DuckDB and Parquet as a run-output store

- DuckDB is 2.0.1 (2026-11-20); 2.0.0 (2026-10-21) is a long-term-support release — https://pypi.org/pypi/duckdb/json , https://duckdb.org/2026/10/21/announcing-duckdb-200 , accessed 2026-12-23 [confidence: high]
- A plain database file allows one read-write process or many read-only ones; multi-process writing needs the Quack server or DuckLake with a PostgreSQL catalog — DD/connect/concurrency.md , accessed 2026-12-23 [confidence: high]
- Ibis 12.0.0 (2026-02-07) breaks on DuckDB 2.0 in `to_pyarrow_batches`, with support still in an open PR — https://github.com/ibis-project/ibis/issues/12196 , https://github.com/ibis-project/ibis/issues/12206 , accessed 2026-12-23 [confidence: high]
- `kedro-datasets` test dependencies pin `duckdb<2.0` — https://pypi.org/pypi/kedro-datasets/json , accessed 2026-12-23 [confidence: high]
- DuckLake writes Parquet files and records a snapshot in the SQL catalog; small inserts (row limit 10 by default) are stored inline in the catalog; a client reads after `ATTACH 'ducklake:…'` — DL/usage/connecting , DL/advanced_features/data_inlining , accessed 2026-12-23 [confidence: high]
- Concurrent writers collide on the snapshot primary key; a commit with no logical conflict is retried, otherwise aborted (for example insert against delete on one table) — DL/advanced_features/conflict_resolution , accessed 2026-12-23 [confidence: high]
- Reading "as of" is `AT (VERSION => n)`, `AT (TIMESTAMP => …)`, or attaching at a snapshot version or time — DL/usage/time_travel , accessed 2026-12-23 [confidence: high]
- `set_commit_message(author, message, extra_info)` stores text on a snapshot, which could hold a run id (inference) — DL/usage/snapshots , accessed 2026-12-23 [confidence: medium]
- Columns and struct fields can be added, dropped and renamed without rewriting files; only `NOT NULL` constraints exist, with no primary or unique keys or indexes — DL/usage/schema_evolution , DL/advanced_features/constraints , accessed 2026-12-23 [confidence: high]
- Old files stay until snapshots are expired and files cleaned up; merge, rewrite and `CHECKPOINT` handle compaction — DL/maintenance/recommended_maintenance , accessed 2026-12-23 [confidence: high]
- The access guide warns that writers must be trusted and readers can see all metadata and inlined data — DL/guides/access_control , accessed 2026-12-23 [confidence: high]
- From Python it is DuckDB SQL; Ibis has a generic `attach(path, name)` that passes the string into `ATTACH`, with no DuckLake-specific API seen — https://github.com/ibis-project/ibis/blob/main/ibis/backends/duckdb/__init__.py , accessed 2026-12-23 [confidence: medium]
- Versioned by Kedro: `pandas.ParquetDataset`, Polars eager and lazy datasets, `ibis.FileDataset` — KP/kedro-datasets/kedro_datasets , accessed 2026-12-24 [confidence: high]
- Not Kedro-versioned: `ibis.TableDataset` (DuckDB `:memory:` by default; no `version` argument) and `pandas.DeltaTableDataset` — same URL, accessed 2026-12-24 [confidence: high]
- A versioned dataset takes the run's save version, which a `KedroServiceSession` caller may set through `run_id`; "latest" is chosen by reverse string sort, so ids must sort by time — K/kedro/io/core.py , K/kedro/framework/session/service_session.py , accessed 2026-12-24 [confidence: high]

## Q8 Extension points

| Project; mechanism name | How it works | Source (acc. 2026-12-24) |
|---|---|---|
| Kedro: hooks, entry points | Pluggy hooks via `kedro.hooks`; commands via `kedro.project_commands`/`global_commands`, start-up via `kedro.init` | K/docs/extend/plugins.md |
| Dagster: resources, I/O managers | Subclass `ConfigurableResource` or `ConfigurableIOManager` and bind it in definitions | DG/docs/docs/guides/build/external-resources/index.md , .../io-managers/index.md |
| Airflow: providers, plugins | Providers are packages with an `apache_airflow_provider` entry point; `AirflowPlugin` (`airflow.plugins`) adds FastAPI apps, React apps, external views, listeners | AF/providers-summary-docs/howto/create-custom-providers.rst , AF/airflow-core/docs/administration-and-deployment/plugins.rst |
| Datasette (0.65.7; 1.0 alpha): plugins | Pluggy `hookimpl`, packaged entry point or `--plugins-dir`; hooks add routes, menu links, table actions | https://github.com/simonw/datasette/blob/main/docs/writing_plugins.rst |
| JupyterHub (6.3.0): spawners, authenticators | Classes registered under `jupyterhub.spawners` / `.authenticators`, picked by config | https://github.com/jupyterhub/jupyterhub/tree/main/docs/source/reference |
| Superset (6.1.0): feature flags, extensions | `FEATURE_FLAGS` with lifecycle stages; `.supx` extensions add React panels and REST APIs at run time, behind `ENABLE_EXTENSIONS` (default off) | https://github.com/apache/superset/blob/6.1.0/superset/config.py , .../docs/developer_docs/extensions/overview.md |
| Django: DJP; NetBox plugins | DJP 0.3.1 (2024-09-26) uses pluggy for apps, middleware, URLs, settings; NetBox plugins are Django apps with a `PluginConfig` | https://github.com/simonw/djp , https://github.com/netbox-community/netbox/tree/main/docs/plugins |

- The OpenFeature Python SDK is 0.11.0 (2026-11-30); a client calls `get_boolean_value`, `get_string_value`, `get_integer_value`, `get_float_value` or `get_object_value` with key, default and context — https://github.com/open-feature/python-sdk/blob/main/openfeature/client.py , accessed 2026-12-24 [confidence: high]
- `openfeature-provider-flagd` 0.6.1 has a file mode (`ResolverType.FILE`, `offline_flag_source_path`) that evaluates locally and polls the file every 5 s — https://github.com/open-feature/python-sdk-contrib/tree/main/providers/openfeature-provider-flagd , accessed 2026-12-24 [confidence: high]
- flagd's flag schema has object variants, so a flag can carry a structured value — https://github.com/open-feature/flagd-schemas/blob/main/json/flags.json , accessed 2026-12-24 [confidence: high]

## Q9 DuckDB for work that leaves nothing behind

- (a) In-memory mode spills to `.tmp/` in the working directory past `memory_limit` (default 80% RAM), capped by `max_temp_directory_size` (90% of free disk) — DD/operations_manual/footprint_of_duckdb/files_created_by_duckdb.md , DD/operations_manual/limits.md , accessed 2026-12-23 [confidence: high]
- Empty `temp_directory` disables spilling (out-of-memory error instead) — https://github.com/duckdb/duckdb/blob/v2.0.1/src/main/settings/custom_settings.cpp , accessed 2026-12-23 [confidence: high]
- Normal shutdown removes spill files; after a crash they stay until swept or deleted — https://github.com/duckdb/duckdb/blob/v2.0.1/src/storage/temporary_file_manager.cpp , accessed 2026-12-23 [confidence: high]
- Extensions and persistent secrets go to `~/.duckdb` — same files-created page, accessed 2026-12-23 [confidence: high]
- (b) `ATTACH … (ENCRYPTION_KEY …)` gives AES-256 (GCM default; CTR, CBC) over database, WAL and temp files; the caller manages keys — DD/sql/statements/attach.md , accessed 2026-12-23 [confidence: high]
- `temp_file_encryption` encrypts spill files with internal keys; in November 2025 DuckDB encryption was not NIST-compliant — https://duckdb.org/2025/11/19/encryption-in-duckdb , accessed 2026-12-23 [confidence: medium]
- (c) Quack (official, shipped 1.5.3, polished in 2.0): HTTP, token by default, permissive authorisation with replaceable hooks, localhost bind, reverse proxy advised; `duckdb -serve` saves its token unencrypted — DD/quack/security.md , DD/operations_manual/securing_duckdb/overview.md , accessed 2026-12-23 [confidence: high]
- DuckDB UI (MotherDuck) serves localhost:4213; its page documents no authentication — DD/core_extensions/ui.md , accessed 2026-12-23 [confidence: medium]
- Community `httpserver` (Query.Farm, 20260707, MIT): Basic auth or API key, or none — https://github.com/duckdb/community-extensions/blob/main/extensions/httpserver/description.yml , accessed 2026-12-23 [confidence: high]
- GizmoSQL 1.42.5 (2026-12-01): Arrow Flight SQL, password, JWT, TLS; SSO is paid; DuckDB 2.0.1 only on its experimental channel — https://github.com/gizmodata/gizmosql , accessed 2026-12-23 [confidence: high]
- PostgreSQL wire: Buena Vista 0.5.0 (2024-10-12); PostHog discontinued Duckgres on 2026-10-08 — https://github.com/jwills/buenavista , https://github.com/PostHog/duckgres , accessed 2026-12-23 [confidence: high]
- (d) Uncatalogued outputs default to `MemoryDataset`; precedence is explicit entry, pattern, user catch-all, default — K/docs/catalog-data/kedro_dataset_factories.md , accessed 2026-12-24 [confidence: high]
- `runtime_datasets` (1.8.0) injects values or datasets for a run's free inputs only, not parameters — K/kedro/framework/session/service_session.py , accessed 2026-12-24 [confidence: high]
- Without editing `catalog.yml`: `--env` or `--conf-source` overrides entries per key; a `"{default}"` catch-all affects only unlisted names; an `after_catalog_created` hook can replace entries (plain assignment drops validators) — K/docs/configure/configuration_basics.md , K/kedro/io/data_catalog.py , accessed 2026-12-24 [confidence: high]
- (e) Vizro accepts only a pandas DataFrame or a function returning one, so data can stay in process memory with caching off; workers do not share an in-memory database (inference) — VZ/vizro-core/src/vizro/managers/_data_manager.py , accessed 2026-12-23 [confidence: medium]

## Contradictions between sources

- Kedro's stable skills page and 2026-09-17 post name a `catalog-config` skill; `kedro-skills` 0.3.0 renamed it `kedro-catalog-config` and ships seven.
- Vizro's `marketplace.json` lists five skills; its README and tree have six.
- Vizro's FAQ still links a roadmap issue (#1206) closed 2026-09-15.
- DuckDB's settings table says `temp_file_encryption` applies if the database is encrypted; its 2025-11 post says it also works with a plain database.

## Open questions

- Does Vizro's reduced public activity make it acceptable as a dependency, and who triages external issues now? (lead or operator)
- DuckDB 1.5 or 2.0, given Ibis and `kedro-datasets` lag? (lead or operator)
- Does a long-lived `kedro-dagster` code location reuse one dataset save version across runs? Needs a run.
- Is one-dashboard-per-process confirmed by test?

## Could not verify

- From memory, not checked: that the Dagster UI has no plugin mechanism (left out above); OS swap or core dumps as further places in-memory data can reach (not researched).
- Kedro-Viz writing `.viz/kedro_pipeline_events.json` at run end, relevant to Q9, rests on the T4 digest, not re-read.
- Trademark registries not searched.
- No claim in Q1–Q9 bullets rests on memory alone; bullets marked inference are reasoning from source.
