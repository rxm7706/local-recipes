---
title: "NFR assessment (planning stage): pyforge-governed-analytics"
status: draft
created: "2026-12-28"
updated: "2026-12-28"
produced_by: "bmad-tea-nfr (Murat), headless, planning-stage: evidence plan, no implementation evidence yet"
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/threat-model.md
---

# NFR assessment (planning stage)

`bmad-tea-nfr` audits evidence, and none exists before a build. So this assessment grades the **design and its evidence plan** for each
NFR, and says what evidence will turn each into PASS. Status: **PASS-plan** (design and check are sufficient), **CONCERNS** (a gap or
an owed decision), **FAIL** (none).

| NFR | Threshold | Design | Evidence planned | Status |
|---|---|---|---|---|
| NFR-1 Security | INV-1, INV-5, INV-11; TLS; group check on every route; CSRF; 12-hour session | pyforge-governed-analytics:AD-2, pyforge-governed-analytics:AD-4, pyforge-governed-analytics:AD-18, threat model T-1..T-24 | admission tier; `@security` scenarios (26); ZAP baseline per route; warden and image scans; PRT-09 to PRT-12 | PASS-plan |
| NFR-2 Availability | no session drop on hub restart; 99.5% business hours | pyforge-governed-analytics:AD-9 split CHP | HUB-03 chaos; uptime probes in the estate | CONCERNS — the 99.5% target needs the estate's monitoring to measure (operator) |
| NFR-3 Performance | spawn P95 ≤ 300 s; portal ≤ 1.5 s; trigger ≤ 2 s; inventory ≤ 3 s at 500 pods | pyforge-governed-analytics:AD-7 slim images; inventory reads health ports | HUB-01 timing; INV-06; k6 nightly | CONCERNS — warm-node pre-pull is an operator choice; cold spawns measured separately |
| NFR-4 Capacity | 50 notebook users; 200 DAG runs/day | quotas in overlay | k6 profile; Airflow load DAG | CONCERNS — capacity is an assumption until the pilot measures |
| NFR-5 Supply chain | every package from a lock; floors; OKR-6; licence, vulnerability and static scans | pyforge-governed-analytics:AD-5, pyforge-governed-analytics:AD-7, pyforge-governed-analytics:AD-17, pyforge-governed-analytics:AD-22 | SUP-01..08, SUP-16..19; lock audit | PASS-plan |
| NFR-6 Observability | health and metrics on every service; audit 1 year | consistency conventions | integration probes; log assertions | CONCERNS — retention owner unnamed (operator) |
| NFR-7 Accessibility | WCAG 2.2 AA portal and theme | UX system tokens and patterns | PRT-04, PRT-08, APP-04 axe scans | PASS-plan |
| NFR-8 Auditability | lineage per task; manifest per pod; flag changes logged | pyforge-governed-analytics:AD-19, pyforge-governed-analytics:AD-24 | LIN-01, LIN-03; INV-01; admin audit | PASS-plan |
| NFR-9 Recoverability | redeploy ≤ 4 h | zero-Helm manifests | Story 227.6 DR rehearsal, or a dated record of why it waits | CONCERNS — rehearsal needs an estate window (operator) |
| NFR-10 Portability | OKR-7 = 0 lines outside the overlay | pyforge-governed-analytics:AD-16 | OVL-01..04; reference overlay in CI | PASS-plan |
| NFR-11 Test quality | suite ≤ 30 min; flake ≤ 2%; all tagged | pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14 | HAR-02, HAR-04; nightly flake report | PASS-plan |
| NFR-12 Data protection | outputs stripped; email verified | pyforge-governed-analytics:AD-11, pyforge-governed-analytics:AD-2 | GIT-02, HUB-04 | PASS-plan |
| NFR-13 Desktop footprint | ≤ 8 GB all services + one notebook; ≤ 4 GB portal + hub | pyforge-governed-analytics:AD-27 (one env per service, LocalExecutor parallelism 2, sync Superset) | DSK-24 probe in the `desktop` CI job | CONCERNS — the 4.2 GB figure is the lead's estimate (research Q9) until DSK-24 measures it |
| NFR-14 Desktop platforms | Linux, macOS native; Windows via WSL2 | pyforge-governed-analytics:AD-25; JupyterHub and Airflow refuse native Windows | `desktop` CI job on Linux and macOS; guide checklist for WSL2 (DSK-27) | CONCERNS — no WSL2 runner in CI; WSL2 is checked by hand per release, and a macOS runner is an operator call |

**Gate.** No FAIL; seven CONCERNS (two added by operator steer 5), each an operator-owned measurement or decision listed in the ready-to-build file. The NFR gate for
release (G4) requires each CONCERNS to have its evidence or a recorded acceptance.
