---
title: "Playwright spec: Provenance report"
status: draft
created: "2026-12-28"
feature: ../features/provenance_report.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: Provenance report

Journey UJ-8. The scenario text in `../features/provenance_report.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: ProvenancePage.
- Entry: `https://provenance.<domain>/` (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - workload rows by role `row`

## Fixtures

- `target` (`ci` | `microshift` | `deployed`), `base_url`, `browser_context` with a fresh storage state per scenario.
- `login_browser(user)`, `device_login(user)`, `client_token(client)` (pyforge-governed-analytics:AD-15); users `ga-ds`, `ga-ds2`, `ga-de`, `ga-bi`, `ga-ops`, `ga-none`.
- `flag(key, state)` sets a django-waffle switch or an environment flag through the admin API on `ci`/`microshift`; on `deployed` it only reads the state and skips scenarios whose state differs.
- `axe(page)` runs axe-playwright-python with WCAG 2.2 AA rules and fails on serious or critical findings.
- On failure: trace, screenshot and HAR kept in the run's report folder.

## Scenarios

| Id | Story | Tags | Targets |
|---|---|---|---|
| PRV-01 | 238.1 | `@P2 @e2e` | ci, microshift, deployed, local |

### PRV-01 — Each workload's provenance is reported

- **Arrange:** the collector in platform-core.
- **Act:** ga-ops opens the provenance page.
- **Assert:** each workload shows its image digest, manifest and lineage pointer.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.
