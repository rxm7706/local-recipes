# T5 Django, Python and runtime stack — digest

All accessed 2026-12-23. Confidence: H = primary source read directly or package index; M = official page read through a summarising fetcher, or vendor page; L = secondary. "PyPI:x" = https://pypi.org/pypi/x/json. "/12m" = non-pre-release versions uploaded since 2025-12-23. "GH:o/r" = https://github.com/o/r.

## Q1 Django

- Latest release is 6.1.4, 2026-12-02 — PyPI:django, accessed 2026-12-23 [confidence: H]

| Series | Released | Mainstream ends | Extended ends | Python |
|---|---|---|---|---|
| 5.2 LTS (5.2.20) | — | 2025-12-03 (passed) | April 2028 | 3.10–3.14 |
| 6.0 | 2025-12-03 | 2026-08-04 (passed) | April 2027 | 3.12–3.14 |
| 6.1 | 2026-08-05 | April 2027 | December 2027 | 3.12–3.15 |
| 6.2 LTS (not out) | 2027-04-06 planned | December 2027 | April 2030 | 3.12–3.15 |

Sources [H/M]: https://www.djangoproject.com/download/ , https://docs.djangoproject.com/en/6.1/faq/install/ , https://docs.djangoproject.com/en/dev/releases/6.2/

- 6.2 milestones: feature freeze 2027-01-19, beta 02-23, RC 03-23, final 04-06 — https://www.djangoproject.com/download/6.2/roadmap/ , accessed 2026-12-23 [confidence: M]
- DEP 20: from January 2028 one release a year, named by year (Django 2028), three years' support each, LTS label dropped — https://www.djangoproject.com/weblog/2026/aug/10/annual-release-cycle/ , accessed 2026-12-23 [confidence: H]

### 6.0 and 6.1

- 6.0 added `django.tasks`, built-in CSP (`SECURE_CSP`, `SECURE_CSP_REPORT_ONLY`, nonces) and template partials (`partialdef`, `partial`, `template#partial`) — https://docs.djangoproject.com/en/6.0/releases/6.0/ , accessed 2026-12-23 [confidence: H]
- 6.1 added fetch modes (`FETCH_PEERS`, `FETCH_RAISE`), database-level `on_delete`, `MAILERS`, a `csp_nonce_attr` tag; its task changes are minor (picklable `Task`/`TaskResult`, decorator `**kwargs`) — https://docs.djangoproject.com/en/6.1/releases/6.1/ , accessed 2026-12-23 [confidence: H]

### django.tasks

- Core ships only `ImmediateBackend` and `DummyBackend`, no worker; docs call both development/testing only — https://docs.djangoproject.com/en/6.1/topics/tasks/ , accessed 2026-12-23 [confidence: H]
- Core states are READY, RUNNING, FAILED, SUCCESSFUL; capability flags are defer, async task, get result, priority; no cancel API and no retry configuration is documented — https://docs.djangoproject.com/en/6.1/ref/tasks/ , accessed 2026-12-23 [confidence: H]

| Third-party backend | Version (date) | PyPI status |
|---|---|---|
| django-tasks (backport; Immediate/Dummy only since 0.12) | 0.12.0 (2026-02-06) | Stable |
| django-tasks-db (`db_worker`, lock-file health check, pruning) | 0.13.0 (2026-08-28) | Beta |
| django-tasks-rq (priority has little effect) | 0.12.0 (2026-02-06) | Beta |
| django-tasks-celery | 0.1.1 (2026-04-08) | Beta |
| django-database-task | 0.6.0 (2026-09-30) | Beta |
| django-tasks-local (thread/process pool) | 2.0 (2026-01-21) | Beta |
| django-tasks-sqs / django-tasks-temporal | 0.2.0 / 0.1.0 | Alpha |

Sources [H]: PyPI:<name>; GH:RealOrangeOne/django-tasks-db ; GH:RealOrangeOne/django-tasks-rq

- Django's 6.2 notes have an empty Tasks section as of today — GH:django/django `docs/releases/6.2.txt`, accessed 2026-12-23 [confidence: H]
- Retry/backoff (#142), timeout (#144) and scheduling (#181) requests are still open — https://github.com/django/new-features/issues , accessed 2026-12-23 [confidence: H]

### Async, 6.2

- Views can be async and QuerySets have `a`-prefixed methods, but transactions do not work in async mode and persistent connections should be disabled; a client disconnect raises `CancelledError` — https://docs.djangoproject.com/en/6.1/topics/async/ , accessed 2026-12-23 [confidence: H]
- 6.2 so far: async signal receivers run sequentially; most Django middleware sets `async_capable = False`; multiline template tags; HTTP `QUERY`; `django` becomes the preferred CLI name; `JsonResponse(safe=)` deprecated; PostgreSQL 16 minimum — https://docs.djangoproject.com/en/dev/releases/6.2/ , accessed 2026-12-23 [confidence: H]

## Q2 HTTP API layer

| Library | Latest (date), /12m | Async | OpenAPI / status |
|---|---|---|---|
| DRF | 3.18.3 (2026-10-06), 7 | No native (third-party `adrf` 0.1.14) | Feature-complete; built-in schema generation deprecated; Django 5.2–6.1 |
| django-ninja | 1.8.0 (2026-11-08), 13 | Yes | 3.1.0, incl. webhooks |
| django-ninja-extra | 0.31.7 (2026-08-17), 8 | via Ninja | Classifiers stop at Django 6.0 |
| djangorestframework-jsonapi | 9.0.0 (2026-10-27), 1 | DRF-based | Adds Django 6.0/6.1; breaking include-filter change |
| drf-spectacular | 0.30.0 (2026-07-06), 1 | n/a | 3.0.3 default, 3.1/3.2 opt-in; README lists DRF ≤3.17, Django ≤6.0 |
| django-bolt | 0.14.0 (2026-12-13), 36 | Async-first; SSE, WebSocket; own Rust server | 3.1 (3.2 for QUERY); Alpha; Python ≥3.12 |
| django-modern-rest | 0.17.0 (2026-11-01), 19 | Sync and async | 3.1/3.2; Alpha |

Sources [H]: PyPI:<name>; GH:encode/django-rest-framework `docs/community/contributing.md`, `docs/api-guide/schemas.md`; GH:vitalik/django-ninja `ninja/openapi/schema.py`; GH:tfranzel/drf-spectacular ; https://bolt.farhana.li/topics/openapi/ ; GH:wemake-services/django-modern-rest

- 2026 survey API tools: DRF 73%, django-ninja 17% — https://lp.jetbrains.com/django-developer-survey-2026/ , accessed 2026-12-23 [confidence: M]

## Q3 Long-running jobs

| Tool, version (date), Python | Cancel a running job / liveness | Isolation per job |
|---|---|---|
| Celery 5.7.0 (2026-11-05), ≥3.10 | `revoke(terminate=True)` kills the pool child (docs: last resort); time limits | Reused prefork child; `max-tasks-per-child` recycles |
| Dramatiq 2.2.1 (2026-09-02), ≥3.10 | Best-effort time limits; abort needs `dramatiq-abort` 1.2.1 (2024-11-25); Redis-broker worker heartbeat | Worker processes/threads |
| Huey 3.5.5 (2026-12-11), undeclared | Revoke only before start; timeouts (no hard timeout for threads) | Worker thread/process/greenlet |
| RQ 3.1.0 (2026-12-10), ≥3.10 | `send_stop_job_command`; `job.last_heartbeat` | Forked work horse per job; `SimpleWorker` none |
| Procrastinate 3.12.0 (2026-11-19), ≥3.11 | Abort flag, cooperative (sync) or asyncio cancel; 10 s worker heartbeat, stalled retry | None documented on pages read; PostgreSQL |
| django-q2 1.11.1 (2026-08-26), ≥3.10 | No cancel found in docs; timeout terminates worker | Worker processes, recycle |
| Temporal SDK 1.38.0 (2026-12-09), ≥3.11 | Cancel arrives by heartbeat; thread activities get an exception, process-pool ones do not | Activity executor: thread or process |
| Hatchet SDK 2.2.0 (2026-12-22), ≥3.11 | Cancel signal; sync code polls `ctx.is_cancelled` | Runs in worker |
| DBOS 3.9.0 (2026-12-18), ≥3.10 | Cancels at next step boundary; async steps can be preemptible | In-process library; Postgres (SQLite code present) |
| Prefect 3.9.9 (2026-12-22), 3.11–3.15 | Worker terminates infrastructure; 180 s heartbeat, crashed after 9 min | Subprocess, Docker or Kubernetes Job |
| Dagster 1.13.35 (2026-12-18), 3.11–<3.15 | CANCELING then signal; monitoring daemon, max runtime | Process, Docker, Kubernetes Job, ECS |

Sources [H versions; M behaviour]: PyPI:<name>; https://docs.celeryq.dev/en/stable/userguide/workers.html ; https://dramatiq.io/cookbook.html ; GH:Bogdanp/dramatiq ; https://huey.readthedocs.io/en/latest/guide.html ; GH:rq/rq `docs/docs/workers.md`, `jobs.md`; GH:procrastinate-org/procrastinate `docs/howto` ; GH:django-q2/django-q2 ; GH:temporalio/sdk-python ; https://docs.hatchet.run/v1/cancellation ; https://docs.dbos.dev/python/tutorials/workflow-management ; https://www.prefect.io/docs/v3/advanced/detect-zombie-flows ; https://www.prefect.io/docs/v3/advanced/cancel-workflows ; https://www.prefect.io/docs/v3/concepts/work-pools ; https://dagster.io/docs/deployment/execution/run-launchers ; https://dagster.io/docs/deployment/execution/run-monitoring

- Prefect announced on 2026-07-13 that it is acquiring Dagster Labs; Dagster OSS is stated to stay actively developed — https://dagster.io/blog/prefect-is-acquiring-dagster , accessed 2026-12-23 [confidence: H]
- Kubernetes Jobs offer `activeDeadlineSeconds`, `backoffLimit`, `ttlSecondsAfterFinished`; suspending or deleting a Job removes its Pods — https://kubernetes.io/docs/concepts/workloads/controllers/job/ , accessed 2026-12-23 [confidence: H]
- I found no `django.tasks` backend that launches one Kubernetes Job per task (one search and a few PyPI name probes) — PyPI and web search, accessed 2026-12-23 [confidence: L]

## Q4 Live updates

- Channels 4.3.2 (2025-11-20) has had no release in 12 months; classifiers list Django up to 6.0; repository last pushed 2026-08-06, not archived — PyPI:channels, GH:django/channels, accessed 2026-12-23 [confidence: H]
- Under ASGI, `StreamingHttpResponse` takes an async iterator and supports SSE; disconnect cancels the coroutine; under WSGI a stream ties up a worker — https://docs.djangoproject.com/en/6.1/ref/request-response/ , accessed 2026-12-23 [confidence: H]
- django-eventstream 5.3.4 (2026-05-29, Beta) documents Daphne, optional database persistence for reconnects, and Redis or a GRIP proxy for multiple instances — GH:fanout/django-eventstream , accessed 2026-12-23 [confidence: H]
- django-pg-sse 0.9.1 (2026-12-22, Beta, very new) does SSE over PostgreSQL LISTEN/NOTIFY for htmx 4 — PyPI:django-pg-sse, GH:oliverandrich/django-pg-sse , accessed 2026-12-23 [confidence: M]

| ASGI server | Latest | Notes |
|---|---|---|
| Daphne | 4.2.3 (2026-07-21) | Channels' server; HTTP/2 |
| Uvicorn | 0.58.0 (2026-12-16) | Python ≥3.11; experimental HTTP/2; auto-selects `zttp`/`zuvloop` if installed |
| Granian | 2.8.10 (2026-12-03) | ASGI/RSGI/WSGI; HTTP/2; WebSocket; free-threading Beta |

Sources [H]: PyPI:<name>; https://github.com/Kludex/uvicorn/releases ; GH:emmett-framework/granian ; GH:django/daphne

- htmx 4.0.0 shipped 2026-08-28 on `fetch()`; npm `latest` is still 2.0.11 and `next` is 4.0.2, with promotion planned for early 2027; 2.x stays supported indefinitely — https://four.htmx.org/announcements/2026-08-28-htmx-4.0.0-is-released , https://registry.npmjs.org/htmx.org , accessed 2026-12-23 [confidence: H]
- htmx 4 bundles rewritten `hx-sse` and `hx-ws` extensions and makes attribute inheritance explicit — https://four.htmx.org/migration-guide-htmx-4/ , accessed 2026-12-23 [confidence: M]
- Other versions: Datastar 1.0.5 (2026-11-09), `datastar-py` 1.0.3 with Django helpers, Unpoly 3.15.0, Alpine 3.17.6 — GH:starfederation/datastar , PyPI, https://registry.npmjs.org , accessed 2026-12-23 [confidence: H]
- Survey: 33% use Django async; of those WebSockets 61%, async views 58%, Channels 51%, SSE/streaming 29%. JavaScript: React 38%, htmx 34%, Vue 17%, Alpine 14% — https://lp.jetbrains.com/django-developer-survey-2026/ , accessed 2026-12-23 [confidence: M]
- Live-job examples: NetBox (Django 6.1.4, django-rq) polls script results with htmx every 5 s; AWX (Django 5.2, Channels, Daphne) pushes job events over WebSockets — GH:netbox-community/netbox `templates/extras/script_result.html`, GH:ansible/awx `docs/websockets.md`, accessed 2026-12-23 [confidence: H]

## Q5 Identity

- django-allauth 65.23.3 (2026-12-22, 28 releases/12m) has moved its source to Codeberg — PyPI:django-allauth, accessed 2026-12-23 [confidence: H]
- It covers local accounts, social login, OIDC and SAML 2.0 clients, headless API (session or JWT), user sessions, and an OIDC identity provider (dynamic client registration, client ID metadata documents) — https://docs.allauth.org/en/latest/introduction/index.html , accessed 2026-12-23 [confidence: M]
- MFA: TOTP and recovery codes by default; WebAuthn, passkey login and passkey signup exist but default off — https://docs.allauth.org/en/latest/mfa/configuration.html , accessed 2026-12-23 [confidence: H]
- Keycloak, Microsoft, Okta, generic OIDC (multiple servers) and SAML providers are listed; the OIDC page describes no claim-to-group/role mapping — https://docs.allauth.org/en/latest/socialaccount/providers/openid_connect.html , accessed 2026-12-23 [confidence: M]
- 2026 brought a long run of allauth security fixes (rate-limit bypasses, open redirects, passwordless/MFA skips), the latest on 2026-12-22 — https://docs.allauth.org/en/latest/release-notes/recent.html , accessed 2026-12-23 [confidence: M]
- Alternatives: mozilla-django-oidc 5.0.2 (2025-12-19, none since), social-auth-app-django 8.3.0 (2026-12-10), Authlib 1.10.0 (2026-12-21); provider side, django-oauth-toolkit 3.4.2 (2026-12-03) — PyPI, accessed 2026-12-23 [confidence: H]
- Django core has an object-permission foundation but no implementation — https://docs.djangoproject.com/en/6.1/topics/auth/customizing/ , accessed 2026-12-23 [confidence: H]

| Library | Latest | Note |
|---|---|---|
| django-guardian | 3.5.4 (2026-12-22), 12/12m | Per-object permissions |
| rules | 3.5 (2024-09-02) | Predicate rules, no database; no recent release |
| django-tenants | 4.1.3 (2026-12-02) | PostgreSQL schema per tenant; Django 5.2–6.1 |
| django-organizations | 2.7.0 (2026-07-03) | Organisation accounts |
| django-scopes | 2.2.0 (2026-11-12) | Row-level tenant scoping |

Sources [H]: PyPI:<name> and each project's README.

## Q6 Python runtime

- Latest stable is CPython 3.15.3 (2026-12-08); 3.15.0 shipped 2026-10-09; 3.14.11 is current 3.14; 3.10 reached end of life October 2026; 3.11 ends October 2027 — https://www.python.org/downloads/ , accessed 2026-12-23 [confidence: H]
- Free-threading became officially supported in 3.14 (PEP 779) but is still a separate, non-default build; extensions not marked safe re-enable the GIL — https://docs.python.org/3.15/howto/free-threading-python.html , accessed 2026-12-23 [confidence: H]
- 3.15 adds `abi3t` (stable ABI for free-threaded builds, PEP 803) and `lazy import` (PEP 810) — https://docs.python.org/3.15/whatsnew/3.15.html , accessed 2026-12-23 [confidence: H]
- `concurrent.interpreters` (3.14+) gives isolated interpreters but no threads by itself; not all PyPI packages support it; docs warn against security-sensitive use — https://docs.python.org/3.15/library/concurrent.interpreters.html , accessed 2026-12-23 [confidence: H]

| Package | Python (classifiers) | Free-threaded evidence |
|---|---|---|
| Django 6.1.4 | 3.12–3.15 | CI runs it; no support statement; performance ticket #36983 open |
| pandas 3.1.2 | 3.11–3.15 | cp314t and cp315t wheels |
| NumPy 2.5.5 | 3.12–3.15 | cp314t/cp315t wheels; docs still say "experimental" |
| PySpark 4.3.0 | 3.11–3.14 | sdist only; scheduled 3.14t builds since 4.2.0; no claim |
| Kedro 1.9.0 | 3.11–3.15 | pure Python; no statement found |
| psycopg-binary 3.3.11, orjson 3.13.0 | to 3.15 | no free-threaded wheels |
| PyArrow 27.0.0 | 3.11–3.15 | free-threaded wheels; Beta classifier |
| Celery 5.7.0 | 3.10–3.14 | no classifier |

Sources [H]: PyPI:<name> (wheel tags, classifiers); https://code.djangoproject.com/ticket/36983 ; https://numpy.org/doc/stable/reference/thread_safety.html ; https://issues.apache.org/jira/browse/SPARK-54828

## Q7 Reproducible per-job environments

- pixi 0.87.0 (2026-12-14) writes lock format v7 (since 0.68.0, 2026-05-07); 0.87.0 fixed an unintended v7 format break — GH:prefix-dev/pixi `CHANGELOG.md`, accessed 2026-12-23 [confidence: H]
- pixi-build still needs the `preview` flag — GH:prefix-dev/pixi `docs/build/getting_started.md`, accessed 2026-12-23 [confidence: H]
- `pixi exec` runs a command in a temporary environment; `pixi run --script` runs PEP 723 scripts with conda and PyPI dependencies, writing no lock unless one is requested or present — GH:prefix-dev/pixi `docs/python/scripts.md`, `docs/reference/cli/pixi/exec.md`, accessed 2026-12-23 [confidence: M]
- pixi-pack 0.7.12 (2026-11-03) packs a lockfile into an archive (conda plus PyPI wheels, v7 support, self-extracting option, offline unpack), unpacked on the same platform — GH:Quantco/pixi-pack , accessed 2026-12-23 [confidence: H]
- uv 0.14.0 (2026-12-17) keeps its versioned `uv.lock`; `uv lock --script` writes an adjacent lock for inline-metadata scripts; `exclude-newer` bounds resolution — https://docs.astral.sh/uv/guides/scripts/ , accessed 2026-12-23 [confidence: H]
- uv exports `pylock.toml` and CycloneDX 1.5, compiles to `pylock.toml`, syncs from it, and has `uv audit` — https://docs.astral.sh/uv/reference/cli/ , GH:astral-sh/uv `crates/uv-cli/src/lib.rs`, accessed 2026-12-23 [confidence: H]
- PEP 751 is Final (2025-03-31); pip 26.1 added experimental `-r pylock.toml`, 26.3 added extras and groups — https://peps.python.org/pep-0751/ , https://github.com/pypa/pip/blob/main/NEWS.rst , accessed 2026-12-23 [confidence: H]
- conda-lock 4.1.0 (2026-11-10, Python ≥3.11); its `conda-lock.yml` format is standardised as Accepted CEP 37 — GH:conda/conda-lock , GH:conda/ceps `cep-0037.md`, accessed 2026-12-23 [confidence: H]
- conda's `conda-lockfiles` 0.2.2 plugin reads `conda-lock-v1` and `rattler-lock-v6`; pixi v7 support is open (issues #143, #178) — GH:conda/conda-lockfiles , accessed 2026-12-23 [confidence: H]

| Pipeline tool | Per-run environment |
|---|---|
| Airflow `PythonVirtualenvOperator` | Fresh venv per task; optional cache; no lock described |
| Airflow `ExternalPythonOperator` | Pre-built interpreter |
| Metaflow `@pypi`/`@conda` | Per step; dependencies snapshotted to object store |
| Ray `runtime_env` | Per job/task: pip venv, conda, `uv run`; experimental `image_uri` container; pixi not mentioned |
| Dagster | Process, container or K8s Job per run; Pipes runs external code as subprocess |
| Prefect | Work pool: process, Docker, Kubernetes, serverless |

Sources [M]: https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/operators/python.html ; https://docs.metaflow.org/scaling/dependencies/libraries ; https://docs.ray.io/en/latest/ray-core/handling-dependencies.html ; https://dagster.io/docs/guides/build/external-pipelines ; https://www.prefect.io/docs/v3/concepts/work-pools

## Q8 Front end and admin

- Survey CSS use: Bootstrap 45%, Tailwind 39%; 45% name the admin among components that matter most — https://lp.jetbrains.com/django-developer-survey-2026/ , accessed 2026-12-23 [confidence: M]

| Item | Latest | Note |
|---|---|---|
| Tailwind CSS | 4.3.5 (2026-11-06) | `django-tailwind-cli` 4.12.0 (2026-12-22) |
| Bootstrap | 5.3.9 (2026-11-11) | 6.0.0-alpha.2 out |
| django-vite | 3.2.0 (2026-09-14) | Classifiers stop at Django 4.2 |
| django-cotton | 2.10.0 (2026-12-07) | |
| django-components | 1.0.0 (2026-11-18) | Django 5.2–6.1 |
| django-unfold | 0.113.0 (2026-12-21) | Python ≥3.13; 51 releases/12m |
| Jazzmin | 4.4.0 (2026-12-15) | 4.0 (2026-12-06) rebuilt on AdminLTE 4, Bootstrap 5.3 |
| Wagtail | 8.1.1 (2026-12-07) | 7.4.x also patched |

Sources [H]: PyPI:<name>; https://registry.npmjs.org/tailwindcss ; https://getbootstrap.com/docs/versions/ ; https://github.com/farridav/django-jazzmin/releases

## Q9 Observability and supply chain

- OpenTelemetry Python (1.46.2, 2026-12-17): traces and metrics stable, logs still in development — https://opentelemetry.io/docs/languages/python/ , accessed 2026-12-23 [confidence: H]
- Django, Celery, ASGI, psycopg, Redis, logging and structlog instrumentations are 0.67b2 (beta); the contrib listing has none for RQ, Dramatiq, Huey or Procrastinate — GH:open-telemetry/opentelemetry-python-contrib , accessed 2026-12-23 [confidence: H]
- Temporal has an `opentelemetry` extra and the Hatchet SDK ships an instrumentor — GH:temporalio/sdk-python , GH:hatchet-dev/hatchet , accessed 2026-12-23 [confidence: H]
- Logging: structlog 26.1.0 (2026-06-06), django-structlog 12.0.0 (2026-12-15), loguru 0.8.0 (2026-11-11, first release since December 2024) — PyPI, accessed 2026-12-23 [confidence: H]
- PEP 770 is Final: wheels carry SBOMs in `.dist-info/sboms` — https://peps.python.org/pep-0770/ , accessed 2026-12-23 [confidence: H]
- SBOM tools: CycloneDX spec 1.7.2; `cyclonedx-bom` 9.0.2 (2026-12-01); third-party `pixi-sbom` 1.15.0 reads pixi, uv and other locks — GH:CycloneDX/specification , PyPI, GH:aesir-oss/pixi-sbom , accessed 2026-12-23 [confidence: M]
- PyPI accepts PEP 740 publish and SLSA provenance attestations from GitHub, GitLab and Google Cloud publishers — https://docs.pypi.org/attestations/ , accessed 2026-12-23 [confidence: H]
- conda CEP 49 (PURLs) and CEP 50 (Sigstore attestation distribution) are Accepted; CEP 50 cites a prefix.dev preview implementation — GH:conda/ceps , accessed 2026-12-23 [confidence: H]

## Contradictions between sources

- Celery 5.7.0: README says Python 3.11+; PyPI metadata says ≥3.10 with a 3.10 classifier.
- DRF: README at tag 3.18.3 says 3.10+; on the main branch 3.11+ (unreleased).
- django-components: PyPI has 1.0.0; the GitHub releases list I read stops at 0.152.0.
- Free-threaded overhead: 3.14 "What's New" says about 5–10%; 3.15 HOWTO says about 1–8%.
- pixi writes lock format 7; conda's lockfile plugin reads format 6.

## Open questions

- Will 6.2 add task retry, timeout or cancel before the 2027-01-19 freeze?
- Will Django ever declare free-threaded support?
- Has the Prefect–Dagster deal closed? A secondary source saw no closing notice by 2026-11-06.
- Kedro's and PySpark's runtime behaviour under free-threading is untested here.
- Hatchet's liveness mechanism was not established.

## Could not verify

- No claim above is knowingly from memory.
- Refused (HTTP 403), not retried: the JetBrains blog post and the Business Wire release. Survey figures come from the JetBrains results page instead.
- Long pages (6.0/3.14/3.15 release notes, pixi changelog, DRF notes) were partly read.
- Behaviour claims marked M were read through a summarising fetcher and not tested by running code.
