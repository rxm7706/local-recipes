---
type: traceability-matrix
producing-skill: bmad-tea-trace (Create mode, planning run, headless)
run_key: release-pyforge-governed-analytics-2026.12.28
date: 2026-12-28
---

# Traceability matrix — pyforge-governed-analytics (planning run)

Oracle: the formal requirements, GOVANL-REQ-1 … GOVANL-REQ-88 (FR-99 … FR-186), each bound to its PRD epic line and to its Story by the Story's `covers` and to scenarios by the Story's tag `@story_<epic>_<id>`. No test code exists yet, so coverage here is **planned** coverage: a line is FULL when its Stories own scenarios and every tag that the PRD's check names (such as `@negative` or `@admission`) appears on one of them; PARTIAL when a named tag is missing; NONE when no Story covers it.

## Gate

| Threshold | Policy (skill defaults) | Planned | Met |
| --- | --- | --- | --- |
| P0 FULL | 100% | 100% (69 lines) | yes |
| P1 FULL | target 90%, minimum 80% | 100% (15 lines) | yes |
| Overall FULL | 80% | 100% (88 lines) | yes |

**Planned gate: PASS.** This is not a release gate: the skill's gate reads executed results, and none exist before Story 227.1. The release decision is taken by re-running this workflow in Create mode with `run_key: release-pyforge-governed-analytics-<version>` against the JUnit reports of G3 and G5 (test design, Gates). Until then the gate decision is **NOT EVALUATED**.

## Coverage by priority

| Priority | Lines | FULL | PARTIAL | NONE |
| --- | --- | --- | --- | --- |
| P0 | 69 | 69 | 0 | 0 |
| P1 | 15 | 15 | 0 | 0 |
| P2 | 4 | 4 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 |

## Matrix

| Line | PRD line | Priority | Story | Scenarios | Levels | Coverage | Gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GOVANL-REQ-1 | E01-L01 | P0 | 226.1 | SUP-01, SUP-02, SUP-14 | integration, contract | FULL | — |
| GOVANL-REQ-2 | E01-L02 | P0 | 226.2 | SUP-03, SUP-04, SUP-05 | integration, contract | FULL | — |
| GOVANL-REQ-3 | E01-L03 | P0 | 226.2 | SUP-03, SUP-04, SUP-05 | integration, contract | FULL | — |
| GOVANL-REQ-4 | E01-L04 | P0 | 226.3 | SUP-06, SUP-07, SUP-08, SUP-15 | contract, admission | FULL | — |
| GOVANL-REQ-5 | E01-L05 | P0 | 226.3 | SUP-06, SUP-07, SUP-08, SUP-15 | contract, admission | FULL | — |
| GOVANL-REQ-6 | E01-L06 | P0 | 226.4 | SUP-09, SUP-10, SUP-11 | integration, contract | FULL | — |
| GOVANL-REQ-7 | E01-L06 | P0 | 226.4 | SUP-09, SUP-10, SUP-11 | integration, contract | FULL | — |
| GOVANL-REQ-8 | E01-L07 | P1 | 226.5 | SUP-12, SUP-13, SUP-19 | integration, contract | FULL | — |
| GOVANL-REQ-9 | E02-L01 | P0 | 227.1 | HAR-01, HAR-02, HAR-03, HAR-04, HAR-10 | unit | FULL | — |
| GOVANL-REQ-10 | E02-L02 | P0 | 227.1 | HAR-01, HAR-02, HAR-03, HAR-04, HAR-10 | unit | FULL | — |
| GOVANL-REQ-11 | E02-L03 | P0 | 227.2 | HAR-05, HAR-06, HAR-07, HAR-08, HAR-09 | integration | FULL | — |
| GOVANL-REQ-12 | E02-L04 | P0 | 227.3 | ADM-01, ADM-02, ADM-03, ADM-04 | admission | FULL | — |
| GOVANL-REQ-13 | E02-L05 | P0 | 227.3 | ADM-01, ADM-02, ADM-03, ADM-04 | admission | FULL | — |
| GOVANL-REQ-14 | E02-L06 | P0 | 227.4 | OVL-01, OVL-02, OVL-03, OVL-04 | contract | FULL | — |
| GOVANL-REQ-15 | E02-L06 | P0 | 227.4 | OVL-01, OVL-02, OVL-03, OVL-04 | contract | FULL | — |
| GOVANL-REQ-16 | E02-L07 | P0 | 227.4 | OVL-01, OVL-02, OVL-03, OVL-04 | contract | FULL | — |
| GOVANL-REQ-17 | E02-L08 | P0 | 227.4 | OVL-01, OVL-02, OVL-03, OVL-04 | contract | FULL | — |
| GOVANL-REQ-18 | E02-L09 | P0 | 227.5 | ADM-05, ADM-06, ADM-07 | integration, security | FULL | — |
| GOVANL-REQ-19 | E03-L01 | P0 | 228.1 | CHN-01, CHN-02, CHN-03 | integration | FULL | — |
| GOVANL-REQ-20 | E03-L02 | P0 | 228.1 | CHN-01, CHN-02, CHN-03 | integration | FULL | — |
| GOVANL-REQ-21 | E03-L03 | P0 | 228.2 | CHN-04, CHN-05, CHN-06 | integration, security, chaos | FULL | — |
| GOVANL-REQ-22 | E03-L04 | P0 | 228.2 | CHN-04, CHN-05, CHN-06 | integration, security, chaos | FULL | — |
| GOVANL-REQ-23 | E04-L01 | P0 | 229.1 | GW-01, GW-02, GW-03, GW-04 | integration, e2e, security | FULL | — |
| GOVANL-REQ-24 | E04-L02 | P0 | 229.1 | GW-01, GW-02, GW-03, GW-04 | integration, e2e, security | FULL | — |
| GOVANL-REQ-25 | E04-L03 | P0 | 229.1 | GW-01, GW-02, GW-03, GW-04 | integration, e2e, security | FULL | — |
| GOVANL-REQ-26 | E04-L04 | P0 | 229.2 | NEB-01, NEB-02, NEB-03 | e2e, security, chaos | FULL | — |
| GOVANL-REQ-27 | E04-L05 | P0 | 229.2 | NEB-01, NEB-02, NEB-03 | e2e, security, chaos | FULL | — |
| GOVANL-REQ-28 | E05-L01 | P0 | 230.1 | SKL-01, SKL-02, SKL-03, SKL-04 | integration, contract, e2e, chaos | FULL | — |
| GOVANL-REQ-29 | E05-L02 | P0 | 230.1 | SKL-01, SKL-02, SKL-03, SKL-04 | integration, contract, e2e, chaos | FULL | — |
| GOVANL-REQ-30 | E05-L03 | P0 | 230.1 | SKL-01, SKL-02, SKL-03, SKL-04 | integration, contract, e2e, chaos | FULL | — |
| GOVANL-REQ-31 | E06-L01 | P0 | 231.1 | PRT-01, PRT-02, PRT-03, PRT-04, PRT-09, PRT-10, PRT-11, PRT-12 | e2e, security, a11y | FULL | — |
| GOVANL-REQ-32 | E06-L01 | P0 | 231.1 | PRT-01, PRT-02, PRT-03, PRT-04, PRT-09, PRT-10, PRT-11, PRT-12 | e2e, security, a11y | FULL | — |
| GOVANL-REQ-33 | E06-L02 | P0 | 231.2 | PRT-05, PRT-06, PRT-07, PRT-08 | e2e, a11y | FULL | — |
| GOVANL-REQ-34 | E06-L03 | P0 | 231.3 | INV-01, INV-02, INV-03, INV-04, INV-05, INV-06 | integration, e2e, perf, security | FULL | — |
| GOVANL-REQ-35 | E06-L04 | P0 | 231.3 | INV-01, INV-02, INV-03, INV-04, INV-05, INV-06 | integration, e2e, perf, security | FULL | — |
| GOVANL-REQ-36 | E06-L05 | P0 | 231.3 | INV-01, INV-02, INV-03, INV-04, INV-05, INV-06 | integration, e2e, perf, security | FULL | — |
| GOVANL-REQ-37 | E07-L01 | P1 | 232.1 | PGG-01, PGG-02, PGG-03, PGG-04 | integration, e2e, security | FULL | — |
| GOVANL-REQ-38 | E07-L02 | P1 | 232.1 | PGG-01, PGG-02, PGG-03, PGG-04 | integration, e2e, security | FULL | — |
| GOVANL-REQ-39 | E07-L02 | P1 | 232.1 | PGG-01, PGG-02, PGG-03, PGG-04 | integration, e2e, security | FULL | — |
| GOVANL-REQ-40 | E07-L03 | P1 | 232.1 | PGG-01, PGG-02, PGG-03, PGG-04 | integration, e2e, security | FULL | — |
| GOVANL-REQ-41 | E08-L01 | P0 | 233.1 | HUB-01, HUB-02, HUB-03, HUB-04, HUB-05 | e2e, security, chaos | FULL | — |
| GOVANL-REQ-42 | E08-L02 | P0 | 233.1 | HUB-01, HUB-02, HUB-03, HUB-04, HUB-05 | e2e, security, chaos | FULL | — |
| GOVANL-REQ-43 | E08-L03 | P0 | 233.1 | HUB-01, HUB-02, HUB-03, HUB-04, HUB-05 | e2e, security, chaos | FULL | — |
| GOVANL-REQ-44 | E08-L04 | P0 | 233.2 | APP-01, APP-02, APP-03, APP-04 | e2e, security, a11y | FULL | — |
| GOVANL-REQ-45 | E08-L05 | P0 | 233.2 | APP-01, APP-02, APP-03, APP-04 | e2e, security, a11y | FULL | — |
| GOVANL-REQ-46 | E08-L06 | P0 | 233.3 | GIT-01, GIT-02, GIT-03 | integration, contract, e2e | FULL | — |
| GOVANL-REQ-47 | E08-L06 | P0 | 233.3 | GIT-01, GIT-02, GIT-03 | integration, contract, e2e | FULL | — |
| GOVANL-REQ-48 | E08-L07 | P1 | 233.4 | NEB-04, NEB-05, NEB-06 | e2e, chaos | FULL | — |
| GOVANL-REQ-49 | E09-L01 | P0 | 234.1 | AFL-01, AFL-02, AFL-03, AFL-04, AFL-05 | integration, contract, e2e, security | FULL | — |
| GOVANL-REQ-50 | E09-L02 | P0 | 234.1 | AFL-01, AFL-02, AFL-03, AFL-04, AFL-05 | integration, contract, e2e, security | FULL | — |
| GOVANL-REQ-51 | E09-L03 | P0 | 234.1 | AFL-01, AFL-02, AFL-03, AFL-04, AFL-05 | integration, contract, e2e, security | FULL | — |
| GOVANL-REQ-52 | E09-L03 | P0 | 234.1 | AFL-01, AFL-02, AFL-03, AFL-04, AFL-05 | integration, contract, e2e, security | FULL | — |
| GOVANL-REQ-53 | E09-L04 | P0 | 234.2 | LIN-01, LIN-02, LIN-03 | integration, e2e | FULL | — |
| GOVANL-REQ-54 | E09-L05 | P2 | 234.3 | LIN-04, LIN-05, LIN-06 | integration | FULL | — |
| GOVANL-REQ-55 | E09-L06 | P0 | 234.4 | AFL-06, AFL-07, AFL-08 | integration, contract, security | FULL | — |
| GOVANL-REQ-56 | E09-L07 | P0 | 234.4 | AFL-06, AFL-07, AFL-08 | integration, contract, security | FULL | — |
| GOVANL-REQ-57 | E10-L01 | P1 | 235.1 | ASP-01, ASP-02, ASP-03, ASP-04, ASP-05 | integration, contract | FULL | — |
| GOVANL-REQ-58 | E10-L02 | P1 | 235.1 | ASP-01, ASP-02, ASP-03, ASP-04, ASP-05 | integration, contract | FULL | — |
| GOVANL-REQ-59 | E10-L03 | P1 | 235.1 | ASP-01, ASP-02, ASP-03, ASP-04, ASP-05 | integration, contract | FULL | — |
| GOVANL-REQ-60 | E10-L04 | P1 | 235.1 | ASP-01, ASP-02, ASP-03, ASP-04, ASP-05 | integration, contract | FULL | — |
| GOVANL-REQ-61 | E11-L01 | P0 | 236.1 | SST-01, SST-02, SST-03, SST-04, SST-05 | contract, e2e, perf, security | FULL | — |
| GOVANL-REQ-62 | E11-L02 | P0 | 236.1 | SST-01, SST-02, SST-03, SST-04, SST-05 | contract, e2e, perf, security | FULL | — |
| GOVANL-REQ-63 | E11-L03 | P0 | 236.1 | SST-01, SST-02, SST-03, SST-04, SST-05 | contract, e2e, perf, security | FULL | — |
| GOVANL-REQ-64 | E12-L01 | P2 | 237.1 | FRM-01, FRM-02 | integration, security | FULL | — |
| GOVANL-REQ-65 | E13-L01 | P2 | 238.1 | PRV-01, ADM-08 | e2e, admission | FULL | — |
| GOVANL-REQ-66 | E13-L02 | P2 | 238.1 | PRV-01, ADM-08 | e2e, admission | FULL | — |
| GOVANL-REQ-67 | E14-L01 | P0 | 239.1 | DSK-01, DSK-02, DSK-03 | contract | FULL | — |
| GOVANL-REQ-68 | E14-L01 | P0 | 239.1 | DSK-01, DSK-02, DSK-03 | contract | FULL | — |
| GOVANL-REQ-69 | E14-L02 | P0 | 239.1 | DSK-01, DSK-02, DSK-03 | contract | FULL | — |
| GOVANL-REQ-70 | E14-L03 | P0 | 239.2 | DSK-04, DSK-05, DSK-06, DSK-07, DSK-08 | integration, e2e, security | FULL | — |
| GOVANL-REQ-71 | E14-L04 | P0 | 239.3 | DSK-09, DSK-10, DSK-11 | integration | FULL | — |
| GOVANL-REQ-72 | E14-L04 | P0 | 239.3 | DSK-09, DSK-10, DSK-11 | integration | FULL | — |
| GOVANL-REQ-73 | E14-L05 | P0 | 239.4 | DSK-12, DSK-13, DSK-14 | integration, contract, e2e | FULL | — |
| GOVANL-REQ-74 | E14-L05 | P0 | 239.4 | DSK-12, DSK-13, DSK-14 | integration, contract, e2e | FULL | — |
| GOVANL-REQ-75 | E14-L06 | P0 | 239.5 | DSK-15, DSK-16, DSK-17, DSK-18 | e2e, security | FULL | — |
| GOVANL-REQ-76 | E14-L07 | P0 | 239.6 | DSK-19, DSK-20, DSK-21, DSK-22 | integration | FULL | — |
| GOVANL-REQ-77 | E14-L08 | P0 | 239.7 | DSK-23, DSK-24, DSK-25 | unit, integration, perf | FULL | — |
| GOVANL-REQ-78 | E14-L08 | P0 | 239.7 | DSK-23, DSK-24, DSK-25 | unit, integration, perf | FULL | — |
| GOVANL-REQ-79 | E14-L09 | P1 | 239.8 | DSK-26, DSK-27 | contract | FULL | — |
| GOVANL-REQ-80 | E06-L06 | P0 | 231.1 | PRT-09, PRT-10 | security | FULL | — |
| GOVANL-REQ-81 | E06-L07 | P0 | 231.1 | PRT-09, PRT-10 | security | FULL | — |
| GOVANL-REQ-82 | E06-L08 | P1 | 231.1 | PRT-11, PRT-12 | security | FULL | — |
| GOVANL-REQ-83 | E01-L08 | P0 | 226.6, 226.5 | SUP-16, SUP-17, SUP-18, SUP-19 | contract | FULL | — |
| GOVANL-REQ-84 | E02-L10 | P0 | 227.6 | HAR-11, HAR-12 | integration, e2e | FULL | — |
| GOVANL-REQ-85 | E02-L11 | P1 | 227.6 | HAR-13 | contract | FULL | — |
| GOVANL-REQ-86 | E02-L12 | P1 | 227.6 | HAR-13 | contract | FULL | — |
| GOVANL-REQ-87 | E11-L04 | P0 | 236.2 | SST-06, SST-07 | contract | FULL | — |
| GOVANL-REQ-88 | E01-L09 | P1 | 226.6 | SUP-20 | contract | FULL | — |

## Scenarios by level

| Level | Scenarios |
| --- | --- |
| unit | 6 |
| integration | 46 |
| contract | 32 |
| e2e | 27 |
| perf | 3 |
| security | 26 |
| a11y | 3 |
| chaos | 5 |
| admission | 7 |

## Journeys

| Journey | Feature files |
| --- | --- |
| UJ-1 | portal_oidc_login.feature |
| UJ-2 | jupyterhub_spawn.feature, notebook_git.feature, pg_git_remote.feature |
| UJ-3 | jhub_apps_launch.feature |
| UJ-4 | airflow_autosys_trigger.feature, autosys_proxy.feature, lineage.feature |
| UJ-5 | superset_dashboard.feature |
| UJ-6 | package_inventory.feature |
| UJ-7 | frames.feature, skillsctl_device_login.feature |
| UJ-8 | provenance_report.feature |
| UJ-9 | platform_admission.feature, supply_chain.feature, test_harness.feature |
| UJ-10 | overlay_contract.feature |
| UJ-11 | channel_registry.feature, gateway.feature, nebi_catalogue.feature |
| UJ-12 | desktop_profile.feature |

## Findings

- None: every line has a Story, and every check's named Story covers its line.

## Re-run after the build

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN acceptance -- --target microshift -m "P0 or P1 or P2" --junitxml .reports/g3/junit.xml
# then bmad-tea-trace, Create mode, headless, oracle = this PRD, results = .reports/<run>/junit.xml
```
