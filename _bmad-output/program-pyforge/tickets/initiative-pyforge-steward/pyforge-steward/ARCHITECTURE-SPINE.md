---
name: 'python-agent-platform (SPEC companion)'
type: architecture-spine
purpose: build-substrate
altitude: feature
scope: 'spec-python-agent-platform — the invariant set shared by the 12 stories of Epics 10-12 (10.1-12.3, incl. 10.5 added 2026-08-21) in pyforge-steward epics.md'
status: final
created: '2026-08-14'
binds: [CAP-1, CAP-2, CAP-3, CAP-4, CAP-5, CAP-6]
companion-of: ../../../../../../../archive/_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-python-agent-platform/SPEC.md
sources:
  - '../../../../../../../archive/_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-python-agent-platform/SPEC.md (the canonical contract, absorbed into spec-pyforge-steward and archived 2026-10-27; the three 2026-08-14 operator resolutions and the Docker+Podman constraint are read-only inputs here, not re-derived)'
  - '../../../epics.md §§ Epic 10-12 (the 11 consuming stories)'
  - '../../../../../../../archive/docs/dreams/python-agent-platform.md (owner Dream, archived 2026-10-26; Realization log carries the decision trail)'
---
> **Qualified `pap:` 2026-09-08.** These ids are now written `pap:AD-n`, matching how every
> cross-Spec citation already spells them — this document's own line below demanded exactly
> that ("Unifying Strategy must not treat these as canopy AD-1.."). It leaves the bare `AD-n`
> namespace inside pyforge-steward to the station spine alone, so a bare citation there is
> unambiguous. No citation changes meaning: `pap:AD-2` meant this document before and still does.
>
> **Carried 2026-10-27 (spec-one-chain-per-station:CHNSTN-CAP-11).** This spine moved from
> `spec-python-agent-platform/` into `spec-pyforge-steward/` when that absorbed Spec folder moved to
> `archive/`. `SPEC.md` below means that archived Spec
> (`archive/_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-python-agent-platform/SPEC.md`),
> not the station Spec beside this file, and `binds:` names that Spec's STEWRD-CAP-1..STEWRD-CAP-6.


# Architecture Spine — python-agent-platform (companion to SPEC.md)

This spine restates the SPEC's invariants as numbered ADs so every dev session across
Epics 10–12 binds to one stable set. Cross-Spec citations use **`pap:AD-1`..`pap:AD-17`**
(Unifying Strategy must not treat these as canopy:AD-1..). On any conflict, `SPEC.md` wins.

## Invariants & Rules

**pap:AD-1 — Infrastructure is exactly PostgreSQL + Redis + Kubernetes.** A component that
demands a fourth piece of infrastructure has failed its design review. pgvector rides inside
the same PostgreSQL instance (pap:AD-5) and Redis carries both cache and Celery-broker duty —
neither is a licence for a fourth piece.

**Re-affirmed, 2026-09-05.** Re-examined against the 2026-09-05 BaaS capability review (seed
Dream `foundry-baas-capability-gaps` § *Reopening pap:AD-1*, folded into
`docs/dreams/pyforge-unifying-strategy.md` the same day; record: `pyforge-steward`
`sprint-change-proposal-2026-09-05-ad-1-reopen.md`). This rule is design-review discipline — a
bound on operational surface — and has never rested on air-gap parity (that is pap:AD-13). Lane 1
media stays on a `ReadWriteMany` PVC (canopy:AD-13, storage-class prerequisite added the same
day). No exception granted. Exception procedure: canopy spine § *Conflict, not override —
parent pap:AD-1*.

**pap:AD-2 — The platform roots at `src/platform/` and never imports `pyforge.*`.** The
factory/platform boundary is an import rule, not a repo wall: `src/platform/` consumes the
factory's published conda packages only. A lint/test enforces the rule (story 10.1); a
`pyforge.*` import anywhere under `src/platform/` is a review-blocking finding.

**pap:AD-3 — The host is the accelerator shape, rendered — not hand-grown.** One
cookiecutter-django service with FastAPI integration: `env()`-split settings, health
endpoints wired to K8s liveness/readiness probes, mirror endpoints (conda/pypi/registry)
parameterized at render time, static assets vendored zero-CDN. Anything the render didn't
produce joins as a Django app, never as a second service.

**pap:AD-4 — One ASGI process; the dispatch order is fixed.** Django is the default handler;
`/api/v1/`, `/health`, and `/langflow/` forward to the mounted Langflow app; `/api/dbgpt/`
routes to the DB-GPT app with the prefix stripped. No engine gets its own server process or
public port — the one Django front door is the only public edge.

**pap:AD-5 — Three schemas in one PostgreSQL; `search_path` by migration + connection string,
never by convention.** `public` is Django's; `langflow_schema` is provisioned by a `RunSQL`
migration and bound via the `LANGFLOW_DATABASE_URL` `search_path` suffix; `dbgpt_schema` is
provisioned by a Django data migration — Django's ORM never crosses in, and DB-GPT's Alembic
never touches `public`. If a vector store is needed, pgvector lives in this same instance.

**pap:AD-6 — Statelessness is mandatory; any pod is disposable.** All state lives in PostgreSQL
or Redis; every engine local-disk state path is forced off (`DBGPT_SESSION_STORAGE_TYPE=db`;
no Langflow local-disk state survives); replicas = capacity. Kill-and-replace losing any
flow, session, or state is a failing test, not a bug report.

**Bounded exception, 2026-08-21: DB-GPT's own metadata store stays on a dedicated volume,
permanently, not in PostgreSQL.** `dbgpt-app` 0.8.1 structurally cannot use PostgreSQL for its
`service.web.database` metadata store — `dbgpt_app/base.py::_initialize_db_storage` accepts
only SQLite/MySQL/OceanBase, its migration path (`_cli.py::_get_migration_config`) is
SQLite-only outright, and its SQLAlchemy models declare MySQL-only `TEXT(length)` columns that
do not parse as PostgreSQL DDL. That store holds real state (chat history, knowledge
documents, RAG chunks, flow/plugin configs) — not disposable cache — so it cannot simply be
dropped. pap:AD-9 forbids forking `dbgpt-app` to add Postgres dialect support; the operator files
that gap upstream with `eosphoros-ai/DB-GPT` directly, not gated on it landing. The exception
is narrow: a Kubernetes-native `PersistentVolumeClaim` mounted on the `dbgpt` sidecar
container's real resolved SQLite path (confirmed live, not the misleadingly-configured one),
verified to survive a kill-and-restart (Story 10.5's two-boot persistence test). This still
satisfies pap:AD-6's actual guarantee — state is never silently lost on redeploy — through a PVC
instead of PostgreSQL; the one real cost is that the `dbgpt` container cannot be horizontally
replicated the way a genuinely stateless component could (SQLite has no safe concurrent-writer
story), so it stays a singleton. No other engine or platform component is exempted by this;
it is scoped to `dbgpt-app`'s own metadata store alone.

**pap:AD-7 — Celery over Redis is the only async path.** LLM/AWEL and other long-running work
dispatches to Celery workers; workers call the engines in-process or over the internal
network — never through the public edge. Each async task's failure mode (timeout / partial
result) is named and handled up front, not discovered.

**pap:AD-8 — One conda-space environment, lockfile-pinned; py3.12 env-scoped now, 3.14 as a
release gate.** A single `[feature.python-agent-platform]` pixi feature+env pins
`python = "3.12.*"` env-scoped (the rest of the repo stays 3.14) and carries langflow,
dbgpt, dbgpt-serve, django and all host deps in one solve; the pin flips to 3.14 the release
after the langflow-base `bcrypt ==4.0.1` prerequisite clears (release gate, not entry gate).
The lockfile must solve reproducibly from a mirror-only channel config.

**pap:AD-9 — The factory is the package source: consume and file upstream, never fork.** Engine
fixes travel as upstream issues/PRs or as runtime-validated feedstock maintenance in this
factory (e.g., the bcrypt loosening) — never as vendored patches or forks inside
`src/platform/`.

**pap:AD-10 — The image is the Docker∩Podman intersection: UBI-minimal, multi-stage,
rootless-clean.** One UBI-minimal multi-stage Containerfile: secrets only via the
`--mount=type=secret` form both BuildKit and `podman build --secret`/buildah honor, OCI
manifests, no Docker-only extensions. It runs rootless under an arbitrary UID (the OCP
`restricted-v2` predictor), CI builds and runs it under BOTH engines, and rootless Podman is
the reference posture.

**pap:AD-11 — The chart core is vanilla Kubernetes; OCP is a thin Route overlay; GKE is a
profile.** The core chart holds only plain Deployment/Service/Ingress (or Gateway API)
resources — nothing OCP-specific in it; OCP specifics live in a thin overlay, and GKE runs
as a CI smoke profile, never a second implementation.

**pap:AD-12 — Credentials enter only via env and secret mounts.** Build-time: the
`--mount=type=secret` form (pap:AD-10); run-time: K8s Secrets surfaced through the
`env()`-split settings. No credential is committed, baked into an image layer, or read
through a bespoke config channel.

**pap:AD-13 — Air-gap parity is a failing check, not a warning.** A build + deploy executed with
external egress blocked must succeed end-to-end — image from an internal registry, lockfile
resolved from mirror-only channels, zero CDN references in served assets. Any external
reference FAILS the check.

**pap:AD-14 — Sidecar fallback only on demonstrated pluggability failure, Dream first.** Pattern
A (pluggable Django application) is the default for every engine; a per-engine sidecar
container is admissible only after a demonstrated dependency- or lifecycle-isolation
failure, and the deviation is recorded as a dated entry in the owner Dream *before* the
sidecar lands.

**pap:AD-15 — Platform CI is paths-filtered; repo ripples reconcile in the causing PR.**
Platform jobs filter on `paths: [src/platform/**]` with `working-directory: src/platform`
defaults — factory and platform jobs never pay for each other; platform PRs take the
`maintenance` label; the env-count ripple (environment.yaml export, llms-full catalog,
bmad-drift baseline) reconciles in the same PR that adds or changes the env.

- **pap:AD-16 — Local-first development on the guaranteed baseline.** The guaranteed developer
  baseline is exactly: pixi, conda-forge (or an internal Artifactory conda mirror), VS Code,
  and GitHub Copilot — on Windows the posture is WSL2. Every development dependency ships as
  a conda package through pixi: a `platform-dev` feature provisions per-user `postgresql` +
  `pgvector` + `redis-server` (verified solving together from conda-forge 2026-08-14, with
  `kubernetes-helm` + `kubernetes-client` for chart work), and the serverless dev mode is
  eager-Celery + in-memory Channels. The ONLY system-level installs permitted are the
  container engine (Podman/Docker Desktop) and the `kind` binary it hosts — everything else
  that cannot arrive via pixi is a design smell. The Copilot surface connects to the
  existing copilot-bridge lineage for dev-time assistant/LLM needs; live engine flows still
  require an env-var-pointed model endpoint (never hardcoded).

**Native-Windows sub-posture (no WSL2), verified 2026-08-14 by win-64 dry-run solves:** a
plain-Windows + pixi seat covers Tier 0 fully and most of Tier 1 — the engine trio installs
natively (langflow resolves to 1.10.2 on win-64; the 1.11.x lane does not close there yet)
and `postgresql` 16 + `pgvector` solve natively, so real schema/`search_path`/pgvector work
runs without WSL. `redis-server` has NO native win-64 build — `fakeredis` + eager-Celery
stand in; a real Redis needs WSL2 or a remote. The bmad-loop machinery (tmux) is not native.
Tier 2 is moot natively: Docker Desktop and Podman machine both arrive on a WSL2 backend, so
containers on Windows imply WSL2 regardless.

**pap:AD-17 — Engine integration pattern is a per-engine configuration switch, never a fork
(2026-08-21).** pap:AD-14's Pattern A / Pattern B choice is a named, per-engine setting — e.g. a
`PLATFORM_ENGINE_PATTERN` registry keyed by engine (`{"langflow": "A", "dbgpt": "B"}`) — that
the ASGI dispatcher and the Celery routing layer (Story 11.3) both consult to decide whether
an engine is in-process-mounted or sidecar-dispatched. Switching an engine's pattern is a
config change, never a code fork or a rewrite: the same dispatcher/routing code paths serve
both patterns, branching only on the registry lookup. First triggered by DB-GPT's Pattern-B
deviation (dated in `docs/dreams/db-gpt-django-plugin.md`, pap:AD-14) after the `dbgpt-app` /
`langflow-base` `fastapi` pin conflict — this AD generalizes the mechanism so the next engine
that hits a Pattern-A pluggability conflict reuses the switch instead of re-deriving one, and
so DB-GPT can revert to Pattern A later (once its upstream conflict resolves) without a
rewrite.

## Local development tiers (pap:AD-16 in practice)

| Tier | Requires | Covers |
|---|---|---|
| 0 | pixi + checkout only | All factory/station work; platform app code, `manage.py check`/`runserver`, boundary lint, mocked-engine tests, eager-Celery/in-memory-Channels |
| 1 | + `platform-dev` pixi feature (per-user PG/pgvector/redis-server as local processes) | All of Epic 11: schema isolation, `search_path`, pgvector, the isolation proof suite |
| 2 | + container engine (Podman Desktop preferred) & `kind` | Story 10.3 image (rootless Podman = the OCP `restricted-v2` predictor), 11.4 replacement sim, chart work incl. the GKE-shaped kind profile and the egress-blocked air-gap check |
| 3 | a real cluster (attended) | Final OCP acceptance only: Route admission, SCC enforcement, real registry/OIDC wiring |

## Consumed by

| AD | Stories |
|---|---|
| pap:AD-1 | 10.1, 10.3, 11.1, 11.2, 11.3, 12.1, 12.3 |
| pap:AD-2 | 10.1, 11.1, 11.2, 11.3 |
| pap:AD-3 | 10.1 |
| pap:AD-4 | 10.1, 11.1, 11.2, 11.4 |
| pap:AD-5 | 11.1, 11.2, 11.4 |
| pap:AD-6 | 10.1, 11.1, 11.2, 11.3, 11.4, 12.1 |
| pap:AD-7 | 11.3 |
| pap:AD-8 | 10.2, 10.3, 10.4, 12.3 |
| pap:AD-9 | 10.4 |
| pap:AD-10 | 10.3, 12.1, 12.3 |
| pap:AD-11 | 12.1, 12.2 |
| pap:AD-12 | 10.3, 12.1, 12.3 |
| pap:AD-13 | 10.1, 10.2, 10.3, 12.3 |
| pap:AD-14 | 11.1, 11.2 |
| pap:AD-15 | 10.1, 10.2, 10.3, 12.2, 12.3 |
| pap:AD-16 | 10.2 (env), 11.1 (platform-dev feature AC), 10.3, 11.3, 11.4, 12.1, 12.2, 12.3 |
| pap:AD-17 | 11.2, 11.3, 11.4, 10.5 (new) |
