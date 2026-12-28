---
title: "Playwright spec: Notebook version control"
status: draft
created: "2026-12-28"
feature: ../features/notebook_git.feature
produced_by: "bmad-tea-automate (Murat), spec output only; no implementation"
---

# Playwright spec: Notebook version control

Journey UJ-2. The scenario text in `../features/notebook_git.feature` binds; this file says how a pytest-playwright step implementation drives and observes it. Stack, tags and targets: architecture spine pyforge-governed-analytics:AD-13, pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15.

## Page objects and locators

- Page objects: JupyterLab, GitPanel.
- Entry: `https://jupyter.<domain>/user/<name>/lab` (base URL from `--base-url`; the overlay supplies the domain).
- Locators, by the UX selector contract and roles only (no CSS paths, no XPath):
  - git panel by role `tab` name `Git`
  - commit box by role `textbox` name `Summary`

## Fixtures

- `target` (`ci` | `microshift` | `deployed`), `base_url`, `browser_context` with a fresh storage state per scenario.
- `login_browser(user)`, `device_login(user)`, `client_token(client)` (pyforge-governed-analytics:AD-15); users `ga-ds`, `ga-ds2`, `ga-de`, `ga-bi`, `ga-ops`, `ga-none`.
- `flag(key, state)` sets a django-waffle switch or an environment flag through the admin API on `ci`/`microshift`; on `deployed` it only reads the state and skips scenarios whose state differs.
- `axe(page)` runs axe-playwright-python with WCAG 2.2 AA rules and fails on serious or critical findings.
- On failure: trace, screenshot and HAR kept in the run's report folder.

## Scenarios

| Id | Story | Tags | Targets |
|---|---|---|---|
| GIT-01 | 233.3 | `@P1 @contract @ci_only` | ci |
| GIT-02 | 233.3 | `@P0 @integration` | ci, microshift, deployed, local |
| GIT-03 | 233.3 | `@P1 @e2e @deployed_only @mutating` | deployed (needs `--allow-mutation`) |

### GIT-01 — The git tools are in every user image

- **Arrange:** the singleuser image.
- **Act:** its manifest is read.
- **Assert:** jupyterlab-git, nbdime and nbstripout are listed.

### GIT-02 — A commit carries no cell output

- **Arrange:** a notebook with outputs in a repository in ga-ds's server.
- **Act:** ga-ds commits it.
- **Assert:** the committed file has no outputs.

### GIT-03 — A notebook is pushed to GitHub Enterprise from JupyterLab

- **Arrange:** a test repository on GitHub Enterprise.
- **Act:** ga-ds pushes from the jupyterlab-git panel.
- **Assert:** the commit is on the remote.
- **Timing:** record navigation timings in the report; a `@perf` assertion uses P95 over the nightly runs.
