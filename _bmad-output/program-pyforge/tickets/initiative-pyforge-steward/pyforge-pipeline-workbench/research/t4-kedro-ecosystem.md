# T4 Kedro ecosystem — digest

All sources accessed 2026-12-23. Behaviour claims come from docs and source reading; no Kedro code was run.

## Q1 Kedro core

**Version and releases**
- Current stable is Kedro 1.9.0, released 2026-12-07, and no 2.0 exists — https://pypi.org/pypi/kedro/json, accessed 2026-12-23 [confidence: high]
- 1.9.0 requires Python >=3.11, supports 3.11 to 3.15, and drops 3.10 — https://github.com/kedro-org/kedro/blob/main/RELEASE.md, accessed 2026-12-23 [confidence: high]

| Release | Date | Headline (dates: PyPI; content: RELEASE.md) |
|---|---|---|
| 1.0.0 | 2025-07-22 | New `DataCatalog`; `session_id` renamed `run_id` in runners and hooks; micro-packaging removed; `--namespaces` |
| 1.1.0 / 1.1.1 | 2025-11-25 / 26 | Python 3.9 dropped; version-mismatch error only on major |
| 1.2.0 | 2026-01-29 | `@experimental`; several pipelines per run; experimental `llm_context_node` and agent starter |
| 1.3.0 / 1.3.1 | 2026-03-31 / 04-07 | Typed parameter validation (Pydantic, dataclass); `list_versions()`; `SESSION_CLASS`; path-traversal and logging RCE fixes |
| 1.4.0 | 2026-05-22 | Python 3.14; `KedroServiceSession` (multi-run); inspection API |
| 1.5.0 | 2026-06-29 | HTTP server: `kedro server start` with `/run`, `/health`, `/snapshot` |
| 1.6.0 | 2026-09-09 | Dataset validation (`validator`, Pandera); `--runner-params`; `--async` deprecated |
| 1.7.0 | 2026-09-28 | `llm_context_node` stable; logging-class allowlist (breaking) |
| 1.8.0 | 2026-11-09 | Runtime data injection; node groups in snapshot; server and `KedroServiceSession` marked `@experimental` |
| 1.9.0 | 2026-12-07 | Experimental `LazyOmegaConfigLoader`; Python 3.15; uv-first templates without `requirements.txt` |

- Unreleased `main` carries further security hardening of how HTTP `runtime_params` can select dataset classes — https://github.com/kedro-org/kedro/blob/main/RELEASE.md, accessed 2026-12-23 [confidence: high]

**Removed or deprecated at or after 1.0**
- 1.0.0 removed `kedro micropkg`, `kedro catalog create`, `--namespace`, the `modular_pipeline` module, `add_feed_dict()`, `add_all()`, `list()`, `shallow_copy()` and `run_only_missing()`, and replaced `catalog list/rank/resolve` with `describe-datasets/list-patterns/resolve-patterns` — https://github.com/kedro-org/kedro/blob/main/RELEASE.md, accessed 2026-12-23 [confidence: high]
- `--pipeline`, the `pipeline_name` argument and `--async` are deprecated (`--async` for removal in 2.0) — https://github.com/kedro-org/kedro/blob/main/kedro/framework/cli/project.py, accessed 2026-12-23 [confidence: high]
- Experiment tracking left just before 1.0: `tracking.*` datasets in kedro-datasets 7.0.0 (2025-04-25) and the UI in Kedro-Viz 11.0.0 — https://github.com/kedro-org/kedro-viz/blob/main/RELEASE.md, accessed 2026-12-23 [confidence: high]

**Running a pipeline programmatically**
- The classic path is `bootstrap_project()` then `KedroSession.create(...).run()`, and one `KedroSession` allows exactly one run — https://github.com/kedro-org/kedro/blob/main/kedro/framework/session/session.py, accessed 2026-12-23 [confidence: high]
- `KedroServiceSession.run()` allows many runs, taking `run_id`, `runtime_params`, `runtime_datasets`, filters and a runner instance; it returns output dataset objects — https://github.com/kedro-org/kedro/blob/main/kedro/framework/session/service_session.py, accessed 2026-12-23 [confidence: high]
- `run_id` is a timestamp string (equal to `session_id` in `KedroSession`), doubles as the dataset save version, and can be caller-supplied only in `KedroServiceSession` — https://docs.kedro.org/en/stable/extend/session/, accessed 2026-12-23 [confidence: high]
- Runners are `SequentialRunner` (default), `ThreadRunner` and `ParallelRunner`; `is_async` only threads dataset load/save — https://docs.kedro.org/en/stable/build/run_a_pipeline/, accessed 2026-12-23 [confidence: high]

**What a run can report**
- Hooks fire for context and catalog creation, pipeline before/after/error, node before/after/error, and dataset before/after load and save — https://github.com/kedro-org/kedro/blob/main/kedro/framework/hooks/specs.py, accessed 2026-12-23 [confidence: high]
- Otherwise the runner only logs "Completed node" and "Completed X out of Y tasks"; there is no built-in event stream — https://github.com/kedro-org/kedro/blob/main/kedro/runner/runner.py, accessed 2026-12-23 [confidence: high]
- The default session store is in-memory only and persists nothing — https://github.com/kedro-org/kedro/blob/main/kedro/framework/session/store.py, accessed 2026-12-23 [confidence: high]

**The official HTTP server**
- `POST /run` is synchronous and returns only `run_id`, `status`, `duration_ms` and, on failure, error type and message; callers cannot set `run_id` — https://github.com/kedro-org/kedro/blob/main/kedro/server/models.py, accessed 2026-12-23 [confidence: high]
- The docs state it has no authentication, authorisation, queuing, async jobs, run history or per-request session isolation — https://docs.kedro.org/en/stable/extend/serving/, accessed 2026-12-23 [confidence: high]
- It serves one project per process, fixes `env` and `conf_source` at startup, and needs a restart to see `conf/` edits — https://docs.kedro.org/en/stable/extend/serving/, accessed 2026-12-23 [confidence: high]
- `kedro-telemetry` is a required dependency and telemetry is on by default, with opt-out by `DO_NOT_TRACK`, `KEDRO_DISABLE_TELEMETRY` or a `.telemetry` file — https://docs.kedro.org/en/stable/about/telemetry/, accessed 2026-12-23 [confidence: high]

**Roadmap**
- I found no published 2027 roadmap, and the GitHub milestones seen carry no due date — https://api.github.com/repos/kedro-org/kedro/milestones, accessed 2026-12-23 [confidence: medium]
- A 2026-09-17 team post names the direction: callable services, data validation, more AI skills, and a lighter modular Kedro-Viz — https://lfaidata.foundation/blog/2026/09/17/kedro-evolves-pipelines-as-reusable-and-callable-services-data-validation-and-ai-assisted-development/, accessed 2026-12-23 [confidence: high]
- The open "Kedro Service for Universal Deployment" issue (2025-12-09) tracks that work, and a 2026-12-03 proposal adds dataset preloading across runs — https://github.com/kedro-org/kedro/issues/5262 and https://github.com/kedro-org/kedro/issues/5891, accessed 2026-12-23 [confidence: high]

**Governance and trademark**
- Kedro is an LF AI & Data graduate-level project (graduated 2024-12-03), contributed by McKinsey/QuantumBlack in 2021 — https://lfaidata.foundation/projects/kedro/, accessed 2026-12-23 [confidence: high]
- The TSC lists 9 maintainers, 7 of them from QuantumBlack — https://docs.kedro.org/en/stable/about/technical_steering_committee/, accessed 2026-12-23 [confidence: high]
- The charter (adopted 2022-01-14) establishes "Kedro Project a Series of LF Projects, LLC", and §5.a gives LF Projects title to all trade and service marks the project uses, registered or not — https://github.com/kedro-org/kedro/blob/main/kedro_technical_charter.pdf, accessed 2026-12-23 [confidence: high]
- The LF Projects policy says "A trademark should not be used as part of your product name" and bars marks in domain names — https://lfprojects.org/policies/trademark-policy/, accessed 2026-12-23 [confidence: high]
- The same page lists as correct "<your product name> for <mark>", "<name> plug-in for <mark>" and "compatible with <mark>", as incorrect "<mark> <your product name>", and forbids implying endorsement — https://lfprojects.org/policies/trademark-policy/, accessed 2026-12-23 [confidence: high]
- The code is Apache-2.0, whose §6 grants no trademark rights — https://github.com/kedro-org/kedro/blob/main/LICENSE.md, accessed 2026-12-23 [confidence: high]

## Q2 Kedro-Viz

- Current version is 12.6.0 (PyPI 2026-11-06), requiring Kedro >=1.0.0 — https://pypi.org/pypi/kedro-viz/json, accessed 2026-12-23 [confidence: high]
- It offers `kedro viz run` (port 4141), `kedro viz build` (static site, dataset previews only with `--include-previews`), `kedro viz deploy` to AWS, Azure or GCP, a GitHub Pages action, and an experimental `--lite` mode — https://github.com/kedro-org/kedro-viz/blob/main/README.md, accessed 2026-12-23 [confidence: high]
- The REST API is `GET /api/main`, `/api/nodes/{id}`, `/api/pipelines/{id}`, `/api/version`, `/api/run-status`, `/api/metadata` and `POST /api/deploy` — https://github.com/kedro-org/kedro-viz/blob/main/package/kedro_viz/api/rest/router.py, accessed 2026-12-23 [confidence: high]
- The Workflow view (since 12.0.0) shows node status, durations, dataset sizes and tracebacks for the most recent run only — https://docs.kedro.org/projects/kedro-viz/en/stable/workflow-view/, accessed 2026-12-23 [confidence: high]
- It records only full `kedro run` with `SequentialRunner`; partial, thread and parallel runs are not tracked — https://docs.kedro.org/projects/kedro-viz/en/stable/workflow-view/, accessed 2026-12-23 [confidence: high]
- Events are written to `.viz/kedro_pipeline_events.json` at run end or on error, so there is no live progress — https://github.com/kedro-org/kedro-viz/blob/main/package/kedro_viz/integrations/kedro/run_hooks.py, accessed 2026-12-23 [confidence: medium]
- The npm package `@quantumblack/kedro-viz` 12.6.0 is an embeddable React component with peer dependency React ^18.2.0 and no server-side rendering — https://registry.npmjs.org/@quantumblack%2Fkedro-viz, accessed 2026-12-23 [confidence: high]
- The component accepts `data`, `runData` (run status), `options` (theme, show/hide panels) and `onActionCallback` — https://github.com/kedro-org/kedro-viz/blob/main/src/components/app/app.jsx, accessed 2026-12-23 [confidence: high]
- Dropped: experiment tracking (11.0.0), Kedro 0.x (12.0.0), Python 3.9 (12.2.0); 3.10 goes in the next release — https://github.com/kedro-org/kedro-viz/blob/main/RELEASE.md, accessed 2026-12-23 [confidence: high]

## Q3 Datasets and configuration

- `kedro-datasets` is at 10.0.0 (2026-11-03) — https://pypi.org/pypi/kedro-datasets/json, accessed 2026-12-23 [confidence: high]
- The next release drops Python 3.10 and makes `IncrementalDataset.load()` return lazy load functions (breaking) — https://github.com/kedro-org/kedro-plugins/blob/main/kedro-datasets/RELEASE.md, accessed 2026-12-23 [confidence: high]
- `DataCatalog` exposes `keys/values/items`, `get`, `load`, `save`, `filter(name_regex, type_regex)`, pattern access and `to_config()/from_config()` — https://docs.kedro.org/en/stable/catalog-data/how_to_access_the_data_catalog_in_code/, accessed 2026-12-23 [confidence: high]
- Dataset factories remain; 1.9.0 fixed `to_config()` dropping factory patterns — https://github.com/kedro-org/kedro/blob/main/RELEASE.md, accessed 2026-12-23 [confidence: high]
- Versioning is timestamp based, with `load_versions` pinning and `list_versions()` since 1.3.0 — https://github.com/kedro-org/kedro/blob/main/RELEASE.md, accessed 2026-12-23 [confidence: high]
- Runtime values pass by `--params`, `KedroSession.create(runtime_params=)`, `KedroServiceSession.run(runtime_params=)` or HTTP `params`, and configuration reads them with `${runtime_params:key, default}` — https://github.com/kedro-org/kedro/blob/main/docs/configure/how_to_use_parameters_and_credentials.md, accessed 2026-12-23 [confidence: high]
- `kedro.inspection.get_project_snapshot()` returns metadata, pipelines, datasets and parameter keys without running nodes or loading data — https://github.com/kedro-org/kedro/blob/main/docs/inspect/inspect-project.md, accessed 2026-12-23 [confidence: high]

## Q4 Serving, running, deploying

Versions/dates: `https://pypi.org/pypi/<name>/json`. Stars/last push: `https://api.github.com/repos/<owner>/<repo>`. Accessed 2026-12-23 [confidence: high; status column is my judgement, medium]. Status: Active = release or push within 6 months; Slowing = 6 to 18; Stale = older.

| Project (owner) | Latest, date | Stars | Exposes | Status |
|---|---|---|---|---|
| core `kedro[server]` (kedro-org) | 1.9.0, 2026-12-07 | 11092 | REST run/health/snapshot | Active, experimental |
| kedro-graphql (cellsignal, before that opensean) | 1.5.1, 2026-03-31 | 6 | GraphQL, run persistence (MongoDB), Celery workers, event/log subscriptions, RBAC, experimental Panel UI | Active, but pins `kedro==0.19.11`, Python <3.12 |
| kedro-boot (takikadiri) | 0.3.0, 2025-11-16 | 44 | FastAPI server, multi-run SDK, data injection | Slowing; Kedro 1.x |
| kedro-mcp (kedro-org, official) | 0.1.2, 2025-11-06 | 3 | Local stdio MCP: guidance prompts (notebook conversion, migration, usage) | Slowing; last commit 2025-11-06 |
| kedro-skills (kedro-org) | 0.3.0, 2026-11-12 | 8 | AI-assistant skill files | Active |
| kedro-grpc-server (mmchougule) | 0.1.0, 2020-09-04 | 17 | gRPC trigger/monitor | Stale |
| kedro-fast-api (Indicium, Bitbucket) | 0.6.1, 2023-06-26 | n/a | API over pickle models | Stale |
| kedro-fastapi | not on PyPI | - | - | - |
| kedro-serving (Galileo-Galilei) | 0.0.1, 2021-11-17 | 13 | pipeline API | Stale |
| kedro-airflow (kedro-org) | 0.11.0, 2026-07-15 | 122 (monorepo) | Airflow DAG generation | Active |
| kedro-docker (kedro-org) | 0.7.0, 2026-11-06 | 122 (monorepo) | Docker build/run | Active |
| kedro-dagster (stateful-y) | 0.8.1, 2026-10-02 | 24 | Dagster jobs, schedules, executors, Dagster UI | Active |
| kedro-databricks (JenspederM) | 0.18.3, 2026-09-01 | 26 | Databricks Asset Bundles/Jobs | Active |
| kedro-azureml (getindata) | 1.0.0, 2025-08-24 | 40 | Azure ML pipelines | Slowing |
| kedro-azureml-pipeline (stateful-y fork) | 0.3.2, 2026-12-18 | 3 | Azure ML jobs and schedules | Active |
| kedro-vertexai (getindata) | 1.0.0, 2025-08-26 | 39 | Vertex AI Pipelines | Active (push 2026-12) |
| kedro-sagemaker (getindata) | 0.4.0, 2025-02-19 | 23 | SageMaker Pipelines | Stale |
| kedro-kubeflow (getindata) | 0.12.0, 2026-11-12 | 58 | Kubeflow Pipelines | Active |
| argo-kedro (everycure-org/kedro-argo) | 0.1.41, 2026-03-19 | 8 | Argo Workflows | Active |
| kedro-argo (nraw) | 0.0.9, 2020-08-11 | 14 | Argo conversion | Stale |
| kedro-airflow-k8s (getindata) | 0.8.2, 2023-08-29 | 28 | Airflow on Kubernetes | Stale |
| kedro-mlflow (Galileo-Galilei) | 3.0.0, 2026-12-18 | 238 | Run tracking, model registry, pipeline-as-model serving, MLflow UI | Active |
| kedro-pandera (Galileo-Galilei) | 0.2.3, 2024-07-18 | 36 | Validation; pins `kedro<0.20` | Stale release |
| kedro-great (tamsanh) | 0.2.7, 2020-09-10 | 55 | Great Expectations | Stale (`kedro-great-expectations` is a 0.0.1 stub) |
| kedro-energy | not on PyPI | - | not found | - |
| kedro-snowflake (getindata) | 0.2.1, 2023-06-20 | 15 | Snowpark | Stale |
| kedro-neptune (neptune-ai) | 0.6.0, 2024-08-05 | 18 | Tracking; hosted service sunset 2026-03-05 (https://docs.neptune.ai/transition_hub) | Dead end |
| kedro-builder (kedro-org) | no PyPI release checked | 4 | Browser-only drag-and-drop pipeline designer, ZIP export, no backend | Quiet since 2026-06 |
| vscode-kedro (kedro-org) | v0.8.0, 2026-06-03 | 21 | IDE extension with Viz | Active |

- In the searches run, no project provided multi-project management for Kedro; run history and scheduling came only through external platforms (MLflow, Dagster, cloud orchestrators) or kedro-graphql — https://github.com/kedro-org/awesome-kedro, accessed 2026-12-23 [confidence: medium]

## Q5 Project creation

- `kedro new` uses Cookiecutter (`cookiecutter>=2.1.1,<3.0`), not Copier — https://pypi.org/pypi/kedro/json, accessed 2026-12-23 [confidence: high]
- `--starter` takes a local path, VCS URL or alias, with `--directory` and `--checkout`; docs recommend `uvx kedro new` — https://docs.kedro.org/en/stable/create/starters/, accessed 2026-12-23 [confidence: high]
- Tools are `lint`, `test`, `log`, `docs`, `data`, `pyspark` (or `all`/`none`), plus `--example`; the Kedro-Viz tool entry was removed in 0.19.12 — https://docs.kedro.org/en/stable/create/new_project_tools/, accessed 2026-12-23 [confidence: high]
- Official starter aliases are `astro-airflow-iris`, `spaceflights-pandas`, `spaceflights-pyspark`, `databricks-iris` and `support-agent-langgraph` — https://github.com/kedro-org/kedro/blob/main/kedro/framework/cli/starters.py, accessed 2026-12-23 [confidence: high]
- Since 1.9.0 new projects declare dependencies only in `pyproject.toml` and use PEP 735 dependency groups — https://github.com/kedro-org/kedro/blob/main/RELEASE.md, accessed 2026-12-23 [confidence: high]

## Q6 Generative AI and agents

- `llm_context_node`, `LLMContextNode`, `LLMContext` and `tool` are stable since 1.7.0; they assemble LLM, prompts and tools, and do not call the model or run agent control flow — https://docs.kedro.org/en/stable/build/llm_context_node/, accessed 2026-12-23 [confidence: high]
- The docs name LangGraph, OpenAI Agents and AutoGen as frameworks to integrate, and the official agent starter uses LangGraph with Langfuse or Opik — https://docs.kedro.org/en/stable/create/starters/, accessed 2026-12-23 [confidence: high]
- Core LangChain datasets cover OpenAI, Anthropic and Cohere chat models plus OpenAI embeddings (graduated in 9.0.0) — https://github.com/kedro-org/kedro-plugins/blob/main/kedro-datasets/RELEASE.md, accessed 2026-12-23 [confidence: high]
- Prompt, trace and evaluation datasets (Langfuse, Opik), a LangChain prompt dataset and vector-store datasets (ChromaDB, Weaviate, FAISS) are all still experimental — https://github.com/kedro-org/kedro-plugins/tree/main/kedro-datasets/kedro_datasets_experimental, accessed 2026-12-23 [confidence: high]
- For coding assistants the project ships `kedro-skills` (Cursor, Copilot, Claude Code, Codex CLI) to tell agents things and `kedro-mcp` to let them do things — https://docs.kedro.org/en/stable/develop/vibe_coding_with_skills/, accessed 2026-12-23 [confidence: high]
- Docs now publish `llms.txt`, `llms-full.txt`, per-page Markdown and a "Kedro for LLMs" cheatsheet — https://github.com/kedro-org/kedro/blob/main/RELEASE.md, accessed 2026-12-23 [confidence: high]

## Q7 Adoption

Monthly PyPI downloads, millions — https://clickpy.clickhouse.com (public ClickPy dataset), cross-checked with https://pypistats.org/api/packages/kedro/recent, accessed 2026-12-23 [confidence: medium; includes automated installs].

| Month | kedro | kedro-viz | kedro-datasets |
|---|---|---|---|
| 2024-12 | 0.48 | 0.18 | 0.30 |
| 2025-06 | 0.64 | 0.48 | 0.53 |
| 2025-12 | 0.60 | 0.32 | 0.66 |
| 2026-03 | 0.74 | 0.62 | 1.14 |
| 2026-06 | 0.90 | 1.17 | 1.70 |
| 2026-09 | 1.70 | 1.23 | 1.47 |
| 2026-11 | 1.55 | 1.20 | 1.48 |

- GitHub stars: kedro 11,092 and kedro-viz 764 — https://api.github.com/repos/kedro-org/kedro, accessed 2026-12-23 [confidence: high]
- The self-reported, undated adopter list includes McKinsey, NASA, NHS AI Lab, ING, Société Générale, Roche, AXA UK, Telkomsel, Absa and Caterpillar — https://github.com/kedro-org/awesome-kedro, accessed 2026-12-23 [confidence: low for current use]
- conda-forge has `kedro` 1.9.0, `kedro-viz` 12.6.0 and `kedro-datasets` 9.6.0 (one major behind PyPI's 10.0.0) — https://api.anaconda.org/package/conda-forge/kedro-datasets, accessed 2026-12-23 [confidence: high]
- conda-forge also has `kedro-mlflow` 1.0.2 (PyPI 3.0.0), `kedro-boot` 0.3.0, `kedro-dagster` 0.8.1, `kedro-docker` 0.7.0, `kedro-airflow` 0.11.0, `kedro-mcp` 0.1.2 and `kedro-skills` 0.3.0, but not `kedro-graphql` or `kedro-databricks` — https://api.anaconda.org/package/conda-forge/kedro-mlflow, accessed 2026-12-23 [confidence: high]

## Contradictions between sources

- The run docs warn that `ParallelRunner` does not execute node and dataset hooks (https://docs.kedro.org/en/stable/build/run_a_pipeline/), but `task.py` creates a hook manager and registers hooks in each subprocess (https://github.com/kedro-org/kedro/blob/main/kedro/runner/task.py).
- The security model says untrusted users do not reach Kedro through a UI or API (https://docs.kedro.org/en/stable/about/security_model/), while the shipped HTTP server is hardened against untrusted callers.
- The CLI says Kedro-Viz "is automatically included in the project" (`starters.py`), yet the default template does not depend on `kedro-viz`; the `spaceflights-pandas` starter does.
- The Kedro-Viz repository description still says "track your experiments" although tracking was removed in 11.0.0.
- Kedro-Viz docs still say `pip install -r requirements.txt`, which 1.9.0 projects no longer contain.
- The LF trademark page shows both "Last updated: 2026-12-02" and "Updated May 10, 2024".

## Open questions

- Is "KEDRO" registered at any trademark office (the charter covers unregistered marks too)?
- The policy bars marks in product names, yet many community packages are named `kedro-*`; has LF Projects granted or ignored this?
- When is Kedro 2.0, and when does the modular Kedro-Viz ship?
- What caused the `kedro` download jump in August and September 2026?

## Could not verify

- No 2027 roadmap or milestone was found; this is absence in a limited search, not proof.
- `kedro-energy` was not found on PyPI.
- Whether Neptune's sunset happened as scheduled was not checked beyond the vendor's own notice.
- Trademark registries were not searched.
- No claim above rests on memory alone.
