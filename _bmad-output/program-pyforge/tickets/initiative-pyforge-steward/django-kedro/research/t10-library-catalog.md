# T10 library catalog and skill estate — digest

Root `R` = the root of this repository.
`C`=`R/docs/reference/library-llms-full.md`; `T`=`R/pixi.toml`; `K`=`R/pixi.lock`; `E`=`R/docs/reference/bmad-estate-llms-full.md`; `S`=`R/.agents/skills`.
Env codes are pixi features that declare the package in `T`: LR local-recipes, PAP python-agent-platform, PDV platform-dev, PCT platform-ci-test, ST/MA/AT/HER/SC/GD/DOC/WARD = pyforge-steward/marshal/atlas/herald/scribe/guild/doctor/warden, MH mcp-host, VDB vuln-db, OBJ platform-object-storage, SCPG scribe-pg, PY python, TK testing-kit, OFE openfeature-file-eval. (t)=transitive only, per `K` linux-64. Floors are the catalog's; drift in Q6. Last column = line in `C`.

## Q1 Catalog entries by need

### A Web host and UI
|package|floor|env|gives|C|
|--|--|--|--|--|
|django|5.2 LTS|LR,PAP,MH,PCT,ST,TK|web framework|787,802|
|wagtail|>=8.1|LR,PAP,PCT|Django CMS|794|
|django-lasuite|>=1.4.0|LR|La Suite Django library|795|
|channels, daphne|4.x|PDV,PCT,ST,LR (daphne HER)|WebSockets, ASGI server|788|
|asgiref, channels_redis|>=3.12.1; 4.x|PDV,PCT,ST|ASGI adapter; cross-worker layer|790|
|sse-starlette|>=4.0.1|PCT; PAP(t)|Server-Sent Events|1030|
|django-crispy-forms, crispy-bootstrap5|>=2.7; >=2026.9|PAP,PCT|forms; Bootstrap 5 pack|981,973|
|django-compressor, rcssmin, rjsmin, django-appconf|>=4.7.0; >=1.2.2; >=1.2.5; >=1.2.0|PAP,PCT|compress JS/CSS|978,980,1026-1027|
|jinja2|>=3.1.6|LR,SITE|template engine|348|
|plotly|>=7.2.0|LR|web charts|474|
|bokeh, bokeh-django|>=3.10.2; >=0.2.1|LR|interactive plots, inside Django|475,797|
|panel, panel-graphic-walker, vizro|>=1.11.2; >=0.6.5; >=1.0.1|LR|dashboards, drag-drop exploration|477-481|
|matplotlib-base|>=3.11.2|LR|static plots|473|
|kedro-viz|>=12.6.0|LR,AT|pipeline visualisation|445|
|graphviz, python-graphviz, graphviz2drawio|>=14.1.2; >=0.21; >=1.2.0|LR|DAG layout/SVG, draw.io export|486-490|
|nodejs, pnpm, yarn|24.22.3; >=12.30.0; >=4.19.0|node,PY,LR|JS runtime, package managers|155,150,937|
|djlint|>=1.54.9|PCT|Django HTML linter|992|

### B HTTP API
|package|floor|env|gives|C|
|--|--|--|--|--|
|fastapi|>=0.141.1|PAP,PCT,HER; LR(t)|ASGI integration seam|806|
|django-mcp-server|>=0.5.7|LR|MCP from Django|712|
|jsonschema|>=4.26.0|LR,ST,MA,GD,WARD,DOC|JSON Schema validation|183|
|python-multipart|>=0.0.37|PCT|multipart parser|1022|
|httpx, requests, gql|>=0.28.1; >=2.34.2; >=4.0.0|LR (httpx PAP,PCT,AT)|HTTP, GraphQL clients|869-876|
|httpx2|>=2.18.1|HER,PCT|httpx 2.x line|871|
|pytest-django|>=4.14.0|PCT|Django test plugin|1018|

`pydantic`: note only, no entry (`C:126-130`).

### C Identity and access
|package|floor|env|gives|C|
|--|--|--|--|--|
|django-allauth|>=65.23.2|PAP,PCT|accounts/social/MFA (OIDC not named)|976|
|fido2, qrcode|>=2.2.1; >=8.3.1|PAP,PCT|WebAuthn, MFA QR|994,1025|
|argon2-cffi|>=25.1.0|PCT; PAP(t)|password hashing|970|
|pyjwt, cryptography|>=2.15.0; >=51.0.1|MH,PCT,TK (pyjwt ST)|JWT, crypto primitives|1017,975|
|django-ipware, python-ipware|>=8.0.0; >=4.1.1|PAP,PCT|client IP|985,1021|
|structlog, django-structlog|>=26.1.0; >=12.0.0|LR,PCT; PAP,PCT|structured logging|416,988|
|azure-identity, msgraph-sdk|>=1.27.1; >=1.48.0|LR|Entra credentials, Graph|850-852|
|go-sops, age|>=3.13.3; >=1.3.2|LR|secret encryption|332-334|
|truststore|>=0.10.5|PY|OS trust store TLS|160|

### D Background work
|package|floor|env|gives|C|
|--|--|--|--|--|
|django-celery-beat|>=2.9.0|PAP,PCT|periodic Celery tasks in DB|979|
|redis-py, hiredis|>=8.2.1; >=3.4.2|PAP,PCT (redis-py ST)|broker/cache client|817,996|
|redis-server|>=8.10.3|PDV|local server, Celery broker|835|
|python-crontab, cron-descriptor, django-timezone-field|>=3.4.0; >=2.3.21; >=7.2.2|PAP (crontab SC)|schedule support|1020,974,990|
|apscheduler|>=3.11.3|SC|in-process scheduler; no reboot persistence|463|
|dagster, dagster-webserver, dagster-pipes|>=1.13.28|LR|schedules, sensors, UI, external processes|434-437|
|opentelemetry-instrumentation-celery|>=0.66|PAP,PCT|task tracing|1009|
|psutil, watchdog|>=7.2.2; >=6.0.0|MA,LR; LR,GD,PCT|process inspection, file events|185,461|
|tmux|>=3.8|MA,GD,LR|session multiplexer (bmad-loop)|770|

Live transport: see A. `celery` (`T:441`, >=5.7.0, PCT; PAP(t)) has **no catalog entry**.

### E Run isolation and environments
|package|floor|env|gives|C|
|--|--|--|--|--|
|pixi|>=0.85.0|PY,LR|environment manager|140|
|uv, pip|>=0.13.9; >=26.3|ST,MA,GD,LR,HER,TK; LR|install, venv, lock-style compile|149-155|
|conda, conda-libmamba-solver, conda-index|>=26.5.0; >=24.9.0; >=0.3.0|BUILD,LR|manager, solver, local channel|147,220-222|
|py-rattler, py-rattler-build|>=0.22.0; >=0.81.0|LR,WARD|solve, fetch, build from Python|215-219|
|conda-lock, conda-pack, conda-pypi|>=4.0.2; >=0.9.2; >=26.12.0|LR|lockfiles; air-gap tarball; PyPI interop|254-258|
|pixi-pack, pixi-unpack|>=0.7.12|LR|offline env archive|273|
|pixi-install-to-prefix, pixi-to-conda-lock, pixi-inject, pixi-diff|>=0.1.8; >=0.4.3; >=0.1.3; >=0.1.10|LR|prefix install, convert, inject, diff|275-283|
|pixitainer|>=0.9.0|LR (linux-64)|containerize a workspace|289|
|nebi-cli|>=0.16|LR|local pixi workspace management|288|
|kubernetes-helm, kubernetes-client|>=4.3.3; >=1.38.0|PDV,ST (helm PCT)|helm, kubectl|838-839|

### F Kedro and orchestrators
|package|floor|env|gives|C|
|--|--|--|--|--|
|kedro|>=1.9.0|LR; AT via package >=1.5.0 (resolves 1.6.0)|pipeline framework, catalog, config|439|
|kedro-datasets|>=9.6.0|LR|data connectors|442|
|kedro-viz|>=12.6.0|LR,AT|visualiser|445|
|kedro-mcp|>=0.1.2|LR|Kedro MCP server|446|
|kedro-skills|>=0.3.0|LR,AT|agent guidance for Kedro projects|447|
|kedro-dagster|>=0.8.1|LR|Kedro-to-Dagster translator|444|
|dagster|>=1.13.28|LR|asset orchestrator|434|
|dbt-core, dbt-duckdb, dbt-postgres|>=1.12.8; >=1.12.0; >=1.11.0|LR|SQL transforms|379|
|boring-semantic-layer|>=0.2.0|LR,AT|semantic layer on Ibis|407|
|dbgpt, langflow|>=0.8.3; >=1.14.1|PAP (dbgpt LR)|AWEL workflows; flow builder|373,673|

### G Storage and validation
|package|floor|env|gives|C|
|--|--|--|--|--|
|psycopg|>=3.2|PAP,MH,PCT,SC|PostgreSQL driver, async|685|
|psycopg2|>=2.9.10|LR,PAP|DB-API driver|397,814|
|postgresql, libpq|>=17; >=17.11,<18|PAP,PDV,SCPG; MH,PCT,LR,SC|server, client library|824,828|
|pgvector|>=0.8.1|PDV,SCPG|vector extension|826|
|chromadb, langchain-chroma|>=1.5.9; >=1.2.0|PAP|vector store|677|
|sqlite-vec-python|>=0.1.9|GD|SQLite vectors|621|
|liquibase, liquibase-postgresql, pgjdbc|>=5.0.4; >=5.0.4,<42; >=42.7.15|PAP|DB changelogs (Django migrations: django)|999-1001|
|duckdb; duckdb-server|>=1.5.5; >=0.31.0|LR,PAP; AT linux-64|OLAP SQL; HTTP/Arrow face|377,385|
|pyarrow-all|>=24.0.0|LR (pyarrow VDB)|Arrow, Parquet|365|
|pandas, polars, numpy|>=3.1.2; >=2.2.0; >=2.5.5|LR|arrays, dataframes|361-363|
|ibis-framework + duckdb/polars/sqlite/postgres/mssql/oracle backends|>=12|LR|portable dataframe API|402-404|
|getdaft, dask-core|>=0.6.13; >=2026.11.0|LR|distributed/parallel frames|368-370|
|sqlglot, sqlfluff|>=30.41.0; >=4.6.1|LR|SQL transpile, lint|394-396|
|minio; boto3|>=7.2.20; >=1.45.3|LR; PAP,PCT,HER|S3 clients|853,856|
|silo, garage, seaweedfs|>=2026.9.16; >=2.5.0; >=4.58|OBJ (silo PDV)|local S3 servers|860-865|
|moto|>=5.2.7|LR|AWS mocks|855|
|pandera, great-expectations|>=0.32.1; >=1.25.0|LR|dataframe schemas, contracts|453-455|
|django-redis, cachebox|>=7.0.0; >=5.2.3|PAP,PCT|cache backends|987,972|
|tablib|>=3.10.0|LR|tabular import/export|412|

### H Git and templates
|package|floor|env|gives|C|
|--|--|--|--|--|
|copier|>=9.19.1|MA|scaffolding with update|341|
|cookiecutter, cruft|>=2.7.1; >=2.16.0|LR|templates, upstream sync|344-346|
|jinja2-ospath, yo|>=0.3.0; >=8.1.0|LR|path filters, Yeoman|349-351|
|gitpython|>=3.2.1|PY|programmatic git|158|
|gh|>=2.108.0|PY|GitHub CLI and API|156|
|git|>=2.56.1|MA,host-tools|git binary|772|
|git-pkgs|>=0.22.0|AT linux-64|dependency history|323|
|pre-commit|>=4.7.0|PCT,GD|hook runner|1014|

### I Agent access
|package|floor|env|gives|C|
|--|--|--|--|--|
|mcp, mcp-types|>=2.2.0; >=2.4.0|MH,PCT,MA,LR,AT,DOC|official client/server SDK|701,1002|
|fastmcp, fastmcp-slim|>=4.2.10|LR|MCP server framework|706-709|
|django-mcp-server, kedro-mcp, vizro-mcp|>=0.5.7; >=0.1.2; >=0.1.5|LR|domain MCP servers|712-713|
|langchain-mcp-adapters|>=0.3.1|LR|MCP/LangChain bridge|710|
|a2a-sdk, fasta2a|>=1.1.2; >=2.1.1|LR|A2A SDK, server|716-718|
|claude-agent-acp|>=0.118.1|LR|ACP bridge|719|
|pydantic-ai, agno|>=2.83.0; >=2.6.22|LR|agent frameworks|665-667|
|langflow, dbgpt, dbgpt-serve|>=1.14.1; >=0.8.3|PAP|agentic engines|673,695|
|anthropic, google-genai, github-copilot-sdk, langchain-anthropic, lumen-ai-anthropic|>=0.76.0; >=3.12.0; >=1.0.35; >=1.3.1; >=1.4.1|LR|LLM clients|655-661|
|openai|>=2.14.0|GD|headroom proxy extra|619|
|llama.cpp, ollama, ollama-python, mlx-lm|>=12767; >=0.40.22; >=0.6.5; >=0.32.2|LR|local inference|593-601|
|transformers, sentence-transformers, rank-bm25|>=5.17.0; >=6.3.0; >=0.2.2|LR|models, embeddings, ranking|580,586,571|
|cocoindex, graphifyy, codegraph|>=1.0.20; >=0.9.51; >=1.6.7|LR (SC, GD)|indexing, knowledge graphs|605-609|

### J Evidence, lineage, supply chain
|package|floor|env|gives|C|
|--|--|--|--|--|
|openlineage-python|>=1.56.0|LR|lineage events|457|
|opentelemetry-api, -sdk|>=1.44.0|LR,PCT|traces, metrics, logs|459|
|OTLP HTTP exporter; instrumentation django/asgi/wsgi/celery/psycopg/redis|>=1.45.2; >=0.66|PCT (PAP: django,wsgi,celery)|export, auto-instrumentation|1007-1013|
|prometheus_client|>=0.27.0|PCT,DOC|metrics|1015|
|cyclonedx-bom, cyclonedx-python-lib|>=9.0.2; >=11.12.0|VDB|SBOM CLI and model|951-953|
|osv-scanner, pip-audit|>=2.8.0; >=2.10.1|LR|vulnerability scanning|316,309|
|appthreat-vulnerability-db, apsw|>=6.7.0; >=3.54.1.0|VDB (appthreat LR)|CVE database|328,950|
|bandit; opengrep|>=1.9.4; >=1.30.2,<1.31|LR; WARD linux-64|SAST|311,318|
|deptry|>=0.25.1|LR|dependency hygiene|313|
|license-expression, packageurl-python|>=30.4.4; >=0.17.6|LR,WARD|SPDX, purl|188-190|
|conda-forge-metadata|>=2026.12.4|VDB,mason|artifact metadata|955|

### K Feature flags
|package|floor|env|gives|C|
|--|--|--|--|--|
|openfeature-sdk, -flagd-api, -flagd-core, -provider-flagd|>=0.10.0; >=1.0.0; >=2.0.0; >=0.6.1|PAP,PCT,OFE|SDK and flagd provider|1003-1006|

### L Testing and quality
|package|floor|env|gives|C|
|--|--|--|--|--|
|pytest, pytest-mock, -cov, -xdist, -split, -sugar|>=9.2.0; >=3.17.0; >=7.1.0; >=3.9.0; >=0.11.0; >=1.1.1|LR, station features, PCT|runner, plugins|910-915,1019|
|pytest-django, factory_boy, django_coverage_plugin|>=4.14.0; >=3.3.3; >=3.2.2|PCT|Django tests, fixtures, template coverage|1018,993,991|
|playwright, chromium, headless-shell, ffmpeg, playwright-python|<1.65; <157; >=1.62.0|PCT,GD,AT,HER,LR|browser testing|920-928|
|ruff, pyright, mypy, pyrefly, django-stubs|>=0.17.8; >=1.1.414; >=2.5.0; >=1.5.3; >=6.1.3|LR (ruff,mypy PCT,GD; stubs PCT)|lint, type check|895-907,989|
|yamllint, taplo, nbqa, shellcheck|>=1.38.0; >=0.10.0; >=1.10.0; >=0.10.0|LR|linters|897-901|
|bmad-eval-quality|>=10.3.0|LR,GD,ST|behavioral evaluation contracts|744|

`coverage` (`T:478`) and `import-linter` (`T:481`) have no entries (import-linter named at `C:108`).

### M Documentation
|package|floor|env|gives|C|
|--|--|--|--|--|
|sphinx, sphinx-autobuild|>=9.2.0; >=2025.8.25|PCT|docs generator|1028-1029|
|marp-cli, pptxgenjs, pptxgenjs-plus, python-pptx|>=4.2.3; >=4.0.1; >=4.4.2; >=1.0.2|LR (GD,HER)|slides|531,539-541,558|
|d2, mermaid-py|>=0.7.1; >=0.9.0|LR|diagrams as code|559-560|
|pandoc, markitdown, mammoth, python-docx, openpyxl, office2pdf, markdown|>=3.15; >=0.1.8; >=1.13.1; >=1.2.0; >=3.1.5; >=0.12.0; >=3.11|LR|convert, generate documents|504-537|

### N Deployment
|package|floor|env|gives|C|
|--|--|--|--|--|
|gunicorn, uvicorn, uvicorn-worker, uvloop, httptools|>=27.0.1; >=0.58.0; >=0.4.0; >=0.24.0; >=0.9.0|PCT (uvicorn MH; worker PAP)|WSGI/ASGI serving|995,997,1032-1034|
|whitenoise|>=6.12.0|PAP,PCT|static files|1038|
|django-health-check|>=4.10.0|PAP,PCT|liveness/readiness|809|
|django-environ|>=0.14.0|PAP,MH,PCT|env settings|983|
|nebari-infrastructure-core|>=0.20.0|ST|cluster CLI|879|
|watchfiles, werkzeug|>=1.3.0; >=3.1.9|PCT|dev reload, debug|1036-1037|

Also E: helm, kubectl, pixitainer.

## Q2 Gaps
"Absent" = no catalog entry and not found by name in `K`. The words OpenAPI, OIDC, OpenID, cancel, admin, accessibility and rate limit appear nowhere in `C`.

|need|not in the catalog|
|--|--|
|A|No admin entry. No template-component library, htmx binding, CSS framework beyond the Bootstrap pack, JS bundler, browser graph-view library, accessibility checker: absent. `streamlit`, `chainlit`, `pygwalker`, `perspective` excluded (`C:1046-1047`).|
|B|No pydantic, DRF, django-ninja or OpenAPI-tooling entry (DRF, django-ninja arrive (t) via wagtail). No schema-driven API tester: absent.|
|C|No OIDC entry (`authlib` (t)); no object-level permission library, audit-log library, service-token app: absent; no identity provider. Rate limiting: no entry (`slowapi` only mentioned `C:675-676`; `limits` (t)).|
|D|No `celery` entry; no `websockets` entry; no durable workflow engine, Celery monitor, or broker besides Redis; no entry describes job cancellation.|
|E|No sandbox tool (bubblewrap, nsjail, firejail absent); no container engine or SDK entry (`apptainer` (t) via pixitainer; `docker-py` (t) via `dbgpt-sandbox`).|
|F|No Kedro translator besides Dagster; no Airflow, Prefect, Argo, Flyte, Kubeflow; no experiment tracker. `kedro-telemetry` resolves (t), uncatalogued.|
|G|No django-storages; no SQLAlchemy/Alembic entry (both (t)).|
|H|No Git-host API client entry (`pygithub` (t) via conda-smithy; no python-gitlab).|
|I|No guardrails library; no LLM trace/eval platform entry (`opik` (t)); `crewai` not available (`C:1050`).|
|J|No signing/attestation, secret scanner, image SBOM/image scanner, OTel collector or backend; `cdxgen` excluded (`C:1055`).|
|K|No flagd daemon, no Django flag-admin app.|
|L|No property-based, BDD, load, mutation, testcontainers, accessibility or schema-fuzz tool: absent.|
|M|No docs-site generator besides Sphinx. Repo `R/docs-site/package.json` uses Astro/Starlight via npm, uncatalogued.|
|N|No image build engine, reverse proxy, compose or kind entry.|

`ffmpeg` not available (`C:1070`).

## Q3 Constraints
- Python `3.14.10.*`, one declaration for all envs: `C:71-74,116-119`; `T:40-41`.
- Node `24.22.3.*`, never 25, 26 held: `T:43-51`; marp-cli needs 24 line `C:155`.
- Django `>=5.2.17,<6` (LTS): `C:123`; `T:204`. Wagtail 8.x is newest under that cap: `C:123-124`.
- channels/daphne 4.x: `C:124-125`; `T:338-339`.
- PostgreSQL 17; `libpq <18`. Driver caps at last libpq-17 builds: psycopg 3.2.10, psycopg2 2.9.10, pgvector 0.8.1: `C:828-834`. Never raise to 18: `R/AGENTS.md:32`. `matplotlib-base` only, because the metapackage pulls libpq 18: `C:473`.
- PAP and PDV cap `pandas <3` (lfx) and `mcp <2` (langflow), so they sit in solve-group `platform`, apart from `estate`: `T:1288`. Resolved: PDV pandas 2.3.3, mcp 1.30.0; LR 3.1.2, 2.4.0 (`K`).
- fastmcp 4.x runs on mcp 2.x (`C:706-708`), which conflicts with that `mcp <2`.
- Kedro not fully 3.14-compatible; warning suppressed: `C:439-441`; `T:1327`.
- numpy `>=2.5.5` (2.x API): `C:361`. pydantic v2, unpinned at root: `C:126-130`; atlas package `>=2.13.4` (`R/src/shared/packages/pyforge-atlas/pixi.toml:59`).
- redis-py `>=8.2.1`, "do not relax": `C:817-819`.
- `bmad-method <8`: `C:163`. `opengrep <1.31`: `C:318`. `playwright <1.65`, chromium `<157`: `C:920-922`. `liquibase-postgresql <42`: `C:1000`. click `<=8.4.1` via crm: `C:230-237`. flagd provider 0.5.2 is protobuf 7, which langflow >=1.12.3 needs: `C:1005`.
- Station package caps: `osv-scanner <2.5`, `deptry <0.26` (`R/src/shared/packages/pyforge-warden/pixi.toml:44-45`); `tomlkit <1`, `copier <10`, `bmad-loop <0.14` (`R/src/shared/packages/pyforge-marshal/pixi.toml:33,43,49`).
- Channels conda-forge + SelfExplainML (`T:19`), strict priority (`T:195`). Platforms linux-64, win-64, osx-arm64 >=14.5 (`C:39`); PAP/PDV omit win-64 (`T:198,331`); no win-64 redis-server (`C:836`); linux-64 only: duckdb-server, pixitainer, opengrep, git-pkgs (`C:385,289,318,323`).
- No PyPI headroom entry (`C:616`); PCT is conda-only (`C:969`).

Import gotchas (§17, `C:1078-1112`): gitpython→`git` 1078; python-build→`build` 1079; ibis-framework→`ibis` 1087; getdaft→`daft` 1085; dask-core→`dask` 1086; ollama-python→`ollama` 1089; playwright-python→`playwright` 1090; appthreat→`vdb` 1091; sentence-transformers 1092; rank-bm25→`rank_bm25` 1093; mermaid-py→`mermaid` 1094; google-genai→`google.genai` 1095; a2a-sdk→`a2a` 1098; openlineage-python→`openlineage.client` 1099; mlx-lm→`mlx_lm` 1100; go-sops→`sops` 1101; marp-cli→`marp` 1102; cyclonedx-bom→`cyclonedx-py` 1103; redis-py→`redis` 1109; python-graphviz→`graphviz` 1110; factory_boy→`factory` 1111; duckdb-server→`pkg` 1112; llama.cpp, nebi-cli, ruamel.yaml, python-docx/pptx 1106-1108,1084; msgraph-sdk→`msgraph` 1097. Elsewhere: packageurl-python→`packageurl` 188-189; license-expression→`license_expression` 190-191; sqlite-vec-python→`sqlite_vec` 623.

## Q4 Coverage by environment
Set: a fixed list of 119 catalogued names for A, B, C, D, G, N (`need-*.txt` in this folder; close to, not exactly, the Q1 rows). Counted presence in `K` linux-64, transitive included.

|env|A/28|B/8|C/15|D/16|G/39|N/13|total|declared in `T`|
|--|--|--|--|--|--|--|--|--|
|local-recipes|21|8|9|8|26|5|**77**|63|
|platform-dev|10|6|13|11|19|11|70|46|
|python-agent-platform|8|6|13|9|17|9|62|38|
|platform-ci-test|12|6|12|10|5|10|55|45|
|pyforge-foundry-full|11|7|5|11|12|7|53|not counted|

`local-recipes` holds the most (65%). It lacks:
- A: crispy forms/bootstrap, compressor, minifiers, appconf, djlint
- C: allauth, fido2, qrcode, ipware pair, django-structlog
- D: celery-beat, crontab, cron-descriptor, timezone-field, redis client/server, hiredis, channels_redis
- G: postgresql, pgvector, liquibase trio, duckdb-server, chromadb pair, silo/garage/seaweedfs, django-redis, cachebox
- N: gunicorn, uvicorn-worker, whitenoise, health-check, helm, kubectl, nebari, environ

local-recipes plus platform-dev cover 114; both miss djlint, duckdb-server, garage, seaweedfs, nebari. They cannot solve together (`T:1288`). PAP/PDV carry no Kedro. Django 5.2.17 resolves beside Kedro 1.9.0 in LR and Kedro 1.6.0 in foundry-full (`K`).

## Q5 Skills by phase
Owner: core/method/tea/toolsmith/creative/founder = BMAD module; estate = untracked in lock; skf = Skill Forge; labs/utility/loop = locked source.

|phase|skill|does|owner|E|
|--|--|--|--|--|
|research|bmad-agent-analyst|Mary: market, competitor research, briefs|method|97|
|research|bmad-deep-recon; bmad-distill|cited investigation; condense sources|core|73-74|
|research|skf-analyze-source; skf-verify-stack|mine repo for skills; stack feasibility|skf|165,180|
|research|source-driven-development|ground code in official docs|estate|228|
|ideation|bmad-brainstorming; bmad-forge-idea; bmad-party-mode; bmad-advanced-elicitation|ideate; stress-test; multi-persona; refine|core|70-77|
|ideation|bmad-creative-agent-director|Clio: design thinking, TRIZ, storytelling, titles and hooks|creative|85|
|ideation|idea-refine|diverge, converge, sharpen|estate|209|
|ideation|bmad-founder-agent-advisor|Nadia: positioning, pricing, launch|founder|91|
|requirements|bmad-agent-pm|John: PRD, SRS, pitch, launch|method|100|
|requirements|bmad-agent-po|Sofia: initiative, epics, stories|method|101|
|requirements|bmad-facilitate|coached document engine|core|75|
|requirements|spec-driven-development; planning-and-task-breakdown|specify-plan-tasks; decompose|estate|229,217|
|UX|bmad-agent-ux-designer|Sally: DESIGN.md/EXPERIENCE.md, identity|method|102|
|architecture|bmad-agent-architect|Winston: spine, enterprise, epic design|method|98|
|architecture|api-and-interface-design; documentation-and-adrs|interfaces; decision records|estate|186,206|
|architecture|skf-refine-architecture|refine architecture against skills|skf|175|
|implementation|bmad-agent-dev|Amelia: build, debug, test|method|99|
|implementation|incremental-implementation; test-driven-development; debugging-and-error-recovery; code-simplification; deprecation-and-migration; git-workflow-and-versioning; context-engineering|as named|estate|201-210,230|
|implementation|bmad-project-context|AGENTS.md setup|method|104|
|implementation|bmad-loop-setup/-resolve/-sweep|orchestrator setup, escalations, deferred work|loop|133-135|
|implementation|mcp-builder|build MCP servers|labs|156|
|implementation|skf-create-skill, skf-quick-skill, skf-create-stack-skill|skills for chosen libraries|skf|169-174|
|front end|frontend-ui-engineering; browser-testing-with-devtools|UI and accessibility standards; live inspection|estate|207,197|
|security|security-and-hardening|OWASP-oriented rules|estate|226|
|testing|bmad-tea, -test-design, -framework, -automate, -trace, -test-review, -evaluate|strategy, setup, ATDD, traceability, review, evals|tea|112-120|
|performance|bmad-tea-nfr|NFR evidence audit|tea|116|
|performance|performance-optimization|measure-first workflow|estate|216|
|review|bmad-code-review; bmad-walkthrough|defect review; guided human review|method|103,106|
|review|bmad-review|adversarial, edge-case, prose lenses|core|78|
|review|bmad-os-review-pr; bmad-os-findings-triage|PR review; triage|utility|146-148|
|review|code-review-and-quality|five-axis review|estate|200|
|CI/release|ci-cd-and-automation; shipping-and-launch|quality pipelines; rollout checklist|estate|199,227|
|CI/release|release-please|versioning, changelog, publish|labs|158|
|CI/release|bmad-os-changelog; -changelog-social; -gh-triage|changelog, announcements, issues|utility|142-147|
|documentation|bmad-os-diataxis; bmad-os-docs-audit|Diataxis docs; audit|utility, estate|144,195|
|documentation|bmad-shard-pro|agent-navigable docs|core|79|
|documentation|slides-generator|React/Tailwind slides|labs|159|
|packaging|conda-forge-expert; mason-package; mason-environment|recipes; wheel/conda builds; lockfiles|estate|202,212,215|
|packaging|skf-export-skill|publish agent skill|skf|172|
|dependency gate|pyforge-warden|hygiene and vulnerability gate|estate|225|
|operations|bmad-retrospective|improve environment from work|method|105|
|operations|bmad-os-root-cause-analysis|bug RCA|utility|149|

PRD, architecture, API, UX, security-review, production-readiness templates: `S/bmod-method/doc-templates/`; PM uses nine via facilitate (`S/bmad-agent-pm/help/pm.md`).

**CIS:** the ten `bmad-cis-*` skills are not installed: none under `S`, `.claude/skills`, or other harness folders, though `R/_bmad/config.yaml:1-14` records them as provisioned. Sources sit in `R/.pixi/envs/local-recipes/share/bmad-creative-intelligence-suite/skills/`. Catalog lists the package (`C:740`); estate marks it deprecated (`E:292`) yet routes its skills (`E:327`).

## Q6 Drift (catalog floor → `T`)
- duckdb >=1.5.5 (`C:377`) → LR 2.0.1 `T:2484`; PAP 1.5.6 `T:241`
- pandera 0.32.1 → 0.37.0 `T:2483`
- fastapi 0.141.1 → 0.168.3 `T:205,448`
- playwright-python 1.62.0 → 1.66.1 `T:2546`
- a2a-sdk 1.1.2 → 1.4.1 `T:2593`
- mcp 2.2.0 → 2.4.0 `T:2610`
- openai 2.14.0 → 3.74.1 `T:984`
- appthreat 6.7.0 → 7.0.9 `T:2375`
- cyclonedx-python-lib 11.12.0 → 11.14.0 `T:2281`
- openfeature-sdk 0.10.0 → 0.11.0 `T:252`
- opentelemetry-api/sdk 1.44.0 → LR 1.46.2 `T:2648-2649`; PCT 1.45.2 `T:498`
- instrumentation 0.66 → 0.66b2 `T:501`; PAP 0.67b1 `T:293-295`
- psycopg 3.2 → 3.2.10 `T:234`
- postgresql 17 → 17.11,<18 `T:207`
- django 5.2 → 5.2.17 `T:204`
- httpx 0.28.1 → LR 0.29.0 `T:2650`
- rcssmin 1.2.2 → 1.3.0 `T:278`
- django-celery-beat 2.9.0 → PAP 2.8.1 `T:281`
- boto3 1.45.3 → PAP 1.43.117 `T:236` (`C:856` says 1.43.75)
- py-rattler 0.22.0 → WARD 0.28.1 `T:2820`
- cocoindex 1.0.20 → LR 1.3.1 `T:2446`; graphifyy 0.9.51 → 0.9.126 `T:2447`
- Patch-level: markdown 3.11.4 `T:2528`, packaging 26.4 `T:2578`, pip 26.3.1 `T:2380`, conda-lock 4.0.5 `T:2390`

## Contradictions
1. `dlt` "not available" (`C:1048`); declared `T:237`, resolved in PAP.
2. `litellm` "not added" (`C:1051`); resolves (t) in LR, PAP, GD (`K`).
3. `networkx` "excluded as direct dep", `oras-py` excluded (`C:1055`); `T:77` declares networkx; oras-py resolves (t) in LR.
4. pandas <3, pyarrow 21 (`C:120`) vs 3.1.2 and 24.0.0 (`C:361-365`, `K`).
5. structlog `<26`, sqlglot `<28.7.0` (`C:121-122`) vs `C:394,416`.
6. tomlkit "resolves to 0.13.2" (`C:415`); LR resolves 0.15.3.
7. Python 3.12 (`C:672,805,1142`) vs 3.14 (`C:71`).
8. slowapi from SelfExplainML, flexible priority (`C:109,675-676,818-819`); now conda-forge, strict (`T:188-195`, `K`).
9. asgiref/channels_redis "steward only" (`C:790`); also `T:340-341,527-528`.
10. headroom "guild only, not local-recipes" (`C:617`); `T:2445,2687`.
11. boring-semantic-layer "SelfExplainML" (`C:408`); resolves from conda-forge.
12. git-pkgs range `>=0.22.0, <0.22` is empty (`C:323`); `T:2968` `<0.23`.
13. kedro-skills "no floor" (`C:451`) vs `>=0.3.0` (`C:447`).
14. Env table (`C:84-112`) omits pyforge-guild, foundry-full, cfe, mcp-host, object-storage, scribe-pg, site, though `C:57-68` names foundry-full the laptop default.
15. copier `<10` (`C:108`) is the package cap only; `T:768` is uncapped.

## Open questions
- Does the service need one env holding Kedro, Django and the agent engines? Today the engines env is solved apart (`T:1288`) and holds no Kedro.
- Should CIS be provisioned, or does Clio (`E:85`) stand in?
- This session also offers plugin skills (design, product-management, engineering) outside the estate; not classified.

## Could not verify
- Nothing was run: no `llms-full-check`, solve or import. Why the detector passes over the Q6 drift is unknown.
- Lock checks are name matches on linux-64 in surveyed environments; "absent" lists are name lookups, so an equivalent under another name could be missed.
- win-64/osx-arm64 availability taken from the catalog only.
- Q6 compares floors parsed as `**name** (>=x`; entries written otherwise were checked by hand, not exhaustively.
