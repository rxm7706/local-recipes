---
title: 'Story 12.7 live-cluster verification (orbit of spec-12-1)'
type: chore
ticket: 1
created: '2026-08-25'
updated: '2026-08-26'
status: done
cluster: 'CRC 2.63.0 / OpenShift 4.22.7 (apps-crc.testing)'
---

# Story 12.7 — attended CRC verification, 2026-08-25

Host: Ubuntu 24.04 (CRC-unsupported; operator proceeded). After `crc stop` + `crc config set disk-size 80` + `crc start -p ~/.config/openshift/pull-secret.json`, VM disk is **~30 / 85 GiB**. Image path: overlay-commit of `localhost/platform:local` (full `podman build` of `src/platform/Containerfile` hit conda **503**) → push to **CRC internal registry only** (`default-route-openshift-image-registry.apps-crc.testing/platform/platform:local`). No public registry push.

Helm: core release `platform` **`deployed`** (2026-08-25 13:40 CDT). Overlay `platform-ocp` **`deployed`**. Jobs: `platform-liquibase` **Complete**, `platform-migrate` **Complete**. Web **Ready**. Sidecar **CrashLoopBackOff** (host ImageStream stand-in, not Story 10.5).

## Proofs (Given helm install of core + overlay)

| Item | Result | Evidence |
|------|--------|----------|
| **Route admission** | **PASS** | `route/platform-ocp` admitted `True`. Host `platform.apps-crc.testing`, `spec.to.name=platform`. |
| **SCC enforcement** | **PASS** | Annotation `openshift.io/scc=restricted-v2` on web `platform-7694dbcbb5-vfwpl`. Web spec: `runAsNonRoot=true`, **no** `runAsUser`. `oc exec` web: `uid=1000650000 gid=0`. |
| **PVC binding** | **PASS (with finding)** | Claims **Bound** (`data-platform-postgres-0`, `platform-media` RWX, `platform-dbgpt-sqlite`). StorageClass `crc-csi-hostpath-provisioner`. |
| **Official postgres/redis under SCC UID** | **PASS — no fallback** | Images `postgres:17` and `redis:7`. Overlay nulled `runAsUser`/`fsGroup`; SCC assigned **1000650000**. Postgres and redis-broker `id`: `uid=1000650000 gid=0`. |
| **Fresh-install migration window** | **PASS — window closed** | Liquibase `update` succeeded (15 recorded changesets including `:15` contrib auth/contenttypes and `:16` wagtailcore 0001 squashed). `migrate --fake` Job **Complete**. Overlay curl `https://platform.apps-crc.testing/ht/` → **200**. `/api/health` → **200**. |

## Findings (not silent notes)

1. **CRC hostpath PVCs ignore Helm `size`.** `--set postgres.persistence.size=1Gi` (and 1Gi / 512Mi for media/sidecar) still Bound at **79Gi** each.
2. **Empty `sidecar.image.registry` resolves to Docker Hub.** This run pointed sidecar at the **host** ImageStream so CRI-O stayed in-cluster; that pod is **not** the Story 10.5 DB-GPT image and remains CrashLoopBackOff. Helm `--wait` would still fail on that replica; this install omitted `--wait` so hooks could complete.
3. **Liquibase requires schema `liquibase` up front.** `ensure_liquibase_schema()` in `db/liquibase_update.py` (`CREATE SCHEMA IF NOT EXISTS liquibase`) is now in the image.
4. **Liquibase changeset 6 needs Django `auth_group`.** Changeset **`:15`** (`python-agent-platform-15-django-contrib-auth-contenttypes.sql`) lands contenttypes/auth/sessions SQL before users.
5. **Liquibase changeset 8 needs `wagtailcore_page`.** Changeset **`:16`** is **only** `sqlmigrate wagtailcore.0001_squashed` (not the full Wagtail history — isolated later `sqlmigrate` emitted unsafe `ALTER COLUMN` type changes). Remaining Wagtail/taggit/celery-beat tables are **not** in Liquibase; `migrate --fake` records Django history only.
6. **Worker crash (image layout).** `_repo_root()` in `runtime_catalog.py` walks for `pixi.toml` / `docs/dreams` / `manage.py`+`platformapp` so `/app` does not `IndexError`.
7. **Web boot vs `mcp.server.mcpserver`.** python-agent-platform conda ships mcp 1.x (Langflow). Host MCP faces need mcp 2.0. `django_pyforge.mcp_http` now skips `ImportError` on station/flags MCP factories so gunicorn still boots. Station MCP on CRC is degraded until the pip-layer fold (`NEXT-AFTER-12-7.md`).
8. **`migrate --fake` post_migrate vs missing celery-beat tables.** `seed_detector_schedule()` now returns on `ProgrammingError` so the hook Job can Complete.
9. **`DATABASE_URL` used the migration role `platform`**, not `platform_app`. Changeset `:2` is preconditioned on `pg_roles.platform_app` and was skipped (`CONTINUE`). `platform_app` was not created (`create_app_role.sql` is operator SQL — 27-2). **12.7 is not 27-2 closeout.**
10. **Stale hook Jobs / Terminating PVCs.** A leftover `platform-liquibase` Job can block `before-hook-creation`. CRC media PVC stayed `Terminating` until the worker pod was force-deleted.
11. **Image pip layer vs conda overlap.** `mcp` / `sse-starlette` / `python-multipart` dropped from `[feature.platform-image-pip]`. Follow-up remains Dream → spec (`NEXT-AFTER-12-7.md`).

## Addendum — 2026-08-25 (do not rewrite the proof table above)

The CRC proofs in the table stand. Findings **5, 7, 8, 11** are dated as of that Helm run.

- **Finding 5 / 8 (celery-beat / satellite DDL).** Changelog **`:17`** (`django_celery_beat`) and **`:18`** (admin/taggit/Wagtail satellite 0001 + allauth account/socialaccount) are in `db.changelog-master.yaml`. Isolated `mfa` sqlmigrate still fails; later Wagtailcore after 0001 stays `migrate --fake` (unsafe ALTERs, same as `:16`). Apply `:17`/`:18` on the next Liquibase upgrade — not a 12-7 re-prove. `seed_detector_schedule()` still swallows `ProgrammingError` for DBs that have not applied `:17`.
- **Finding 7 / 11 (pip layer vs conda `mcp`).** Follow-up is `spec-platform-image-one-pixi-env`: extras on `[feature.python-agent-platform]` conda deps; Containerfile has no `pip install --no-deps`; `[feature.platform-image-pip]` retired. `mcp-types` / `httpx2` were not folded (mcp 2.0 still a later story).
- **Image proof (2026-08-25, not CRC).** `podman build -f src/platform/Containerfile -t localhost/platform:one-pixi-env .` → `localhost/platform:one-pixi-env` id `8cbee8e8f879`. Runtime `python -c` imports `django_structlog` and `rjsmin`. Do not treat this as a 12-7 Route/SCC re-prove.
- **Next cluster upgrade (Liquibase only).** Apply changelog `:17` and `:18` on the next `liquibase update` / Helm hook. Not a 12-7 re-prove. Isolated `mfa` sqlmigrate and later Wagtailcore remain fake.
- **Attempted 2026-08-25 evening:** CRC VM **Stopped**; `oc` / `helm` not on PATH. `:17`/`:18` **not applied** then.
- **Applied 2026-08-26 (Liquibase only; not a 12-7 re-prove).** CRC VM Running / OpenShift Running (v4.22.7). Running image still predates `:17`/`:18` files, so host `pixi run -e python-agent-platform python db/liquibase_update.py` against `oc port-forward svc/platform-postgres 15432:5432` (URL rewritten to `127.0.0.1:15432`; secret never printed). Changesets **`:17`** and **`:18`** `EXECUTED`. `:2` still skipped (`platform_app` missing — finding 9). `manage.py migrate --fake --noinput` via `/app/.pixi/envs/python-agent-platform/bin/python` on `deploy/platform` web: **No migrations to apply** (Django history already recorded; tables now exist). Not claimed: Route/SCC re-prove, Helm hook rebuild, 27-2, real DB-GPT sidecar.
- **Follow-through 2026-08-26 (still not a 12-7 re-prove).** `account.W001` fixed (`ACCOUNT_LOGIN_METHODS={"email"}`, `ACCOUNT_SIGNUP_FIELDS=["email*"]`; registration still off). `front_door` 0002 `captured_at` default aligned with the model (no `:19`). Operator created `platform_app`, grants including `ON ALL TABLES` in `public`/`langflow_schema`/`dbgpt_schema` (`oc exec -i` required), Liquibase **`:2` EXECUTED**, `DATABASE_URL` rotated; web `/api/health` **200** as `platform_app`; `CREATE` on `public` refused. Overlay-commit of `localhost/platform:one-pixi-env` (`8cbee8e8f879`) + those two files → ImageStream `platform/platform:crc-20260826`; in-pod `manage.py check` reported no issues.
- **Sidecar + Libro leftover 2026-08-26 (still not a 12-7 re-prove).** Finding 2's CrashLoop was the **host ImageStream stand-in**. Real Story 10.5 image `localhost/platform-dbgpt-sidecar:crc-20260826` was built after `.dockerignore` gained `.worktrees/` and `output/` (a prior `COPY . /app` hung and filled the disk). Pushed to the CRC ImageStream; `deploy/platform-dbgpt` **1/1 Ready**. Libro is **off**: no conda-forge/PyPI pin; `NOTE_BOOK_ENABLE=false` in the Containerfile (`ENV`), Helm, and compose so `dbgpt_serve.libro` does not `Popen(["libro"])`. Rebuild `localhost/platform-dbgpt-sidecar:crc-20260826b` (`b365be2c53df`) bakes that ENV (the `crc-20260826` tag predates the line; live pod had `oc set env` until this rebuild). Logs have no `start libro exception！`. Placeholder LLM / `No healthy urls` can still appear — config, not CrashLoop. `lane1-serves-dw-h3` stays **no**. Code for this leftover merged as [#856](https://github.com/rxm7706/local-recipes/pull/856).
- **Wagtail `site_name` leftover 2026-08-26 (still not a 12-7 re-prove).** Finding 5 left `wagtailcore_site` at 0001-squashed (no `site_name`). Changelog **`:19`** (`python-agent-platform-19-wagtail-7-4-catchup.sql`) adds the Wagtail 7.4 columns/tables (additive; no `ALTER TYPE`) and seeds locale `en` + Root collection. Applied on CRC via host `liquibase update` against port-forward. In-pod `Site.objects` / `Locale` / `Collection` succeed. Isolated later `mfa` sqlmigrate stays fake.
- **Lane 1 published `/` 2026-08-26 (CAP-2 closeout; still not a 12-7 re-prove).** Default Site hostname `platform.apps-crc.testing` port 443 + published `HomePage` slug `home`. `GET https://platform.apps-crc.testing/` **200** (`PyForge Lane 1 — published from PostgreSQL.`). Unauthenticated `GET /cms/` **302** to `/accounts/oidc/oidc/login/?next=/cms/`. `/ht/` still **200**. Repo seed: `seed_lane1_homepage` on `front_door` `post_migrate`. See `sprint-change-proposal-2026-08-26-canopy-closeout.md`.

## Contingency ladder (postgres/redis)

**None used.** Official images ran under SCC-assigned UID 1000650000.

## What is claimed

- Helm release `platform` **deployed** after Liquibase + `migrate --fake`.
- `/ht/` **200** and `/api/health` **200** through the Route.
- Route admission, SCC `restricted-v2` UID 1000650000, PVC Bound, official postgres/redis.

## What is not claimed

- Real DB-GPT sidecar on the **12.7 Helm install** (that pod was CrashLoop on a host ImageStream stand-in). CRC 2026-08-26 leftover **did** push Story 10.5 `platform-dbgpt-sidecar` (`crc-20260826`, then `crc-20260826b` with baked `NOTE_BOOK_ENABLE=false`) and the sidecar is Ready — not a 12-7 re-prove.
- `platform_app` DML role on a *fresh* cluster (CRC 2026-08-26 did create the role, apply `:2`, and rotate `DATABASE_URL`; not a 12-7 re-prove).
- Full Wagtail history after `wagtailcore` 0001, or isolated `mfa` sqlmigrate (those stay `migrate --fake`). `:17`/`:18` **are** in Liquibase and were applied 2026-08-26.
- Host MCP Streamable HTTP faces **on the 12.7 image** (mcp 1.x vs 2.0). Sidecar host slice 1 shipped later (`spec-mcp-era-isolation`); not this record.
- Story 12.9 CI smoke as a substitute for this record (honesty gap until Actions minutes).
- Public registry push.

## Commands used (no secrets)

```text
crc config set disk-size 80 && crc stop && crc start -p ~/.config/openshift/pull-secret.json
podman commit <overlay> localhost/platform:local
podman push default-route-openshift-image-registry.apps-crc.testing/platform/platform:local --tls-verify=false
helm install platform … -f overlays/ocp/core-overrides.yaml --set-file flags.tree=src/platform/config/flags.json --timeout 15m
# overlay already: helm install platform-ocp overlays/ocp/chart --set route.host=platform.apps-crc.testing --set route.service.name=platform
oc get route platform-ocp -o jsonpath='{.status.ingress[0].conditions}'
oc exec platform-postgres-0 -- id
curl -sk -o /dev/null -w '%{http_code}' https://platform.apps-crc.testing/ht/
```

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (this station's own verify suite; backfilled generically, no per-story claim).

## Criteria from v6 epics.md (Story 12.1)

**Type:** infra • **Effort:** L • **Deps:** S-10.3 • **FR/AD:** pap:PLTFRM-CAP-1, pap:PLTFRM-CAP-6
**Surface:** `src/platform/deploy/`
**Given** a Helm chart of plain Deployment/Service/Ingress (or Gateway API) resources plus a
thin OCP Route overlay **Then** the platform deploys onto a namespace carrying only
PostgreSQL, Redis and the platform image; the image passes `restricted-v2` (arbitrary UID,
no root); and nothing in the core chart is OCP-specific.

## Prior builds

### spec-12-1-the-vanilla-chart-with-an-ocp-overlay.md

<intent-contract>

## Intent

**Problem:** The platform image (Story 10.3) proves the OCP `restricted-v2` contract and the compose stack (10.3/10.5/11.3) proves local wiring, but nothing can deploy the platform onto Kubernetes — STEWRD-CAP-6/pap:AD-11's "vanilla core chart + thin OCP Route overlay" exists only as an architecture decision.

**Approach:** A Helm core chart under `src/platform/deploy/charts/platform/` holding only plain Kubernetes resources (Deployment/Service/Ingress, StatefulSet for PostgreSQL, a migrate hook Job, ServiceAccount), a thin OCP overlay under `src/platform/deploy/overlays/ocp/` (a Route-only chart + core-chart value overrides), and a pytest module that parses `helm template` output and asserts the AC's invariants — with guard-removed companions per the 9.6 discipline.

## Boundaries & Constraints

**Always:** Nothing OCP-specific in the core chart — no `route.openshift.io`/OpenShift kinds or apiVersions anywhere in it (pap:AD-11); Route lives only in the overlay. Platform-image pods (web, worker, migrate) carry the `restricted-v2` contract hardcoded in templates: `runAsNonRoot: true`, NO `runAsUser` anywhere in those pod specs (OCP assigns an arbitrary UID; the image's own `USER 1001:0` covers vanilla K8s), `seccompProfile: RuntimeDefault`, `allowPrivilegeEscalation: false`, `capabilities.drop: [ALL]`. Namespace inventory is exactly PostgreSQL + Redis + the platform image (AD-1; story AC) — the epics.md 12.1 text, unchanged by the 2026-08-21 sprint-change proposal, is the binding contract. Credentials only by reference to a pre-created K8s Secret (pap:AD-12): the chart never renders a Secret and values carry no credential defaults. Image references fully parameterized (registry-relocatable, STEWRD-CAP-6). helm/kubectl come from the `platform-dev` pixi env (pap:AD-16), and Helm 4.x CLI compat is verified live, not assumed. Migrate runs as a `post-install,pre-upgrade` hook Job, never in the image CMD (Containerfile contract: concurrent replicas must not race migrations).

**Block If:** the AC's restricted-v2 fields cannot be expressed without an OCP-specific resource in the core chart; or the invariant tests cannot be made to fail (vacuous assertions — a spec-level defect).

**Never:** No DB-GPT sidecar in the chart — the sprint-change proposal explicitly deferred extending 12.1/12.3's inventory ("no story text changes proposed yet; revisit at Epic 12 kickoff"); adding it would contradict this story's AC. No GKE/kind CI profile (Story 12.2) and no air-gap check (12.3). No live-cluster deploy claim — no cluster exists here (pap:AD-16 Tier 3 is attended-only); say so in Verification. Never commit pixi/lock/manifest changes, push, open PRs, or touch sprint ledgers. No speculative extras (no HPA/PDB/NetworkPolicy/media PVC).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Core chart renders vanilla | `helm template` core chart, default values | Only plain kinds (Deployment/StatefulSet/Service/Ingress/Job/ServiceAccount); zero OpenShift kinds/apiVersions | N/A |
| OCP overlay renders thin | `helm template` overlay chart | Exactly Route resource(s), nothing else | N/A |
| restricted-v2 on platform pods | Rendered web/worker/migrate pod specs | runAsNonRoot, no runAsUser, RuntimeDefault seccomp, no privilege escalation, drop ALL — on every container | N/A |
| Namespace inventory | All rendered workload pod specs | Exactly three images: postgres, redis, platform | N/A |
| Guard removed (9.6) | Synthetic pod spec with `runAsUser` / doc set containing a Route fed to the same helpers | Helpers raise `AssertionError` | Proves the real checks can fail |
| helm absent (pip-only CI lane) | `test` job, no helm on PATH | helm-dependent tests skip naming the missing capability; dict-fed companions still run | Never a silent pass |

</intent-contract>

## Code Map

- `src/platform/deploy/charts/platform/` -- NEW core chart (Chart.yaml, values.yaml, .helmignore, templates/)
- `src/platform/deploy/overlays/ocp/` -- NEW thin overlay: `chart/` (Route-only chart) + `core-overrides.yaml` (values for the core chart on OCP: null data-service UIDs, ingress off)
- `src/platform/deploy/README.md` -- NEW install/usage doc incl. required Secret keys and honest OCP notes
- `src/platform/tests/test_chart_invariants.py` -- NEW invariant suite (parses `helm template` output)
- `.dockerignore` -- extend the Story 10.3 platform section: `src/platform/deploy/` is deploy-time-only, same rule as `compose/`
- `src/platform/Containerfile` -- read-only image contract: entrypoint sourcing, `/app/.home` HOME, `USER 1001:0`, port 8000, gunicorn CMD without migrate
- `src/platform/compose/compose.yml` -- read-only env-wiring reference (DATABASE_URL/REDIS_URL/DJANGO_* surface, worker command, migrate-before-serve rationale)
- `src/platform/config/urls.py` + `config/fastapi_app.py` -- read-only probe contract: `/ht/` = DB+cache readiness, `/api/health` = unconditional liveness

## Tasks & Acceptance

**Execution:**
- [x] `src/platform/deploy/charts/platform/{Chart.yaml,values.yaml,.helmignore,templates/_helpers.tpl,templates/NOTES.txt,templates/serviceaccount.yaml}` -- scaffold core chart; values: image (registry-relocatable), replicaCount, existingSecret name (keys `DJANGO_SECRET_KEY`/`DATABASE_URL`/`POSTGRES_PASSWORD`), django (allowedHosts/adminUrl/secureSslRedirect), service, ingress, worker, migrate, postgres (image/auth/persistence/uid), redis (image/uid); restricted-v2 blocks live in `_helpers.tpl`, not values
- [x] `src/platform/deploy/charts/platform/templates/{platform-deployment.yaml,platform-service.yaml,worker-deployment.yaml,migrate-job.yaml,ingress.yaml}` -- platform workloads: gunicorn web Deployment (probes: liveness `/api/health`, readiness `/ht/`, both with `Host` + `X-Forwarded-Proto: https` httpHeaders per `SECURE_PROXY_SSL_HEADER`), Celery worker Deployment (`celery -A config worker -l info`, no probes — no HTTP surface), migrate hook Job (`manage.py migrate --noinput`, `post-install,pre-upgrade`, OnFailure restart + backoffLimit absorbing the postgres-boot race compose documents), networking.k8s.io/v1 Ingress (values-gated)
- [x] `src/platform/deploy/charts/platform/templates/{postgres-statefulset.yaml,postgres-service.yaml,redis-deployment.yaml,redis-service.yaml}` -- data services: postgres:17 StatefulSet + volumeClaimTemplate (PGDATA subdir) + pg_isready probes, redis:7 Deployment (emptyDir, redis-cli ping probes); restricted fields fixed, only runAsUser/fsGroup values-driven (official images' UID 999 on vanilla; nulled by the OCP overrides so the SCC assigns them)
- [x] `src/platform/deploy/overlays/ocp/{chart/Chart.yaml,chart/values.yaml,chart/templates/route.yaml,core-overrides.yaml,README.md}` -- thin overlay: `route.openshift.io/v1` Route pointing at the core Service (name/port + TLS values), plus core-chart overrides for OCP
- [x] `src/platform/deploy/README.md` -- install commands (pixi-provisioned helm), pre-created Secret contract, vanilla-vs-OCP flows, honest limits (no cluster verification; official postgres/redis images may need image overrides under restricted-v2 — documented, not solved here)
- [x] `src/platform/tests/test_chart_invariants.py` -- parse `helm template` (helm-gated skip naming the capability, 11.4 convention; `yaml` imported post-gate so the pip-only lane collects clean) and assert every I/O-Matrix invariant via shared helpers; dict-fed guard-removed companions run ungated; ruff/mypy-clean under the platform gates
- [x] `.dockerignore` -- add `src/platform/deploy/` to the Story 10.3 section with a one-line rationale

**Acceptance Criteria:**
- Given the `platform-dev` env's Helm 4.x, when `helm lint` runs on the core and overlay charts, then both pass (verifies pap:AD-16 CLI compat live)
- Given default values, when the core chart renders, then it contains zero OCP-specific kinds/apiVersions, and the Route renders only from the overlay chart
- Given rendered web/worker/migrate pod specs, when inspected, then each satisfies restricted-v2 (runAsNonRoot, no fixed UID anywhere, RuntimeDefault seccomp, allowPrivilegeEscalation false, drop ALL) and the whole render references exactly the postgres, redis, and platform images
- Given the invariant helpers, when fed synthetic violating manifests, then they raise — the suite can fail (9.6)
- Given the pip-only CI lane (no helm), when the suite collects, then helm-dependent tests skip with a capability-naming reason and companions still run

## Spec Change Log

## Review Triage Log

### 2026-08-21 — Review pass
- intent_gap: 0
- bad_spec: 0
- patch: 22: (high 2, medium 9, low 11)
- defer: 0
- reject: 0
- addressed_findings:
  - `[high]` `[patch]` The AD-1 image-inventory test matched by substring, so a `platform-dbgpt-sidecar:1.0` image passed the "exactly three images" invariant (demonstrated live by the reviewer) — replaced with exact tag-stripped repository matching derived from values; companion now uses the superstring image and goes red
  - `[high]` `[patch]` The restricted-v2 helper ignored container-level `runAsNonRoot: false` / non-RuntimeDefault seccomp overrides and `capabilities.add` beside `drop: [ALL]` (all demonstrated passing) — helper now asserts all three per container incl. initContainers, with three new guard-removed companions
  - `[medium]` `[patch]` Fresh-install migration window (app Ready-and-500s until the post-install migrate Job lands; `/ht/` is connectivity-only) was undocumented — README "Honest limitations" + NOTES now state it, and migrate-job.yaml records why the hook shape beats an initContainer gate (post-install + migration-gated readiness deadlocks under `--wait`) or a revision-named plain Job
  - `[medium]` `[patch]` Suffixed resource names truncated at 63 chars BEFORE suffixing, rendering >63-char names under long release names (verified) — trunc now applied after suffixing in every component-name helper
  - `[medium]` `[patch]` Web liveness budget (~40s) contradicted the repo's own measured 60s boot (`compose.yml` start_period) — startupProbe added (~120s budget)
  - `[medium]` `[patch]` Redis ships as an unauthenticated in-namespace Celery broker/cache with NetworkPolicy descoped — documented as the chart's most attackable surface in README Honest limitations, AUTH/NetworkPolicy named follow-up
  - `[medium]` `[patch]` One shared ServiceAccount meant a laxer data-service SCC grant on OCP would widen the platform pods' restricted-v2 posture — data services now use a second `-data` SA; `automountServiceAccountToken: false` on both
  - `[medium]` `[patch]` No `imagePullSecrets` seam (authenticated internal mirrors — STEWRD-CAP-6 — could not work "with values alone") and no `resources` seams for quota'd namespaces — both added, empty defaults
  - `[medium]` `[patch]` Zero values validation: empty `django.allowedHosts` rendered `Host: ""` probes, null tags rendered `platform:<nil>`, empty `existingSecret`/`route.service.name` rendered clean and failed only in-cluster — `required`/`fail` guards added naming each value path
  - `[medium]` `[patch]` The overrides proof kept inline assertions (no companions), never checked `fsGroup`, and never re-asserted restricted-v2 under overrides — refactored to shared helpers + companions, fsGroup in the key-scan, restricted-v2 re-run over the overrides render
  - `[medium]` `[patch]` Core↔overlay coupling was untested and the overlay's targetPort comment misstated OCP semantics (numeric targetPort resolves against the pod port) — Route now targets the named `http` port, comment fixed, and a new proof renders both charts and cross-checks Service name + named port (with companion)
  - `[low]` `[patch]` Spec Verification was not runnable from a clean clone (ephemeral pytest/mypy bootstrap undocumented) — precondition paragraph added with the exact pip line and the mypy-venv rationale
  - `[low]` `[patch]` The helm gate accepts any `helm` on PATH, weaker than the AC's "platform-dev Helm 4.x" Given — docstring now states it and names the canonical pixi invocation used for verification
  - `[low]` `[patch]` StatefulSet `serviceName` pointed at a non-headless Service — headless governing Service added and referenced; client ClusterIP unchanged
  - `[low]` `[patch]` `tag: latest` + `IfNotPresent` node-cache staleness — imagePullPolicy renders `Always` for the `latest` tag only
  - `[low]` `[patch]` Vanilla TLS story undocumented (edge-termination assumption, `secureSslRedirect` default) — README TLS paragraph added
  - `[low]` `[patch]` Pod-spec collection was last-wins on duplicate component labels and KeyError'd on missing ones — presence + uniqueness asserted with evidence messages, companions added
  - `[low]` `[patch]` Worker default 30s termination grace SIGKILLed tasks under `CELERY_TASK_TIME_LIMIT` 300s — values seam default 310 citing `config/settings/base.py:324`
  - `[low]` `[patch]` Doc nits: "SQLAlchemy-style" mislabel, cwd-relative NOTES paths, missing overlay `.helmignore` — all fixed
  - `[low]` `[patch]` Data-service `runAsUser`/`fsGroup` used `with`-truthiness, silently dropping an explicit `0` — nil-checks now render it
  - `[low]` `[patch]` Route `tls:` block rendered unconditionally (empty `termination:` invalid; http-only Route unexpressible) — wrapped in `with`
  - `[low]` `[patch]` Overriding the postgres image (as the README itself advises for hardened OCP) could write data outside the PVC (e.g. Bitnami's data dir ignores PGDATA) — `postgres.dataMountPath` seam + README warning added

Nothing was deferred or rejected: every deduplicated finding from both reviewers was real, caused by this story's new artifacts, and trivially fixable without human input — none traced to the intent contract or required spec re-derivation (the spec's own wording, e.g. "exactly the postgres, redis, and platform images", already mandated the stricter behavior the patches enforce).

## Design Notes

Two charts, not one values-gated template: a `route.enabled` flag would put OCP content inside the core chart, violating the AC's "nothing in the core chart is OCP-specific" literally, and kind-allowlist tests would need carve-outs. The overlay chart is installed beside the core release; `core-overrides.yaml` is the other half of "overlay" — the value deltas OCP needs from the same core chart.

restricted-v2 blocks are template-fixed rather than values-driven: the AC makes them an invariant, and a values knob would be an invitation to regress them silently; the data services get the narrowest values seam (runAsUser/fsGroup only) because the official postgres/redis images need a numeric non-root UID for vanilla K8s `runAsNonRoot` kubelet verification, while OCP forbids fixing one.

The DB-GPT sidecar (AD-6 bounded exception, PVC + singleton) is deliberately absent: the 2026-08-21 sprint-change proposal flagged Epic 12's sidecar coverage "for awareness — no story text changes proposed yet", and this story's AC inventory stayed "PostgreSQL, Redis and the platform image". Its chart membership is Epic-12 follow-up work (12.3 parity or a correct-course pass), not silent scope growth here.

`DATABASE_URL` comes whole from the operator's Secret (not composed in templates): composing user:pass@host in a template would force the chart to read the password value, and pap:AD-12 keeps secret material out of render paths entirely. NOTES.txt prints the expected service DNS names so the operator can build it.

**Dev Notes -- implementation, 2026-08-21 (Story 12.1):** built exactly the two-chart shape: core chart `src/platform/deploy/charts/platform/` (Chart.yaml apiVersion v2; values.yaml with image/existingSecret/django/service/ingress/worker/migrate/postgres/redis and no speculative knobs; `_helpers.tpl` carrying fullname/labels/imageRef plus the HARDCODED restricted-v2 pod+container blocks and the shared `platform.djangoEnv`; templates for web Deployment w/ `/api/health` liveness + `/ht/` readiness probes both sending `Host: <first allowed host>` + `X-Forwarded-Proto: https` httpHeaders, worker Deployment (`celery -A config worker -l info` as `args` through the image ENTRYPOINT, no probes), migrate hook Job (`post-install,pre-upgrade`, before-hook-creation, OnFailure + backoffLimit 6, `python manage.py migrate --noinput` as `args`), values-gated networking.k8s.io/v1 Ingress, postgres:17 StatefulSet (volumeClaimTemplate `data`, PGDATA subdir, pg_isready exec probes, restricted fields fixed + ONLY runAsUser/fsGroup values-driven at 999), redis:7 Deployment (emptyDir /data, redis-cli ping probes, runAsUser 999 seam), Services, one ServiceAccount, NOTES.txt printing the Secret contract + service DNS names + the two-flow hint) and the thin overlay `src/platform/deploy/overlays/ocp/` (`chart/` = `platform-ocp`, sole template a `route.openshift.io/v1` Route with values-documented service-name coupling + edge-TLS defaults; sibling `core-overrides.yaml` = ingress off + postgres/redis UIDs nulled; READMEs at `deploy/` and `overlays/ocp/`). `.dockerignore` gained `src/platform/deploy/` in the Story 10.3 section. Verification, all real: `pixi run -e platform-dev helm lint <core> <overlay>` -> "2 chart(s) linted, 0 chart(s) failed" (Helm v4.2.4+conda-forge, pap:AD-16 CLI compat live); `helm template test-release <core>` -> renders, `grep -c openshift.io` = 0, kinds = 3 Deployment / 1 Ingress / 1 Job / 3 Service / 1 ServiceAccount / 1 StatefulSet; `helm template <core> -f core-overrides.yaml` -> renders, zero `kind: Ingress`, zero runAsUser FIELDS (the two remaining grep hits are template comments; the parsed-YAML test asserts zero keys); `helm template test-route <overlay>` -> exactly one document, `kind: Route` / `apiVersion: route.openshift.io/v1`. Test module `tests/test_chart_invariants.py`: 6 helm-gated real proofs (lint, vanilla-kinds allowlist + no-openshift-apiVersion, Route-only overlay, restricted-v2 over web/worker/migrate incl. proving the hook Job renders, exact three-image AD-1 inventory DERIVED from values.yaml, overrides render = no Ingress + no runAsUser anywhere w/ postgres+redis presence anti-vacuity) + 4 ungated pure-dict guard-removed companions -- helm-present run **10 passed in 0.42s**; helm-stripped-PATH run (same interpreter) **4 passed + 6 skipped**, every skip reason verbatim "helm not on PATH (pap:AD-16: provided by the platform-dev pixi env) -- chart render/lint tests need it"; helm-present/yaml-absent (ImportError shim shadowing PyYAML) **5 passed + 5 skipped** with reason "PyYAML not installed (pip-only CI lane) -- chart render tests parse `helm template` output with it" (the shim provokes a PytestDeprecationWarning about found-but-failing import; a genuinely absent PyYAML raises ModuleNotFoundError and skips warning-free). Whole-suite coexistence: `pytest --collect-only -q` from `src/platform` collects **59 tests** (49 pre-existing + 10 new); the full live `pytest -v` was NOT run -- the 11.4 isolation suite needs live Tier-1 Postgres/Redis, explicitly out of this story's scope. Live red/green (9.6): temp `runAsUser: 1001` in the web Deployment template -> `test_platform_image_pod_specs_satisfy_restricted_v2` FAILED `AssertionError: web: runAsUser fixed inside a restricted-v2 pod spec at ['securityContext.runAsUser']` -> reverted -> 1 passed; temp Route template planted in the core chart -> `test_core_chart_default_render_is_vanilla_kubernetes_only` FAILED `AssertionError: non-vanilla documents in the core render (kind, apiVersion): [('Route', 'route.openshift.io/v1')]` -> removed -> full module 10 passed. Gates: `ruff check` clean + `ruff format --check` clean (one initial reformat applied); `mypy platformapp config tests` INTERNAL-ERRORed in the conda env exactly as 11.4 documented (mypy 1.17.0 following imports into the env's langchain), so the 11.4 fallback was replicated -- mypy from a scratch pip venv built from `requirements/local.txt` (the CI-faithful surface): **"Success: no issues found in 51 source files"** (50 + this module). Ephemeral deps (`pip install --no-deps`, pinned, into the worktree's platform-dev env; NOTHING committed -- no pixi.toml/pixi.lock/environment.yaml/requirements change, zero conda-package displacements observed): pytest 8.4.1, pluggy 1.6.0, iniconfig 2.1.0, pytest-django 4.11.1, django-environ 0.12.0, factory-boy 3.3.2, faker 37.5.3, django-crispy-forms 2.4, crispy-bootstrap5 2025.6, django-allauth 65.10.0, fido2 2.2.1, qrcode 8.2, django-compressor 4.5.1, rjsmin 1.2.2, django-appconf 1.2.0, rcssmin 1.1.2, django-redis 6.0.0, django-model-utils 5.0.0, django-celery-beat 2.8.1, django-timezone-field 7.2.2, python-crontab 3.3.0, cron-descriptor 2.1.0, whitenoise 6.9.0, python-slugify 8.0.4, text-unidecode 1.3, hiredis 3.2.1, ruff 0.12.5, mypy 1.17.0, mypy-extensions 1.1.0, django-stubs 5.2.2, django-stubs-ext 5.2.2, types-PyYAML 6.0.12.20250516, pathspec 0.12.1 (+ the scratchpad mypy venv from local.txt). Honest gaps: NO live-cluster verification of any kind (pap:AD-16 Tier 3 is attended-only -- Route admission, SCC enforcement, PVC binding, and the official postgres/redis images' behavior under an SCC-assigned arbitrary UID are all UNVERIFIED here; the deploy README documents the possible need for UID-agnostic data-service image overrides on hardened OCP); the full live pytest run over all of src/platform was not executed (collection-only proof, see above); `helm lint`/`helm template` validate template mechanics, not cluster admission.

**Dev Notes -- review patches, 2026-08-21 (Story 12.1):** all 22 review patches applied. *Chart/template (P1-P15):* P1 first-install migration window documented three ways -- deploy/README.md "Honest limitations" paragraph (web pods go Ready on a FRESH install because `/ht/`'s Database check is connectivity-only per config/urls.py, so ORM pages 500 with `relation "django_site" does not exist` until the post-install migrate Job completes; upgrades covered by pre-upgrade ordering), NOTES.txt closing paragraph, and a migrate-job.yaml comment recording the hook-over-initContainer deadlock rationale: with `--wait`, post-install hooks fire only AFTER resources are Ready, so migration-gated readiness would deadlock, and a plain revision-named Job carries Job-immutability/stuck-Init failure modes -- the hook Job stays. P2 suffixed-name helpers (`platform.{postgres,redis,worker,migrate}.fullname`, `-postgres-hl`, `-data`) truncate to 63 AFTER suffixing; verified with the 53-char release name `test-release-with-a-very-long-name-for-truncation-chk`: all 12 rendered `metadata.name` = 62 chars (at that extreme every suffix truncates away to the bare fullname -- the inherent property of the standard trunc-63 idiom). P3 web startupProbe (`/api/health`, same Host/X-Forwarded-Proto headers, periodSeconds 5 x failureThreshold 24 ~ 120s, citing compose.yml's measured `start_period: 60s`); liveness/readiness unchanged. P4 README documents redis as an unauthenticated in-namespace broker (cache poisoning + arbitrary Celery enqueue); NetworkPolicy/Redis AUTH named as out-of-scope follow-up hardening. P5 second ServiceAccount `<fullname>-data` for postgres+redis (template comment: a laxer data-service SCC binding must not widen the platform pods' restricted-v2 posture); `automountServiceAccountToken: false` on BOTH SAs. P6 `imagePullSecrets: []` rendered via `with` into all 5 pod specs + empty-default `resources: {}` seams for web/worker/migrate/postgres/redis (quota'd-namespace rationale in values comments). P7 guards verified live, each naming its value path: null image.tag -> `image.tag is required (a null tag would render "platform:<nil>")`; null existingSecret -> `existingSecret is required -- ... (pap:AD-12)`; list allowedHosts -> `django.allowedHosts must be a comma-separated string, got slice`; `\,foo` -> `django.allowedHosts: the first comma-separated entry trims to empty ...`; null route.service.name -> `route.service.name must name the core release's rendered web Service`. P8 data-UID seams use `if not (kindIs "invalid" ...)`; explicit `--set postgres.runAsUser=0 --set postgres.fsGroup=0 --set redis.runAsUser=0` renders all three `0`s. P9 Route tls block wrapped in `with .Values.route.tls.termination` (`--set route.tls.termination=null` -> valid http-only Route, no tls block); `route.service.port` default now the NAMED port `http` with the corrected comment (numeric Route targetPort resolves against the POD's port); the core web Service port was ALREADY named `http` (verified, no change needed); overlay chart gained a `.helmignore` copied from the core. P10 `platform.imagePullPolicy` helper: effective tag `latest` -> `Always` (3 occurrences in the default render), any other tag -> values pullPolicy (tag=1.2.3 -> 0 Always / 5 IfNotPresent). P11 headless governing Service `<fullname>-postgres-hl` (`clusterIP: None`, textbook per-pod-DNS comment), StatefulSet `serviceName:` re-pointed; client ClusterIP Service and DATABASE_URL unchanged. P12 `postgres.dataMountPath` seam (default `/var/lib/postgresql/data`), volumeMount + PGDATA derived `<dataMountPath>/pgdata`; README warns Bitnami/Red Hat image swaps must match it or writes land outside the PVC. P13 `worker.terminationGracePeriodSeconds: 310` citing `CELERY_TASK_TIME_LIMIT = 5 * 60` in config/settings/base.py (line verified present). P14 README TLS paragraph (edge-terminating ingress assumed; bare-HTTP dev sets `django.secureSslRedirect: "False"`, mirroring compose). P15 values.yaml DATABASE_URL re-described as a django-environ 12-factor URL (`env.db()`), NOTES.txt paths made `src/platform/deploy/...`-rooted. *Tests (P16-P21):* P16 exact tag-stripped image matching (`_strip_image_tag` rpartition-":" only when the tail has no "/", digest/port caveat noted; expected refs DERIVED as registry+repository composition) + superstring companion `platform-dbgpt-sidecar:1.0` + the kept plain `vault:1.15` case. P17 restricted-v2 helper now also rejects per-container `runAsNonRoot: false`, non-RuntimeDefault container-level seccompProfile, and `capabilities.add`; initContainers already iterated; 3 new companions (runAsNonRoot-false, add-NET_ADMIN, Unconfined-seccomp). P18 overrides assertions refactored into `_assert_no_ingress_documents` + `_assert_no_fixed_uid_keys` (key-scan extended to fsGroup) with companions, and the overrides test now re-runs the restricted-v2 helper over web/worker/migrate. P19 `_pod_specs_by_component` asserts component-label PRESENCE (evidence-bearing, no bare KeyError) and UNIQUENESS (duplicate names the label), with 2 companions. P20 coupling proof `test_overlay_route_default_targets_the_core_web_service`: core rendered as release `platform`, overlay defaults -- Route `to.name` == web Service `metadata.name` AND targetPort `http` is a named Service port; `_assert_route_targets_service` helper + mismatch companion (wrong name AND unnamed port both raise). P21 docstring now states each of the eight assertion-bearing helpers has >=1 companion (verified: 8 helpers, 13 companions) + the helm-gate sentence (any `helm` on PATH; canonical = platform-dev pixi env, pap:AD-16, which this verification used). *Spec (P22):* Verification precondition paragraph added (ephemeral pip bootstrap + local.txt mypy venv). **Re-verification, all real:** `helm lint` both charts -> "2 chart(s) linted, 0 chart(s) failed"; default core render -> kinds 3 Deployment / 1 Ingress / 1 Job / 4 Service (3 + the new headless) / 2 ServiceAccount / 1 StatefulSet, `grep -c openshift.io` = 0; overrides render -> 0 `kind: Ingress`, 0 runAsUser/fsGroup FIELDS; overlay default render -> single valid Route, `targetPort: http`; tls-null render -> no tls block. Full module `pixi run -e platform-dev bash -c 'cd src/platform && python -m pytest -v tests/test_chart_invariants.py'` -> **20 passed in 0.42s** (7 helm-gated proofs + 13 ungated companions); helm-stripped-PATH run (bare env python, PATH=/usr/bin:/bin) -> **13 passed, 7 skipped in 0.07s**, every skip reason verbatim "helm not on PATH (pap:AD-16: provided by the platform-dev pixi env) -- chart render/lint tests need it"; `ruff check` + `ruff format --check` clean; mypy (scratch local.txt venv) -> "Success: no issues found in 51 source files". Live red/green: planted `platform-dbgpt-sidecar:1.0` container -> inventory test FAILED `AssertionError: images beyond the AD-1 inventory ['platform', 'postgres', 'redis']: ['platform-dbgpt-sidecar'] (rendered images: ['platform-dbgpt-sidecar:1.0', 'platform:latest', 'postgres:17', 'redis:7'])` -> reverted -> 1 passed; planted container-level `runAsNonRoot: false` on web -> restricted-v2 test FAILED `AssertionError: web/web: container-level runAsNonRoot: false overrides the pod-level true` -> reverted -> full module 20 passed. Nothing committed; no pixi/lock/manifest/requirements change.

## Verification

**Precondition (11.4-precedent ephemeral bootstrap):** the pytest/mypy commands below assume the Story 11.4 bootstrap: the `platform-dev` conda env ships helm/PyYAML/ruff but NOT the pytest stack, so install it ephemerally with pinned `pip --no-deps` (nothing is committed -- no pixi.toml/pixi.lock/environment.yaml/requirements change). The minimum set for THIS module's tests (pytest itself + the pytest-django/django-environ pair the `config.settings.test` conftest wiring imports): `pip install --no-deps pytest==8.4.1 pluggy==1.6.0 iniconfig==2.1.0 pytest-django==4.11.1 django-environ==0.12.0`. mypy must run from a scratch venv built from `requirements/local.txt` (the CI-faithful surface) -- the conda-env mypy INTERNAL-ERRORs following imports into the env's langchain, exactly as 11.4 documented.

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).

**Manual checks (if no CLI):**
- A real cluster deploy (OCP Route admission, SCC enforcement) is pap:AD-16 Tier 3 — attended-only for Story 12.1 itself. **Story 12.7 live record (2026-08-25):** `spec-12-1-the-vanilla-chart-with-an-ocp-overlay-verification-2026-08-25.md` in this folder. Live red/green of *render* tests: temporarily violate an invariant in a scratch render (e.g. add `runAsUser` to the web pod) and watch the real test go RED, then restore GREEN; evidence in Dev Notes.

## Auto Run Result

**Status:** done (branch `steward/12-1-vanilla-chart-ocp-overlay`, implementation commit `e913a8f19a`; not pushed — the landing session owns push/PR/ledger).

**Summary:** Built the STEWRD-CAP-6/pap:AD-11 deployment surface: a vanilla-Kubernetes Helm core chart (`src/platform/deploy/charts/platform/` — web/worker Deployments, post-install/pre-upgrade migrate hook Job, postgres StatefulSet with headless governing Service + PVC, redis Deployment, Ingress, two ServiceAccounts; restricted-v2 hardcoded for the platform-image pods with no fixed UID anywhere; pap:AD-12 secret-by-reference, registry-relocatable images, values validation) plus a thin OCP overlay (`overlays/ocp/` — a Route-only chart and `core-overrides.yaml`), and an invariant suite parsing `helm template` output (7 helm-gated real proofs + 13 ungated guard-removed companions). The DB-GPT sidecar is deliberately absent per the 2026-08-21 sprint-change proposal's "no story text changes; revisit at Epic 12 kickoff" flag — recorded in Design Notes, follow-up owned by Epic-12 planning.

**Files changed:**
- `src/platform/deploy/charts/platform/` — core chart (13 files): templates, values, helpers, NOTES
- `src/platform/deploy/overlays/ocp/` — Route overlay chart + core-overrides + README (6 files)
- `src/platform/deploy/README.md` — install flows, Secret contract, TLS story, Honest limitations
- `src/platform/tests/test_chart_invariants.py` — 20-test invariant suite (pip-lane-safe collection)
- `.dockerignore` — `src/platform/deploy/` excluded from the image build (deploy-time-only)
- this spec — authored, with implementation + review-patch Dev Notes and the full triage log

**Review findings breakdown:** 22 patched (2 high, 9 medium, 11 low), 0 deferred, 0 rejected, 0 intent_gap, 0 bad_spec, no loopbacks. Headlines: the image-inventory test's substring bypass (a `platform-dbgpt-sidecar` image passed "exactly three images") and the restricted-v2 helper's container-level override escapes (`runAsNonRoot: false`, seccomp `Unconfined`, `capabilities.add`) — both closed with exact matching / per-container assertions and red-proven companions.

**Verification:** `helm lint` (Helm v4.2.4+conda-forge via the platform-dev pixi env, pap:AD-16 CLI compat live) → 2 charts, 0 failed; default core render → vanilla kinds only, zero `openshift.io`, exactly platform/postgres/redis images; overrides render → no Ingress, no runAsUser/fsGroup fields; overlay render → a single `route.openshift.io/v1` Route targeting the named `http` port; 53-char release name → all resource names ≤ 63 chars; test module 20 passed with helm on PATH, 13 passed + 7 skipped without (skip reasons name the capability); whole-suite collection 69 tests; `ruff check`/`ruff format --check` clean; `mypy platformapp config tests` clean (51 files, from the `requirements/local.txt` venv per the documented fallback). Live red/green demos: fixed-UID plant, planted Route, superstring sidecar image, container-level `runAsNonRoot: false` — each turned exactly its real test RED with evidence-bearing messages, then GREEN on revert.

**Residual risks:** no live-cluster verification of any kind (pap:AD-16 Tier 3 is attended-only): OCP Route admission, SCC enforcement, PVC binding, and the official postgres/redis images' behavior under an SCC-assigned arbitrary UID are unverified — the deploy README documents the likely need for UID-agnostic data-service image overrides on hardened OCP; the fresh-install migration window (Ready-and-500s until the post-install migrate Job completes) is inherent to the hook design and documented, not eliminated; redis ships unauthenticated inside the namespace (NetworkPolicy/AUTH descoped by this story, named follow-up); the full live pytest run over all of src/platform was not executed (needs Tier-1 databases, proven in Story 11.4 — collection-only here).

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `PLTFRM-CAP-1` and `PLTFRM-CAP-6`. Restored on the evidence of `archive-v6/epics.md` line 997, the archived Story 12.1's `**FR/AD:**` field: pap:CAP-1, pap:CAP-6
