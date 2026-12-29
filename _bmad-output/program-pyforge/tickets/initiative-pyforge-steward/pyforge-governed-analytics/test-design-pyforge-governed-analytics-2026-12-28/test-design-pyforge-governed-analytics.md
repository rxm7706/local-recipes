---
title: "Test design: pyforge-governed-analytics"
template: test-design
version: 1.1.1
status: draft
created: "2026-12-28"
updated: "2026-12-28"
produced_by: "bmad-tea-test-design (Murat), system-level and per-epic, headless"
companions:
  - test-framework.md
  - features/
  - playwright-specs/
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/threat-model.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
---

# Test design: pyforge-governed-analytics

## Summary

The operator asked that "after you build you can also run automated user and functional tests." This design makes that the shape of
the product: 21 Gherkin feature files hold 155 scenarios (73 P0, 62 P1, 20 P2), each owned by exactly one of the 42 Stories and tagged
with its Story, priority, level and, for the 8 runtime flags, its flag state. One Python suite (pytest + pytest-bdd + pytest-playwright,
pyforge-governed-analytics:AD-13) runs them against five targets (pyforge-governed-analytics:AD-14): `ci`, `microshift` (cluster-level scenarios and real `restricted-v2` admission in a client test namespace on a real cluster; CI starts no privileged container),
`deployed-test` (the estate's test namespace), `deployed` (the estate, after `make deploy`) and `local` (the desktop profile, the
developer's inner loop; operator steer 5). The Wave 0 Story 227.1 scaffolds the harness before any service Story starts, and every
service Story is built red first against its scenarios.

## Testability

**What works well.** Every service is reachable over HTTP with OIDC, so journeys can be driven by a browser or `httpx`; every image
exposes its manifest; the overlay contract makes a test overlay a first-class input; flags are switchable through django-waffle's admin
or an environment variable.

**Blockers to fast feedback (owed by architecture or the operator).**

| Id | Need | Owner | Fallback |
|---|---|---|---|
| TB-1 | A client test namespace on a real cluster for `restricted-v2` admission | operator / CI admins | none; CI starts no privileged container. Until the namespace is granted, admission stays unrun; `ci` and `local` still run |
| TB-2 | IAM-issued test users, one per role group, and one client-credentials client for `deployed`, stored only as CI secrets, never committed | IAM via operator | until issued, `deployed` stays unrun while `ci`, `microshift` and `local` run |
| TB-3 | A test bucket and database per run on `microshift` | storage / DBA | MinIO and PostgreSQL containers on `microshift` only, never in the estate |
| TB-4 | An admin API to set flags in non-production | dev (Story 231.1) | env override on `ci` |

**Accepted trade-offs.** No screenshot diffing (pyforge-governed-analytics:AD-13). AutoSys itself is not in CI: its HTTP job is reproduced by `httpx` with the
same request shape (AFL-06..08), and a `hitl` run with a real AutoSys job happens once per release (Story 234.4).

## Risk register

Score = probability (1–3) × impact (1–3); ≥ 6 is high and gets P0 scenarios and a mitigation owner.

| Id | Category | Risk | P | I | Score | Mitigation | Scenarios |
|---|---|---|---|---|---|---|---|
| R-01 | SEC | User code escapes to platform secrets or API | 2 | 3 | 6 | pyforge-governed-analytics:AD-4; admission + egress tests | ADM-05, ADM-06, HUB-02 |
| R-02 | SEC | A manifest needs privilege and is refused in the estate late | 3 | 3 | 9 | admission tier on every PR | ADM-01..03, SUP-07 |
| R-03 | SEC | Identity confusion (email, groups claim) | 2 | 3 | 6 | pyforge-governed-analytics:AD-2; claim contract tests | HUB-04, GW-03, PRT-03 |
| R-04 | SEC | Airflow CVE floor regresses in a lock | 2 | 3 | 6 | floors check | SUP-05 |
| R-05 | OPS | A public pull or unlisted host in a build | 2 | 3 | 6 | offline build | SUP-03, SUP-04 |
| R-06 | BUS | Spawn too slow for adoption | 2 | 2 | 4 | timing in HUB-01; k6 nightly | HUB-01 |
| R-07 | TECH | Hub restart drops sessions | 2 | 3 | 6 | split CHP; chaos | HUB-03 |
| R-08 | DATA | Lineage lost or overwritten | 2 | 2 | 4 | one object per event | LIN-01, LIN-03 |
| R-09 | DATA | Notebook outputs leak to GHE | 2 | 3 | 6 | nbstripout filter | GIT-02 |
| R-10 | TECH | AutoSys retries start duplicate runs | 3 | 2 | 6 | proxy idempotency; native job single post | AFL-06, ASP-02 |
| R-11 | TECH | nebi alpha failure blocks spawns | 2 | 3 | 6 | pyforge-governed-analytics:AD-20; chaos | NEB-02, NEB-06 |
| R-12 | SEC | Published app reachable by everyone | 2 | 3 | 6 | pyforge-governed-analytics:AD-21 | APP-02, APP-03 |
| R-13 | OPS | Estate value leaks into core | 2 | 2 | 4 | boundary check | OVL-03, SUP-13 |
| R-14 | TECH | A flag's OFF path rots | 2 | 2 | 4 | dual-state scenarios on every PR | every `@flag_off` |
| R-15 | SEC | Superset default secret | 1 | 3 | 3 | refuse to start | SST-03 |
| R-16 | PERF | Inventory slow at scale | 2 | 1 | 2 | perf scenario nightly | INV-06 |
| R-17 | OPS | Flaky suite erodes trust | 2 | 2 | 4 | retries with flake report; counter-metric 2% | HAR-04 |
| R-18 | TECH | The desktop goes green where the estate goes red | 2 | 3 | 6 | `@estate_only` never runs on `local`; same features on `deployed`; INV-13 | DSK-01, DSK-23 |
| R-19 | SEC | A desktop setting reaches the estate | 1 | 3 | 3 | pyforge-governed-analytics:AD-26 refusal; overlay check | DSK-02, DSK-03, DSK-17 |
| R-20 | PERF | The desktop outgrows a developer computer | 2 | 2 | 4 | footprint probe; `dev-up <service…>` subsets | DSK-24 |
| R-21 | TECH | SQLite locks under parallel scenarios | 2 | 1 | 2 | `local` runs without xdist; Airflow parallelism 2; WAL | DSK-12, DSK-25 |

## Test levels

| Level | Tag | What it proves | Where it runs |
|---|---|---|---|
| Unit | `@unit` (and plain pytest) | functions and plugins in isolation; written by dev red first in every Story | `ci` |
| Integration | `@integration` | a service with its real neighbours (Keycloak, PostgreSQL, MinIO on `microshift`) | `ci`, `microshift` |
| Contract | `@contract` | a file or API shape: locks, manifests, overlay schema, AutoSys status form, image contents | `ci` |
| E2E | `@e2e` | a user journey in a browser | `microshift`, `deployed` |
| Performance | `@perf` | timings against NFR-3 | `deployed` nightly (k6 + Playwright timings) |
| Security | `@security` | isolation, auth negatives, secrets | all |
| Accessibility | `@a11y` | WCAG 2.2 AA by axe | `microshift`, `deployed` |
| Chaos | `@chaos` | a pod killed mid-journey | `microshift`, weekly on `deployed` test namespace |
| Admission | `@admission` | `restricted-v2` admission of every render | `microshift` (client test namespace on a real cluster; CI starts no privileged container) |

## Coverage plan

**System level.** P0 = 73 (every P0 runs on every PR on `ci`/`microshift`, with admission in the client test namespace, and after every deploy on `deployed`); P1 = 62 (every PR where
the target allows; nightly otherwise); P2 = 20 (nightly); P3 = 0 (none needed yet; exploratory sessions per release instead).

**Per epic.**

| Epic | Stories | Scenarios | P0 | P1 | P2 | flag ON/OFF | Levels |
|---|---|---|---|---|---|---|---|
| E01 (226) | 6 | 20 | 11 | 8 | 1 | 0/0 | admission 2, contract 12, integration 6 |
| E02 (227) | 6 | 24 | 15 | 7 | 2 | 0/0 | admission 4, contract 5, e2e 1, integration 7, security 2, unit 5 |
| E03 (228) | 2 | 6 | 4 | 1 | 1 | 0/0 | chaos 1, integration 4, security 1 |
| E04 (229) | 2 | 7 | 4 | 3 | 0 | 0/0 | chaos 1, e2e 2, integration 1, security 3 |
| E05 (230) | 1 | 4 | 2 | 1 | 1 | 0/0 | chaos 1, contract 1, e2e 1, integration 1 |
| E06 (231) | 3 | 18 | 10 | 6 | 2 | 13/5 | a11y 2, e2e 9, integration 1, perf 1, security 5 |
| E07 (232) | 1 | 4 | 0 | 3 | 1 | 3/1 | e2e 1, integration 1, security 2 |
| E08 (233) | 4 | 15 | 6 | 8 | 1 | 2/1 | a11y 1, chaos 2, contract 1, e2e 5, integration 1, security 5 |
| E09 (234) | 4 | 14 | 7 | 4 | 3 | 2/1 | contract 2, e2e 2, integration 8, security 2 |
| E10 (235) | 1 | 5 | 0 | 4 | 1 | 4/1 | contract 2, integration 3 |
| E11 (236) | 2 | 7 | 3 | 4 | 0 | 0/0 | contract 3, e2e 1, perf 1, security 2 |
| E12 (237) | 1 | 2 | 0 | 0 | 2 | 0/0 | integration 1, security 1 |
| E13 (238) | 1 | 2 | 0 | 0 | 2 | 0/0 | admission 1, e2e 1 |
| E14 (239) | 8 | 27 | 11 | 13 | 3 | 3/1 | contract 6, e2e 4, integration 12, perf 1, security 3, unit 1 |

**Per-epic emphasis.**

- **E01 — supply chain.** Contract-heavy: floors, manifests, pristine `src/`. Highest risks R-04, R-05. Red first means a lock with the
  BRD's old cncf-kubernetes pin must fail SUP-05 before the floors file exists.
- **E02 — harness and contract.** The harness tests itself (HAR-*): an unimplemented step must be red, an untagged scenario must fail
  collection. Admission (R-02) and boundary (R-13) are P0.
- **E03 — channel and registry.** Integration against MinIO on `microshift`; on `deployed`, StorageGRID; zot reachability negative.
- **E04 — gateway and nebi.** Auth negatives (403, 401) are P0/P1; nebi down is chaos (R-11).
- **E05 — skillsctl.** Device flow end to end with the device helper; the pre-apply negative runs on `ci`.
- **E06 — portal.** The densest flag matrix (3 flags); every flag has an OFF scenario that proves the legacy path unchanged.
- **E07 — pg git remote.** Optional; P1 because it ships OFF; SQL-injection negative.
- **E08 — notebooks.** Spawn time (OKR-1), isolation (R-01), restart (R-07), apps exposure (R-12), outputs (R-09).
- **E09 — pipelines.** Archive bundle, schedule lint, lineage count, trigger auth; one `hitl` run with a real AutoSys job per release.
- **E10 — proxy.** Idempotency (R-10) at contract and integration level.
- **E11 — Superset.** Role mapping, cache, secret refusal, local-recipe install (hybrid lock if the recipe is withdrawn); publication runbook.
- **E12, E13 — follow-ons.** P2 until committed.
- **E14 — desktop profile.** Runs on `local` (and its selection and docs checks on `ci`). The refusal scenarios (R-19) are P0; the
  selection check DSK-23 is what keeps a desktop run from being read as estate evidence (R-18). 38 scenarios of E01–E13 carry
  `@estate_only`; the local target runs every other scenario that is not admission, chaos, deployed-only or CI-only: 58 of the 155 run there, 97 are deselected and listed.

## Dual-state flag matrix

Every flagged Story runs both states on every PR on `ci` and `microshift`. On `deployed`, only the production state (OFF until the
operator flips it) runs, plus the ON state in the estate's test namespace.

| Flag | Story | ON scenarios | OFF scenarios | Legacy OFF path |
|---|---|---|---|---|
| `enable_nebari_oidc_sso` | 231.1 | PRT-01, PRT-03, PRT-04, PRT-09, PRT-11 | PRT-02, PRT-10, PRT-12 | existing Django login |
| `enable_nebari_portal_nav` | 231.2 | PRT-05, PRT-07, PRT-08 | PRT-06 | existing navigation |
| `enable_nebi_pkg_inventory` | 231.3 | INV-01, INV-02, INV-03, INV-05, INV-06 | INV-04 | no page (404) |
| `enable_pg_git_remote` | 232.1 | PGG-01, PGG-03, PGG-04 | PGG-02 | 404, no schema |
| `ENABLE_NEBI_DYNAMIC_ENVS` | 233.4 | NEB-04, NEB-06 | NEB-05 | static image list |
| `enable_openlineage_receiver` | 234.3 | LIN-04, LIN-05 | LIN-06 | S3 only |
| `enable_autosys_trigger_bridge` | 235.1 | ASP-01, ASP-02, ASP-03, ASP-05 | ASP-04 | direct Airflow trigger (234.4) |
| `enable_portal_local_oidc_provider` | 239.5 | DSK-16, DSK-17, DSK-18 | DSK-15 | option A, dummy sign-in |

Infrastructure Stories carry no runtime flag (INV-7); their dual state is the render with and without their component, checked by
`make verify` on the reference overlay. The desktop profile is a profile, not a flag: its "states" are the `local` and estate targets
over the same features.

## Fixtures

- **Identities (pyforge-governed-analytics:AD-15):** `ga-ds`, `ga-ds2` (team ds), `ga-de` (pipelines), `ga-bi` (analysts), `ga-ops` (operators), `ga-none` (no
  group); client `ga-scheduler`. Created by the realm import on `ci`/`microshift`; issued by IAM for `deployed`.
- **Data:** a sample Parquet dataset in the test bucket; a three-task DAG and a producer/consumer asset pair; a Panel app; a notebook with
  outputs; a published skill; a fixture namespace for the provenance collector.
- **Overlays:** `reference` (fake estate), `reference+single-namespace`, `reference+keycloak`, and the estate overlay (render only in CI).
- **Desktop:** `.ga-dev/` created per run by `dev-init` (SQLite files, stores, channel, lineage, generated secrets); on `local` the
  identities are the same names. Option A is dummy sign-in as the seeded admin; option B is the portal's local OIDC provider. Both stand in for Keycloak on `local`.
- **Isolation:** each scenario gets a fresh browser context; mutating scenarios clean up by name prefix `ga-test-<run>`.

## Quality gates

| Gate | When | Passes when |
|---|---|---|
| G1 PR | every PR to the product folder | unit, contract, render, boundary, floors pass; all P0 and P1 on `ci` pass; admission tier on `microshift` in the client test namespace passes |
| G2 Story `built` | before a Story moves to `built` | its scenarios were shown red before its change, and are green; its flag matrix is green both ways |
| G3 Nightly | nightly on `microshift` (client test namespace; CI starts no privileged container) | all P0–P2 pass; flake rate ≤ 2%; k6 profile within NFR-3 |
| G4 Release | before publication | trace gate (bmad-tea-trace): P0 coverage 100%, P1 ≥ 90% (minimum 80%), overall ≥ 80%; NFR assessment has no FAIL; Story 227.6 rehearsal signed; Story 236.2 prepares the tag, image promotion and the `oc apply -k` runbook |
| G5 Post-deploy | after each `make deploy` | P0 on `deployed` pass; admission report clean; inventory shows 100% of pods listed |
| G0 Inner loop | on a developer's computer, and the `desktop` CI job (Linux, macOS) on PRs touching E14 | `dev-test` green on `local`; footprint within NFR-13; never a release gate |

A G5 failure rolls back the deploy (`oc apply -k` of the previous release's overlay) and opens a defect.

## Execution

All commands run from the repo root once Story 227.1 exists; the product's own pixi manifest holds the test environment.

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"

# every PR (G1)
$RUN verify                                      # boundary, floors, render, lint (make verify)
$RUN test                                        # unit and contract
$RUN acceptance -- --target ci -m "P0 or P1"
$RUN admission -- --target microshift            # restricted-v2 admission of every render in the client test namespace

# one Story, both flag states (G2)
$RUN acceptance -- --target ci -m "story_231_3 and flag_on"
$RUN acceptance -- --target ci -m "story_231_3 and flag_off"

# nightly (G3)
$RUN acceptance -- --target microshift -m "P0 or P1 or P2" --reruns 1
$RUN perf -- --target microshift                 # k6 profiles in tests/perf/

# on a developer's computer (G0): the desktop profile
pixi run --manifest-path src/domains/pyforge-governed-analytics/pixi.toml dev-init
pixi run --manifest-path src/domains/pyforge-governed-analytics/pixi.toml dev-up      # in a second terminal: dev-test
$RUN acceptance -- --target local -m "P0 or P1"

# after a deploy to the estate (G5): automated user and functional tests
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "P0 and not mutating"
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "(P0 or P1) and not mutating" --browser firefox
$RUN admission -- --target deployed-test         # in the estate's test namespace
$RUN acceptance -- --target deployed --allow-mutation -m "mutating"   # only in the test namespace, by the operator
```

Reports: JUnit and HTML under `src/domains/pyforge-governed-analytics/.reports/<run>/` (git-ignored), with traces for failures.

## For the tickets

- Every Story's acceptance criteria are its scenarios, quoted as Given/When/Then with their ids; the Story's Verify names the command
  that runs them.
- A Story with a runtime flag lists both states in its Feature Flag Pre-Build Gate and runs both in G2.
- The harness Story 227.1 is the first Story any implementer starts after the companion recipes PR lands (226.1).

## Open items

- TB-1 answered 2026-12-28: no privileged container on CI; admission in a client test namespace on a real cluster.
- TB-2 answered 2026-12-28: IAM issues the deployed identities as CI secrets; until issued, `deployed` stays unrun.
- Whether the estate wants a P3 exploratory charter per release recorded in the result file (proposed: yes).
