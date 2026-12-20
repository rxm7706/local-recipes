# Sentinel Build Spec — Addendum v1.1

> Companion to **Sentinel-Build-Spec.md** (v1.0).
> Purpose: answer "where are X, Y, Z in the spec?" and propose concrete edits
> to fold them in for v1.1 without re-flowing the whole document.
>
> Read this side-by-side with v1.0. Every section below names **exactly where
> in v1.0 the change lands** and what the replacement paragraph / table row
> / code block looks like.

---

## 0. Quick answer: where are they in v1.0?

| You asked about                                    | v1.0 location                                              | Status in v1.0                                                                                                          |
| -------------------------------------------------- | ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| **Django**                                         | Not present as a first-class runtime                        | **Gap.** v1.0 uses FastAPI + HTMX for L5. Needs to be reframed — La Suite *is* Django.                                   |
| **`suitenumerique/django-lasuite`**                | Mentioned only as "La Suite Docs" in ADR-018 / §18         | **Gap.** The shared library (auth, ProConnect OIDC, service base) is not wired into the stack.                           |
| **`suitenumerique/docs` (the app)**                | §6 goal #1 ingests from it; ADR-018 picks it for human docs | **Partial.** Listed as a *source* and as the human docs layer, but not as the L1 UI host.                               |
| **`stateful-y/kedro-dagster` (plugin)**            | §16 `pixi.toml` has a line `kedro-dagster = "*"`           | **Implicit.** Named as a package but the `kedro dagster init` integration pattern is never described.                    |
| **`boringdata/boring-semantic-layer`**             | Not present                                                 | **Gap.** v1.0 has no semantic layer — L3 goes straight from primary → graph. BSL slots between L2 and L3 naturally.      |
| **`addyosmani/agent-skills`**                      | §17.1 references "agent-skills" in the PartII.-meta prose, but no skills actually wired | **Gap.** Personas are custom markdown; skill packs aren't used.                                                         |

The rest of this addendum fixes those six rows.

---

## 1. Decisions on record — delta to §4

Add the following rows to the ADR table (keep v1.0's numbering; these are 021–026):

| #   | Decision                                     | Chosen                            | Rejected                         | Why                                                                                                                     |
| --- | -------------------------------------------- | --------------------------------- | -------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| 021 | Web framework for L5 (human surface)         | **Django 5 + django-lasuite**     | FastAPI-only, NestJS, Flask      | La Suite ecosystem is Django. django-lasuite ships auth (OIDC/ProConnect), base service scaffold, Renater/DINUM conventions. Reuse, don't rebuild. |
| 022 | Async / API service for L5 (machine surface) | **FastAPI, mounted behind Django** | Django REST Framework only       | Keep DRF for human-UI CRUD; put FastAPI on a sidecar path for LLM-adjacent streaming endpoints (SSE/WebSockets). Two tools, one Helm chart.         |
| 023 | Knowledge UI host                            | **suitenumerique/docs (Impress)** | Notion, custom Markdown viewer   | The human-facing wiki *is* the product UI. Use it as the read surface for digests, briefs, ADRs, drift reports.        |
| 024 | Kedro ↔ Dagster glue                         | **`kedro-dagster` plugin (kedro dagster init)** | Hand-written wrappers       | Auto-generates `definitions.py`, preserves Kedro hooks, unifies loggers in Dagster UI. One command.                     |
| 025 | Semantic layer                               | **`boring-semantic-layer` (BSL)** | Cube.js, hand-SQL, Metricflow    | Python-native, Ibis-powered, MCP-native — an LLM agent can hit semantic queries over DuckDB/BQ/Postgres via one tool.  |
| 026 | Agent skills packs                           | **`addyosmani/agent-skills` + private pack** | Roll our own                 | Reuse community skills (code-review, spec-write, test-gen); our five personas *compose* skills, they don't replace them. |
| 027 | Data lineage (column + row level)            | **OpenLineage, enforced by default** | Dagster-only lineage, hand-maintained diagrams, commercial (Monte Carlo, Collibra) | Open standard (Linux Foundation); first-class Dagster, Airflow, dbt, Spark, Flink integrations; Marquez reference server; column-level lineage is table-stakes for audit, drift-detection, and PII tracing. |

These six ADRs become files `docs/adrs/0021-django-lasuite.md` through `0026-agent-skills.md`.

---

## 2. Layer contract changes — delta to §11

### 2.1 New sub-layer: L2.5 Semantic

Insert between **§11.2 Compile** and **§11.3 Graph**:

> ### §11.2b Layer 2.5 — Semantic (primary → metrics & queryable dimensions)
>
> **Purpose.** Expose the primary tables as a *semantic model* — named
> dimensions, named measures, named time-grains — so that agents can ask
> "PRs merged by author by week for repo X" without writing SQL, and get
> the same answer the Kedro reports would.
>
> **Contract.**
> - **Input:** `primary/entities.parquet`, `primary/edges.parquet` plus any
>   starred `reporting/` tables.
> - **Output:** BSL `Model` objects (Python, in `src/sentinel/semantic/models/`)
>   + an MCP server (BSL ships one) that exposes them to agents.
> - **Guarantees:** every `Measure` is backed by a unit test; every `Dimension`
>   has a defined granularity; the semantic layer is the **only** surface
>   agents use for aggregate questions (no ad-hoc SQL by agents).
> - **Forbidden:** joining to raw data (must go via primary); mutating primary.
>
> **Structure.** `src/sentinel/semantic/` with one `Model` per entity type
> (PR, issue, doc, incident). The MCP endpoint runs as a FastMCP sidecar in
> the same pod as the agent workers.

### 2.2 L5 split — Human surface vs Machine surface

Replace **§11.5** with:

> ### §11.5 Layer 5 — Surface (artifact → human/tool)
>
> The Surface is split in two, deployed as two processes behind one ingress:
>
> **§11.5a Human surface — Django + django-lasuite + Docs**
> - **Stack:** Django 5, django-lasuite for auth + ProConnect OIDC + service
>   base, `suitenumerique/docs` embedded or reverse-proxied at `/wiki`.
> - **Responsibilities:** login, admin, PR/oncall context cards rendered
>   server-side, digests and ADRs written as Docs pages, a Django admin
>   for WorkOrders and Artifacts.
> - **Why Django:** the ecosystem we integrate with is Django; reusing
>   django-lasuite gets us ProConnect + common middleware for free.
>
> **§11.5b Machine surface — FastAPI + GraphQL + MCP**
> - **Stack:** FastAPI (async endpoints, streaming), Strawberry GraphQL,
>   FastMCP server (for IDEs and LLM agents).
> - **Responsibilities:** `/context/pr`, `/context/oncall`, `/work-orders`,
>   `/graph/*`, MCP tools, webhooks.
> - **Why FastAPI here:** LLM calls want SSE + async; that's not Django's
>   sweet spot. Both apps share the same SQLAlchemy models through a thin
>   `sentinel.storage` package — they do not share the ORM layer.

### 2.3 Reaffirm L1: sources include Docs itself

Append to **§11.1**:

> The `lasuite` connector in v1.0 is renamed `docs_impress` and pulls from
> the `suitenumerique/docs` instance we host as our own knowledge UI.
> This closes the loop: Docs is both a *source* and a *surface*.

---

## 3. Repository layout — delta to §15

Additions (not replacements):

```
src/sentinel/
├── web/                         # NEW — Django project
│   ├── manage.py
│   ├── sentinel_web/
│   │   ├── settings/
│   │   │   ├── base.py          # uses lasuite.settings.base
│   │   │   ├── dev.py
│   │   │   └── prod.py
│   │   ├── urls.py              # mounts FastAPI at /api, Docs at /wiki
│   │   └── asgi.py              # ASGI app that composes Django + FastAPI
│   ├── apps/
│   │   ├── work_orders/         # Django app — WorkOrder admin + forms
│   │   ├── artifacts/
│   │   ├── context_cards/       # PR / oncall / digest views
│   │   └── proconnect/          # thin wrapper over lasuite's ProConnect
│   └── templates/               # server-rendered HTMX where Docs isn't enough
│
├── semantic/                    # NEW — Boring Semantic Layer models
│   ├── __init__.py
│   ├── models/
│   │   ├── pr.py                # BSL Model for pull requests
│   │   ├── issue.py
│   │   ├── doc.py
│   │   └── incident.py
│   ├── server.py                # FastMCP server exposing the models
│   └── fixtures/                # golden SQL for each measure's unit test
│
├── agents/
│   ├── skills/                  # NEW — skill packs composed by personas
│   │   ├── vendor/              # git-submodule-style mirror of agent-skills
│   │   ├── sentinel/            # our private skills (graph.query, drift-scan…)
│   │   └── compose.py           # resolves "analyst uses: [summarize, cite]"
│   └── ...
```

Deletions: none. Everything in v1.0 stays; the Django app is a new surface
**in addition to** the FastAPI app, not a replacement.

---

## 4. `pixi.toml` — delta to §16

Add to `[dependencies]`:

```toml
# --- web: django + la suite ---
django = "5.1.*"
djangorestframework = ">=3.15"
django-extensions = "*"
django-cors-headers = "*"
whitenoise = "*"
django-environ = "*"
uvicorn = ">=0.32"              # already present, reused for ASGI
```

Add to `[pypi-dependencies]`:

```toml
# La Suite conventions (auth, ProConnect, service base)
django-lasuite = ">=0.0.23"

# Kedro ↔ Dagster plugin (ADR-024)
kedro-dagster = ">=0.5"

# Semantic layer (ADR-025)
boring-semantic-layer = ">=0.1"

# Agent skills (ADR-026) — vendored via git submodule in src/sentinel/agents/skills/vendor,
# plus the runtime loader:
agent-skills-runtime = ">=0.1"  # if not on PyPI, drop in as a local path dep
```

Add to `[tasks]`:

```toml
# django
web = "python src/sentinel/web/manage.py runserver 0.0.0.0:8001"
migrate = "python src/sentinel/web/manage.py migrate"
makemigrations = "python src/sentinel/web/manage.py makemigrations"
collectstatic = "python src/sentinel/web/manage.py collectstatic --noinput"
createsuperuser = "python src/sentinel/web/manage.py createsuperuser"

# kedro-dagster glue
kd-init = "kedro dagster init --env local"
kd-dev  = "kedro dagster dev --env local"

# semantic
semantic-serve = "python -m sentinel.semantic.server"
semantic-test  = "pytest tests/unit/semantic -q"

# skills
skills-sync  = "git submodule update --remote src/sentinel/agents/skills/vendor"
skills-lint  = "python -m sentinel.agents.skills.compose --check"
```

The `dagit` task from v1.0 is **removed** in favour of `kd-dev`; the kedro-dagster
plugin generates the workspace automatically from the Kedro project config.

---

## 5. django-lasuite integration — how it actually plugs in

`django-lasuite` is the thin shared library the La Suite Django projects use.
Treat it as we'd treat an internal "platform" package. Concretely:

**`src/sentinel/web/sentinel_web/settings/base.py`**

```python
from lasuite.settings.base import *  # type: ignore[import]
# inherits: AUTH_USER_MODEL, OIDC setup, logging, i18n, renater/proconnect hooks

INSTALLED_APPS = LASUITE_BASE_APPS + [
    "lasuite.proconnect",        # OIDC / France Connect+ for agents sector
    "sentinel.web.apps.work_orders",
    "sentinel.web.apps.artifacts",
    "sentinel.web.apps.context_cards",
    "rest_framework",
    "corsheaders",
]

MIDDLEWARE = LASUITE_BASE_MIDDLEWARE + [
    "corsheaders.middleware.CorsMiddleware",
    "sentinel.web.middleware.TraceHeaderMiddleware",  # propagate OTel traceparent
]

# Docs (suitenumerique/docs) integration — we reverse-proxy it at /wiki and
# share the ProConnect session cookie via the common domain.
DOCS_IMPRESS_URL = env("SENTINEL_DOCS_URL", default="http://docs:8000/")
DOCS_IMPRESS_SHARED_DOMAIN = env("SENTINEL_SHARED_DOMAIN", default=".sentinel.local")
```

**Why this pays off**

- ProConnect/OIDC is done for us — no hand-rolled auth for French-sector deploys.
- Emails, URLs, error pages, i18n, logging conventions all match the rest of
  La Suite; an operator who has run Docs already knows how to run Sentinel.
- Upgrades are a `pixi upgrade django-lasuite` away.

**Caveat.** `django-lasuite` is small (v0.0.x, MIT). Pin exactly, watch
upstream. If something we need is missing, upstream a PR rather than forking.

---

## 6. `suitenumerique/docs` — as UI host, not as dependency

Two things collapse into one:

1. **Docs is the wiki where humans read Sentinel's output.** Every digest,
   ADR, drift report and weekly brief is rendered as a Docs page (via
   Docs's REST API). We don't ship our own Markdown viewer.
2. **Docs is one of the sources we ingest.** The `docs_impress` connector
   (L1, renamed from `lasuite`) reads pages + comments + page history, so
   Sentinel sees what humans write into Docs *and* can close the loop by
   writing back to it.

**Deployment pattern.** In `helm/sentinel/templates/`, add a subchart
dependency on Docs's upstream Helm chart (it supports Kubernetes natively).
Share Postgres and MinIO between Sentinel and Docs by namespace, not by
database — they get separate logical DBs on the same PG instance.

**Write path.**

```python
# src/sentinel/api/clients/docs_impress.py
from httpx import AsyncClient

class DocsClient:
    async def publish(self, title: str, markdown: str,
                      parent_id: str | None = None) -> dict:
        async with AsyncClient(base_url=self.base_url) as c:
            r = await c.post("/api/v1.0/documents/",
                             json={"title": title, "content": markdown,
                                   "parent": parent_id})
            r.raise_for_status()
            return r.json()
```

Now when the Analyst agent finishes a digest, the Artifact includes both
the Markdown blob in MinIO *and* a `docs_page_id` pointing at the rendered
page in Docs. PO reads both during review.

---

## 7. `kedro-dagster` — the glue we implied but didn't detail

v1.0 listed `kedro-dagster` as a package. v1.1 explains the pattern.

**One-time setup (run once per repo):**

```bash
pixi run kd-init           # runs `kedro dagster init --env local`
# → generates src/sentinel/orchestration/dagster_defs/definitions.py
# → generates conf/local/dagster.yml
```

**`conf/local/dagster.yml`** (Sentinel-specific):

```yaml
schedules:
  nightly:
    cron_schedule: "0 2 * * *"
  hourly:
    cron_schedule: "0 * * * *"

executors:
  sequential:
    in_process:
  parallel:
    multiprocess:
      max_concurrent: 4
  k8s:
    k8s_job_executor:
      image_pull_policy: IfNotPresent
      job_namespace: sentinel

jobs:
  compile:
    pipeline:
      pipeline_name: compile
    schedule: nightly
    executor: parallel
  graph:
    pipeline:
      pipeline_name: graph
    schedule: nightly
    executor: parallel
  ingest_github:
    pipeline:
      pipeline_name: ingest_github
    schedule: hourly
    executor: sequential
```

**What changes in v1.0's §20.** The hand-written `assets.py`, `schedules.py`,
`sensors.py` in v1.0 shrinks: the plugin generates most of it. We keep the
hand-written **asset checks** (e.g. `no_dangling_edges`) and the **drift
sensor** — those are Sentinel-specific and not derivable from Kedro.

**Benefit.** Kedro hooks (catalog loading, parameter resolution, MLflow
tracking if we add it in Phase 4) are preserved in Dagster runs. Logger
unification means Kedro node logs show up in the Dagster UI — one place
to debug a pipeline.

---

## 8. `boring-semantic-layer` — Sentinel's new L2.5

BSL is Python-native, sits on Ibis, speaks SQL to DuckDB/Postgres/BigQuery,
and ships an MCP server. It replaces the role Cube or Metricflow would play
in a typical data stack, with the added bonus that **an LLM can call the
same semantic queries a human dashboard can**.

### 8.1 A Sentinel Model

`src/sentinel/semantic/models/pr.py`:

```python
from boring_semantic_layer import Model, Dimension, Measure, TimeDimension
import ibis

def pr_model(con: ibis.BaseBackend) -> Model:
    t = con.table("primary_entities").filter(lambda x: x.type == "pr")
    edges = con.table("primary_edges")

    return Model(
        name="pull_request",
        table=t,
        dimensions=[
            Dimension("id",      t.id),
            Dimension("repo",    t.payload["repo"].cast("string")),
            Dimension("author",  t.payload["author"].cast("string")),
            Dimension("state",   t.payload["state"].cast("string")),
        ],
        time_dimensions=[
            TimeDimension("merged_at", t.payload["merged_at"].cast("timestamp")),
        ],
        measures=[
            Measure("count", t.id.count()),
            Measure("merged",
                    t.id.count(where=t.payload["state"] == "merged")),
            Measure("unique_authors", t.payload["author"].nunique()),
        ],
    )
```

### 8.2 Exposed to agents via MCP

`src/sentinel/semantic/server.py`:

```python
from fastmcp import FastMCP
from boring_semantic_layer.mcp import register_models
from sentinel.semantic.models import pr_model, issue_model, doc_model, incident_model
import ibis

mcp = FastMCP("sentinel-semantic")
con = ibis.postgres.connect(url=os.environ["SENTINEL_PG_DSN"])

register_models(mcp, [
    pr_model(con), issue_model(con), doc_model(con), incident_model(con),
])

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

### 8.3 What this unlocks for agents

The Analyst's weekly-digest prompt used to say *"query the graph and tell me
what changed."* In v1.1 it says:

> Call `semantic.query({ model: "pull_request", measures: ["merged", "unique_authors"], group_by: ["repo"], time: {since: "-7d"} })` for the raw numbers, then narrate.

The agent can't hallucinate a column. It can't write a wrong JOIN. BSL
constrains what's askable to what we've modeled — and every new model is a
PR with a unit test, which is exactly what we want.

### 8.4 Where it lives in the runtime

In `§14 Runtime Topology`: add a deployment **`sentinel-semantic`** next to
`sentinel-agents`. The agents call it over stdio MCP (or TCP in prod).
Schema: a read-only Postgres user with access to `primary.*` only.

---

## 9. `addyosmani/agent-skills` — composing, not rewriting

`agent-skills` is a curated collection of reusable skill packs for Claude
(and similar). Each skill is a directory with a `SKILL.md`, optional
reference docs, and sometimes small scripts. Perfect for what our five
personas need to do — we want personas to *compose skills*, not
to contain all their knowledge inline.

### 9.1 Directory layout

```
src/sentinel/agents/skills/
├── vendor/                         # git submodule → addyosmani/agent-skills
│   ├── code-review/
│   ├── test-generation/
│   ├── spec-writing/
│   └── ...
└── sentinel/                       # our private pack (Apache-2.0)
    ├── graph.query/
    │   ├── SKILL.md
    │   └── reference/queries.md
    ├── drift.scan/
    │   └── SKILL.md
    ├── citation.check/
    │   └── SKILL.md
    └── semantic.call/
        └── SKILL.md
```

### 9.2 Persona → skill mapping

Replace v1.0 §18 persona `tools:` lines with `skills:` lists. Example —
**Analyst**:

```yaml
---
name: analyst
role: Analyst
model: anthropic/claude-sonnet-4
temperature: 0.2
skills:
  # from vendor/
  - summarize
  - markdown-structured-output
  # from sentinel/
  - graph.query
  - semantic.call
  - citation.check
---
```

A lightweight loader (`src/sentinel/agents/skills/compose.py`) concatenates
the `SKILL.md` of each listed skill into the system prompt at crew-build
time. The persona markdown becomes 40 lines of *charter + refusals*, and
the know-how lives in reusable skills.

### 9.3 Why this matters

- **Less prompt duplication.** `citation.check` is used by Analyst, Architect,
  and QA; define it once.
- **Upstream improvements come for free.** When `agent-skills` ships a
  better `code-review` skill, we `git submodule update` and ship it.
- **Private skills stay private.** `sentinel/graph.query` knows our schema;
  it's not something we upstream.
- **Tests go with skills.** Each skill has a `tests/` folder with Inspect
  AI tasks. The eval harness in §26 runs them per-skill, not per-persona —
  dramatically easier to localize regressions.

### 9.4 One caveat

Don't over-skill. If a skill has one user, inline it in the persona until
it has two. Premature skill extraction is as bad as premature abstraction.

---

## 9b. OpenLineage — lineage as a contract, not a dashboard

**Position.** OpenTelemetry traces the *control plane* (who called what,
when, how long, how much). OpenLineage traces the *data plane* (which
column in which output table was derived from which column in which
input table, via which run, by which job). They are complementary — we
run both, mandatory on every asset and every agent tool call that
touches data.

### 9b.1 ADR restated (ADR-027)

Lineage is not opt-in. A pipeline that does not emit a correct
`RunEvent` on start/complete/fail, with `inputs` and `outputs`
populated and column-level `columnLineage` facets attached where
applicable, **fails CI**. Same rule as "no secret in a log": no data
move without a lineage event.

### 9b.2 Where it lives in the stack

| Emitter                        | How                                                                                                                   |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------- |
| **Dagster assets**             | `dagster-openlineage` integration — every asset materialization emits a `RunEvent` with lineage derived from asset deps. |
| **Kedro pipelines (inside Dagster jobs)** | `openlineage-kedro` hook — per-node lineage, including dataset I/O from the catalog. Column lineage emitted where node is pure SQL/Ibis. |
| **Spark / dbt (if adopted)**   | Native OpenLineage integrations; we don't run these in v1.0 but the receiver is ready for v1.2+.                         |
| **Agent tool calls that write** | Custom wrapper in `src/sentinel/observability/lineage.py` wraps every `repo.write`, `graph.write`, `docs.publish` tool call and emits a `RunEvent` with a synthetic `job` namespaced as `agent.<role>`. Artifact → source edges show up in Marquez next to the pipeline lineage. |
| **Ibis / BSL queries**         | Ibis expression trees are parsed to emit column-level lineage for every semantic-layer read (and every analytical write). We enable this via a small monkey-patch in `sentinel.semantic.lineage`.     |

### 9b.3 New service: Marquez

Add to §14 runtime topology: **`marquez`** (OpenLineage reference backend;
Postgres-backed; ships with a web UI). It receives events over HTTP from
every emitter via an OpenLineage transport configured in
`conf/base/openlineage.yml`.

```yaml
# conf/base/openlineage.yml
transport:
  type: http
  url: http://marquez:5000
  endpoint: /api/v1/lineage
  timeout: 5.0
facets:
  disabled: []                   # never disable facets; we want everything
  spec_version: "1-0-5"
namespace: sentinel.${SENTINEL_ENV}
```

### 9b.4 `pixi.toml` additions

Append to `[pypi-dependencies]`:

```toml
openlineage-python = ">=1.20"
openlineage-dagster = ">=1.20"
openlineage-airflow = ">=1.20"   # only if we grow an Airflow edge
```

Append to `[dependencies]`:

```toml
marquez = "*"                    # dev-only; prod runs official image
```

Append to `[tasks]`:

```toml
lineage-up     = "docker compose up -d marquez"
lineage-verify = "python -m sentinel.observability.lineage verify --since=1h"
lineage-test   = "pytest tests/unit/observability/lineage -q"
```

### 9b.5 The emitter wrapper (canonical pattern)

```python
# src/sentinel/observability/lineage.py
from __future__ import annotations
import os, uuid, datetime as dt
from contextlib import contextmanager
from openlineage.client import OpenLineageClient
from openlineage.client.run import Run, RunEvent, RunState, Job
from openlineage.client.facet import (
    SchemaDatasetFacet, SchemaField, ColumnLineageDatasetFacet,
    ColumnLineageDatasetFacetFieldsAdditional,
    ColumnLineageDatasetFacetFieldsAdditionalInputFields,
    SourceCodeLocationJobFacet, DocumentationJobFacet,
)

_client = OpenLineageClient.from_environment()
_NS = os.environ.get("SENTINEL_OL_NAMESPACE", "sentinel.local")


@contextmanager
def job_run(job_name: str, *, inputs, outputs, column_map=None,
             source_url: str | None = None, doc: str | None = None):
    """Wrap any unit of work that touches data.

    `inputs`/`outputs`: list of Dataset objects.
    `column_map`: {output_col: [(input_ds, input_col), ...]} — column lineage.
    """
    run_id = str(uuid.uuid4())
    job = Job(namespace=_NS, name=job_name,
              facets={
                  **({"sourceCodeLocation": SourceCodeLocationJobFacet(
                      "git", source_url)} if source_url else {}),
                  **({"documentation": DocumentationJobFacet(doc)} if doc else {}),
              })
    run = Run(runId=run_id)

    if column_map:
        for out in outputs:
            out.facets["columnLineage"] = _column_facet(column_map)

    _client.emit(RunEvent(RunState.START,
                          dt.datetime.utcnow().isoformat() + "Z",
                          run, job, inputs=inputs, outputs=outputs))
    try:
        yield run_id
        _client.emit(RunEvent(RunState.COMPLETE,
                              dt.datetime.utcnow().isoformat() + "Z",
                              run, job, inputs=inputs, outputs=outputs))
    except Exception as e:
        _client.emit(RunEvent(RunState.FAIL,
                              dt.datetime.utcnow().isoformat() + "Z",
                              run, job, inputs=inputs, outputs=outputs))
        raise


def _column_facet(col_map) -> ColumnLineageDatasetFacet:
    fields = {}
    for out_col, sources in col_map.items():
        fields[out_col] = ColumnLineageDatasetFacetFieldsAdditional(
            inputFields=[
                ColumnLineageDatasetFacetFieldsAdditionalInputFields(
                    namespace=_NS, name=ds, field=col,
                    transformations=[],
                ) for ds, col in sources
            ],
            transformationDescription="", transformationType="IDENTITY",
        )
    return ColumnLineageDatasetFacet(fields=fields)
```

Every write path uses this context manager. The CI lint in §9b.7 scans
for `repo.write`, `graph.write`, `docs.publish`, and direct
`sqlalchemy` mutations that are **not** wrapped and fails the build.

### 9b.6 Column-level lineage in Kedro nodes

The `compile` pipeline in v1.0 §19 becomes lineage-aware with zero
code changes in node bodies — the `openlineage-kedro` hook wraps
`before_node_run` / `after_node_run` and reads the catalog to emit
dataset I/O. For pure-SQL or Ibis nodes we go further: the
`sentinel.semantic.lineage` patch walks the Ibis expression tree and
derives `columnLineage` automatically.

For non-SQL nodes (pandas transforms), we require the author to
attach a `column_map=` argument to the `node(...)` declaration, or
CI fails the node registration. No exceptions.

```python
# src/sentinel/pipelines/compile/pipeline.py (excerpt, v1.1)
node(
    resolve_people,
    inputs=["int_github", "int_jira", "int_slack"],
    outputs="primary_people",
    name="resolve_people",
    tags={"lineage.column_map": {
        "id":    [("int_github", "actor_email"),
                  ("int_jira",   "reporter_email"),
                  ("int_slack",  "user_email")],
        "name":  [("int_github", "actor_name"),
                  ("int_jira",   "reporter_name"),
                  ("int_slack",  "user_name")],
        "email": [("int_github", "actor_email"),
                  ("int_jira",   "reporter_email"),
                  ("int_slack",  "user_email")],
    }},
),
```

### 9b.7 CI enforcement

Add to `.github/workflows/ci.yml`:

```yaml
  lineage-gate:
    runs-on: ubuntu-latest
    needs: lint-and-test
    steps:
      - uses: actions/checkout@v4
      - uses: prefix-dev/setup-pixi@v0.8.1
      - run: pixi install
      - run: pixi run lineage-up
      - run: pixi run kd-dev --help   # warms the dagster defs
      - run: pixi run python -m sentinel.observability.lineage static-check
        # Fails if any Kedro node or agent tool writes without a column_map
        # or a documented exemption in conf/base/openlineage_exemptions.yml.
      - run: pixi run compile
      - run: pixi run lineage-verify --strict
        # Asserts: every output dataset of `compile` has a columnLineage facet
        # and every facet references an existing input column.
```

Exemptions live in `conf/base/openlineage_exemptions.yml`, are reviewed
by the Architect agent, and expire in 30 days — an exempt node that
isn't fixed in a month re-opens the build failure.

### 9b.8 What agents do with lineage

Three new skills and one new Artifact type:

- **Skill `lineage.trace(asset|column)`** — Analyst, Architect, QA can ask
  "what produced this value?" and get a directed subgraph from Marquez.
- **Skill `lineage.impact(asset|column)`** — inverse direction: "what
  breaks if I change this column?" Developer uses this before a refactor.
- **Skill `lineage.pii(column)`** — classifier over columnLineage to flag
  downstream columns that transitively carry PII from ingress. QA uses this
  in the weekly drift report.
- **New Artifact type `lineage-report`** — Architect emits one of these
  whenever drift or a vocabulary violation touches a column that has
  downstream consumers outside the known graph. Delivered to Docs with
  a signed-off PO review.

### 9b.9 Rollout delta

- **Phase 1:** stand up Marquez; wire Dagster + Kedro OpenLineage
  emitters; CI lineage-gate as warn-only.
- **Phase 2:** flip lineage-gate to error; backfill column_map on every
  existing node.
- **Phase 3:** agent-visible skills (`lineage.trace`, `lineage.impact`).
- **Phase 4:** `lineage.pii` classifier + automated PII-impact report
  in the weekly digest.

### 9b.10 Why this matters (one paragraph)

OpenTelemetry answers "what happened." OpenLineage answers "where did
this number come from, and what else depends on it." An AI factory that
can't answer the second question will eventually produce an artifact
with a number in it that someone trusts and is wrong about. Mandatory,
CI-enforced, column-level lineage is the cheapest insurance against
that failure mode — and it composes perfectly with the OpenTelemetry
traces we already emit: one `traceparent` can be attached to every
OpenLineage `RunEvent` as a facet, so a single Grafana click walks you
from a slow span to the exact rows it read.

---

## 10. Revised §14 Runtime Topology (v1.1)

```
                ┌───────────────────────────────────────────────────────┐
                │                    OpenShift namespace                │
                │                                                       │
   users ──────►│  ingress ──► sentinel-web    (Django + lasuite, 3×)   │
                │                    │                                  │
                │                    ├──► /wiki      → docs-impress     │
                │                    ├──► /admin     → Django admin     │
                │                    └──► /api/*     → sentinel-api     │
                │                                                       │
                │  sentinel-api      (FastAPI + GraphQL + MCP, 3×)      │
                │          │                                            │
                │          ▼                                            │
                │  sentinel-agents   (CrewAI / LangGraph workers, 2×)   │
                │    │        │                                         │
                │    │        └─► sentinel-semantic (BSL+MCP sidecar)   │
                │    ▼                                                  │
                │  LiteLLM gateway ──► Anthropic / OpenAI / local vLLM  │
                │                                                       │
                │  dagster-webserver + daemon (via kedro-dagster)       │
                │          │                                            │
                │          ▼                                            │
                │  sentinel-compile  (Kedro k8s jobs, parallel exec)    │
                │                                                       │
                │  postgresql (sentinel + docs + marquez)               │
                │          ◄── minio (raw / primary / artifacts)        │
                │                                                       │
                │  langfuse + otel-collector + tempo + loki + grafana   │
                │  marquez (OpenLineage backend + UI)                   │
                │                                                       │
                └───────────────────────────────────────────────────────┘
```

Fourteen deployments (was ten). New: `sentinel-web`, `sentinel-semantic`,
`docs-impress`, `marquez`.

---

## 11. Rollout delta (§29)

### Phase 1 — Foundation (unchanged in shape, add items)

- **Add:** `pixi run kd-init`; the Dagster defs are generated, not hand-written.
- **Add:** stand up Docs (as a subchart); wire ProConnect via django-lasuite on a stub Django app.
- **Defer:** semantic layer and agent-skills until Phase 2.

### Phase 2 — Agents (was: digest-only; now: digest on top of semantic)

- **Add:** ship BSL models for `pull_request` + `issue` (two models, not four, is enough).
- **Add:** Analyst persona uses `semantic.call` + `graph.query` + `citation.check`.
- **Add:** write digests **into Docs** rather than a Slack channel; post a Slack *link* to the Docs page.

### Phase 3 — Build loop (add skills layer)

- **Add:** vendor `agent-skills` via submodule; wire `compose.py`.
- **Add:** Developer + QA personas compose skills; personas shrink from ~100 lines each to ~40.

### Phase 4 — Production (one extra thing to prove)

- **Add:** ProConnect round-trip in prod; renater-aware deploy; airgap bundle includes Docs + BSL images.
- **Add:** subchart version pinning — Docs + django-lasuite upgrades are their own release cadence.

No phase slides by more than a week. The extra scope is paid for by
`kedro-dagster` (saves ~3 days) and `agent-skills` (saves ~1 week of
per-persona prompt-wrangling).

---

## 12. Other mature Python components worth considering (my shortlist)

You asked for ideas — these are the ones I'd seriously evaluate for v1.2+,
roughly in order of value-per-week-of-integration:

1. **Ibis (already transitive via BSL)** — standardize on Ibis for *all*
   analytic SQL we hand-write. Stops us from fragmenting across psycopg
   raw SQL, pandas, and DuckDB.
2. **Instructor** — enforce Pydantic models on LLM outputs. We're going to
   want this the moment the Architect agent starts drafting ADRs.
3. **Prefect 3** — not as a replacement for Dagster; as a lightweight
   *per-request* workflow for long-running agent tasks (e.g., "implement
   this story") where Dagster is overkill.
4. **Marvin** — small LLM-native typed utilities (classify, extract, cast).
   Good glue for the Analyst; not load-bearing.
5. **Hamilton** — dataflow DSL for the *inside* of Kedro nodes when a node
   gets lineage-heavy. Only pull in if a node in `src/sentinel/pipelines/`
   crosses ~300 lines.
6. **Granian** (ASGI server, Rust) — swap for uvicorn in prod if we ever
   hit a perf wall at the Django+FastAPI boundary. Drop-in.
7. **pyfaktory / dramatiq / procrastinate** — background jobs backed by
   Postgres instead of Redis. `procrastinate` in particular is Django-first,
   French-authored, fits our stack ideologically.
8. **OpenCost + KubeCost** — cost attribution per agent per WorkOrder,
   joined back into the Grafana dashboards we already have.
9. **Pydantic AI** — an alternative to CrewAI *and* LangGraph that's
   Pydantic-model-first. Worth a Phase 5 spike once CrewAI's ceiling shows.
10. **Temporal** — if Phase 5 needs durable, retryable, human-in-the-loop
    agent workflows (e.g., "QA waits 24h for a human override") then
    Temporal is the right answer; Dagster and Prefect aren't.

None of these block v1.1. Listed so the roadmap has somewhere to grow.

---

## 13. Open questions this addendum creates

Add to §B:

7. **Docs ↔ Sentinel round-trip rate limit.** If we publish every digest
   and drift report to Docs, are we going to hammer the instance? Measure
   in Phase 2, cap writes to 1/minute/agent in Phase 3.
8. **Semantic model ownership.** Who owns a BSL `Model` — the team that
   owns the source, or the Sentinel team? Proposal: source team owns the
   primary table; Sentinel team owns the model. Revisit once three teams
   have tried adding a model.
9. **Skill vs persona vs tool boundary.** Skills are markdown; tools are
   Python; personas compose both. We need a rule that says "this goes in
   a skill, this goes in a tool" to prevent drift. Propose: if it
   executes code against live data, it's a tool; if it's
   prompt-instruction, it's a skill.
10. **django-lasuite upstream velocity.** v0.0.x; what's our fallback if a
    breaking change ships that we can't upgrade to? Pin with a floor,
    fork with intent to re-merge within 30 days.
11. **Lineage cardinality.** At what volume does Marquez's Postgres
    schema stop keeping up (events/second, retention)? Benchmark in
    Phase 2 with a replay of 30 days of ingestion; decide retention
    policy (raw events 30 days, aggregated lineage forever) before
    Phase 3 exposes the skills to agents.
12. **Lineage for LLM-generated code.** When a Developer agent writes a
    new Kedro node, who attaches the `column_map`? Proposal: the agent
    proposes it; QA verifies by running `lineage-verify --strict`
    against the new branch; PO refuses to close the story until strict
    passes. This is the load-bearing reason strict mode exists.

---

**End of addendum.** The delta is additive: every change in v1.1 slots into
a named section of v1.0, and no v1.0 decision is reversed — only refined.
Fold in by regenerating `Sentinel-Build-Spec.md` with these edits applied,
or keep the pair as-is and treat this as the canonical source until v1.1
ships.
