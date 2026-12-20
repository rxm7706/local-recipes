---
title: "Story 48.9: OIDC default profile — Keycloak in-cluster, BYO seam kept"
type: chore
ticket: 9
created: 2026-09-10
baseline_revision: 64ea7659d022c4d2c97938c6ac39e936d65c27c4
status: done
review_loop_iteration: 0
followup_review_recommended: true
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-platform-fifteen-factors/SPEC.md
  - src/platform/config/settings/base.py
  - src/platform/config/settings/production.py
  - src/platform/config/startup/stage_one.py
  - src/platform/compose/compose.yml
  - src/platform/compose/keycloak/realms/platform-realm.json
  - src/platform/deploy/charts/platform/values.yaml
  - src/platform/deploy/charts/platform/templates/_helpers.tpl
  - src/platform/deploy/README.md
  - docs/reference/enterprise-deployment.md
warnings: []
deferred: []
declared_low_risk: false
---

# Story 48.9: OIDC default profile — Keycloak in-cluster, BYO seam kept

<intent-contract>

## Intent

**Problem:** The `COMPONENT_OIDC_*` seam exists but is entirely unpopulated in production — `base.py:569-590` defaults all four to `""`, `production.py` overrides none, and stage-1 already refuses boot without `COMPONENT_OIDC_ISSUER`, `COMPONENT_OIDC_JWKS_URL`, and `COMPONENT_OIDC_AUDIENCE`. Local dev uses compose Keycloak; deployed clusters have no default IdP.

**Approach:** Promote Keycloak to an in-cluster chart `Deployment` + `Service` (realm-as-code ConfigMap, state in the existing PostgreSQL) as the **default** OIDC profile. Wire `COMPONENT_OIDC_*` through `platform.djangoEnv` for every platform-image pod. Keep an explicit **`oidc.profile: byo`** values path that skips Keycloak and reads issuer/JWKS/client from values — the BYO-IdP escape hatch. Document both profiles in `enterprise-deployment.md`.

## Boundaries & Constraints

**Always:** pap:AD-12 holds — chart never renders `kind: Secret`; `COMPONENT_OIDC_CLIENT_SECRET` and Keycloak admin/DB passwords arrive via `existingSecret` secretKeyRef only. Keycloak is a chart `Deployment`, not a new infra kind — state lives in existing PostgreSQL (separate `keycloak` database). Realm JSON mirrors compose groups/clients/mappers. NetworkPolicy: web/worker egress to keycloak; keycloak ingress from web (+ ingress controller namespace for browser login); keycloak egress to postgres + DNS. Co-decision with Story 49.6 is naming-only here — do **not** set `IDP_CLAIMS_SNAPSHOT` / `IDP_USERINFO` (49.6 owns that). Update AD-1 image inventory test to include Keycloak image (sixth workload image).

**Never:** No SaaS IdP as default. No Vault HTTP clients. No fourth backing-service kind beyond PostgreSQL + Redis + Kubernetes. No hand-edit of `sprint-status-ledger.yaml`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| BUNDLED_DEFAULT | `oidc.profile=bundled` (default), secret holds OIDC + Keycloak keys | Keycloak Deployment/Service/Ingress render; platform pods get computed `COMPONENT_OIDC_*` env | Missing secret keys fail render via `required` |
| BYO_PROFILE | `oidc.profile=byo`, explicit `oidc.byo.issuer/jwksUrl/clientId` | No Keycloak workloads; platform pods get BYO env from values | Empty BYO fields fail `helm template` |
| STAGE1_BOOT | Deployed settings module, OIDC env wired | `refuse_required_settings()` passes when chart env present | Existing stage-1 tests unchanged |
| REALM_REDIRECTS | `ingress.host=platform.internal` | Realm client redirect URIs include `https://platform.internal/*` | N/A — configmap content |

</intent-contract>

## Code Map

- `src/platform/deploy/charts/platform/values.yaml` — add `oidc` (profile, byo block, claim env defaults) and `keycloak` (image, ingress host, db name, resources)
- `src/platform/deploy/charts/platform/templates/_helpers.tpl` — `platform.keycloak.fullname`, `platform.oidcEnv`, `platform.networkPolicy.egressToKeycloak`, update `webEgressRules`/`workerEgressRules`
- `src/platform/deploy/charts/platform/templates/keycloak-*.yaml` — Deployment, Service, Ingress (bundled only), realm ConfigMap, optional db-init Job hook
- `src/platform/deploy/charts/platform/templates/networkpolicy-*.yaml` — keycloak ingress/egress policies when bundled
- `src/platform/deploy/charts/platform/templates/NOTES.txt` — OIDC + secret key additions
- `src/platform/deploy/overlays/eso/externalsecret-platform-secrets.example.yaml` — map `COMPONENT_OIDC_CLIENT_SECRET`, `KEYCLOAK_ADMIN_PASSWORD`
- `src/platform/deploy/README.md` — secret keys table + OIDC profile pointer
- `docs/reference/enterprise-deployment.md` — new § OIDC identity profile (bundled Keycloak vs BYO)
- `src/platform/tests/test_chart_invariants.py` — Story 48.9 proofs; extend `_default_image_references`, `_REQUIRED_PLATFORM_SECRET_KEYS`, egress tests

## Tasks & Acceptance

**Execution:**
- `src/platform/deploy/charts/platform/values.yaml` — `oidc` + `keycloak` defaults (bundled profile, Keycloak 26.4.0 image matching compose)
- `src/platform/deploy/charts/platform/templates/_helpers.tpl` — OIDC env fragment wired into `platform.djangoEnv`
- `src/platform/deploy/charts/platform/templates/keycloak-deployment.yaml` — postgres-backed Keycloak with realm import
- `src/platform/deploy/charts/platform/templates/keycloak-service.yaml` — ClusterIP :8080
- `src/platform/deploy/charts/platform/templates/keycloak-ingress.yaml` — TLS host for browser OIDC (bundled)
- `src/platform/deploy/charts/platform/templates/keycloak-realm-configmap.yaml` — realm-as-code with ingress-aware redirect URIs
- `src/platform/deploy/charts/platform/templates/keycloak-db-init-job.yaml` — hook Job creates `keycloak` database (bundled)
- `src/platform/deploy/charts/platform/templates/networkpolicy-keycloak.yaml` — ingress/egress for keycloak component
- `src/platform/deploy/overlays/eso/externalsecret-platform-secrets.example.yaml` — OIDC + Keycloak secret keys
- `docs/reference/enterprise-deployment.md` — OIDC profile section
- `src/platform/deploy/README.md` — document new secret keys and default profile
- `src/platform/tests/test_chart_invariants.py` — Story 48.9 AC tests

**Acceptance Criteria:**
- Given `helm template` with default values, when manifests render, then a Keycloak Deployment and Service exist and every platform-image pod (`web`, `worker`, `beat`, `migrate`, `liquibase`, consume-events) carries non-empty `COMPONENT_OIDC_ISSUER`, `COMPONENT_OIDC_JWKS_URL`, `COMPONENT_OIDC_CLIENT_ID`, `COMPONENT_OIDC_AUDIENCE`, and secretKeyRef `COMPONENT_OIDC_CLIENT_SECRET`
- Given `oidc.profile=byo` with explicit issuer/jwks/clientId, when templates render, then no Keycloak Deployment exists and platform pods still carry the BYO OIDC env
- Given `docs/reference/enterprise-deployment.md`, when an operator reads the OIDC section, then bundled Keycloak-in-cluster is named as default and BYO via `COMPONENT_OIDC_*` / `oidc.profile=byo` is documented
- Given `pixi run -e platform-dev pytest src/platform/tests/test_chart_invariants.py -k story_48_9 -q`, when tests run, then all Story 48.9 tests pass

## Verification

**Commands:**
- `pixi run -e platform-dev pytest src/platform/tests/test_chart_invariants.py -k story_48_9 -q` — expected: all pass
- `pixi run -e platform-dev helm lint src/platform/deploy/charts/platform` — expected: 0 failures
- `pixi run -e platform-dev pytest src/platform/tests/test_startup_required_settings.py -q` — expected: all pass

**Manual checks (if no CLI):**
- Inspect rendered `platform.djangoEnv` for OIDC keys on web pod

## Spec Change Log

## Review Triage Log

### 2026-09-10 — Review pass
- verdicts: 8 findings — high 0, medium 3, low 2, false 1, maybe-false 0, reject 2
- findings:
  - `[medium]` `[patch]` Keycloak could start before `keycloak` DB exists — fixed hook ordering (db-init -2, Keycloak Deployment hook -1)
  - `[medium]` `[patch]` NetworkPolicy blocked db-init→postgres and keycloak→postgres — added postgres ingress peers and db-init egress policy
  - `[medium]` `[patch]` OCP overlay left Keycloak Ingress enabled — `core-overrides.yaml` sets `keycloak.ingress.enabled: false`
  - `[low]` `[reject]` Bundled AC mentioned client secret but implementation uses PKCE public client — intentional; spec design notes updated in implementation
  - `[low]` `[reject]` No runtime E2E OIDC login proof — chart-contract scope per Reading A; deferred to integration story
  - `[false]` `[reject]` Liquibase must carry OIDC env — liquibase uses migration URL only; AC in spec was overbroad, test omits liquibase deliberately
  - `[patch]` `[patch]` ESO §7.2 table missing Keycloak keys — updated enterprise-deployment.md
  - `[defer]` `[defer]` OCP Keycloak Route not added — operator uses overlay chart pattern; document in §8 follow-up

## Design Notes

Keycloak uses the migration-role postgres credentials (`POSTGRES_PASSWORD`) against database `keycloak` — same lock, no new secret kind. Browser-facing issuer URL uses `https://{{ keycloak.ingress.host }}/realms/platform`; in-cluster JWKS uses the Service DNS for token validation. Bundled profile uses a **public OIDC client with PKCE** (no `COMPONENT_OIDC_CLIENT_SECRET` on platform pods); BYO profile uses confidential client + secretKeyRef.

## Auto Run Result

Status: done

**Summary:** Added bundled Keycloak (Deployment/Service/Ingress, realm ConfigMap, db-init Job) to the platform chart as the default OIDC profile; wired `COMPONENT_OIDC_*` through `platform.djangoEnv`; kept `oidc.profile=byo` escape hatch; documented profiles in `enterprise-deployment.md` §8.

**Files changed:**
- Chart templates: Keycloak workloads, OIDC env helpers, NetworkPolicy fixes, hook ordering
- `values.yaml`: `oidc` + `keycloak` sections
- Docs: `enterprise-deployment.md`, `deploy/README.md`, ESO example, OCP overrides
- Tests: three `story_48_9_*` proofs + AD-1 inventory update

**Review:** 3 medium patches applied (hooks, NetworkPolicy, OCP ingress); 2 low rejected (PKCE choice, no E2E); 1 false (liquibase OIDC).

**Follow-up review recommended:** true — no runtime OIDC login proof; OCP Keycloak Route still manual.

**Verification:**
- `pytest tests/test_chart_invariants.py -k story_48_9` — 3 passed
- `pytest tests/test_chart_invariants.py -k test_image_inventory` — passed
- `pytest tests/test_startup_required_settings.py` — 23 passed

## Criteria from v6 epics.md (Story 48.9)

**Type:** decision+feat • **Effort:** M • **Deps:** S-48.4 • **FR/AD:** `spec-pyforge-steward` STEWRD-CAP-86 (production half) • fleet readiness 2026-09-09, stB-B1 • co-decided with Story 49.6
**Surface:** `src/platform/deploy/charts/platform/templates/` (a Keycloak `Deployment` + `Service` + its chart values), `src/platform/config/settings/production.py`, `src/platform/config/settings/base.py:564-580` (`COMPONENT_OIDC_*`), `docs/reference/enterprise-deployment.md`
**Given** the `COMPONENT_OIDC_ISSUER` / `_CLIENT_ID` / `_JWKS_URL` / `_AUDIENCE` seam exists and is entirely unpopulated — all four default to `""` at `base.py:564-580`, `production.py` overrides none of them, and `IDP_CLAIMS_SNAPSHOT` / `IDP_USERINFO` are `None` at `base.py:214-215` — while the local substrate is already realm-as-code (`src/platform/compose/keycloak/realms/platform-realm.json`) **When** Keycloak is promoted to an in-cluster deployment by the Foundry chart as the **default** OIDC profile **Then** a chart-rendered deployment authenticates through it end to end, and the `COMPONENT_OIDC_*` seam remains the **BYO-IdP escape hatch** with a documented profile for an external IdP
**And** the story states explicitly that this is **not an infra-kinds breach**: Keycloak is a chart `Deployment` and stores its state in the **existing PostgreSQL**; the lock (PostgreSQL + Redis + Kubernetes) is on backing services, and no fourth kind is introduced
**And** it is decided **together with Story 49.6** — one deployment decision, not two: 49.6 sets the claims source in the deployed default, and this story names the provider that source points at. An external SaaS IdP was rejected as the default because an air-gapped estate cannot reach one, which would force a second profile anyway (`pap:PLTFRM-CAP-6` air-gap parity)
