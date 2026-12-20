---
title: "36.2: The OT board and the staged-recipes PRs fill on opt-in"
type: feature
ticket: 2
created: '2026-10-18'
status: done
baseline_revision: '24581b35b8'
flag:
  key: pyforge.atlas.identity_live_sources        # new; minted by this story
  provider: openfeature-file                      # the one tree, src/platform/config/flags.json (canopy:AD-11)
  default: {production: off, staging: off, dev: on}   # per-env values through src/platform/config/flag-overlays.json
  scope: global                                   # v1 is global only
  fallback: 'both stores keep the path before this story: no fetcher, last-good under a stale marker'
  cleanup: 90 days after ON in every environment (spec-feature-flag-governance Q4)
review_loop_iteration: 8
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-vcs-and-registry-fetches-cover-the-full-universe/tickets/story-one-opt-in-switch-and-github-authenticates-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/archive-v6/epics.md
  - docs/reference/story-spec-flag-block.md
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/identity_sources.py
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `ot_project_1_board_raw` (the OT project board, GraphQL) and
`discovery_staged_recipes_prs_raw` (the staged-recipes PR list, REST) are built with no fetcher, so
`identity_packages_primary` lacks its board and staged-PR sources and the identity exports and inventory priorities
lack their rows. Both stores accept `credentials: github_token` and never use it.

**Approach:**
1. **A credentialed live refresher for each.** With `pyforge.atlas.identity_live_sources` on, each store builds its
   own refresher at the moment of the refresh: Story 35.1's `github_auth` (the switch, a usable token, https to
   `api.github.com`). The board POSTs its GraphQL query through `APIDataset.save` (Story 35.1's route); the PR list
   GETs each page and each open PR's files. Without the switch or a token the refresher fails with the reason, so the
   store keeps last-good under a marker that names it, and nothing is sent.
   - The board is GraphQL, which GitHub serves only to an authenticated caller; the PR list is about 300 pages,
     beyond GitHub's 60 unauthenticated requests an hour.
2. **One pagination for both fetchers:** `_do_refresh` takes the fetcher as an argument, so the injected fetcher
   (tests) and the live one share it.
3. **A pagination stopped part-way is honest** (`_HonestPagination`, AD-13). Story 21.x kept the pages read before a
   failure and cleared the marker; with a live fetch that let one 502 replace 20,000 PRs with 100, silently.
   - A page answered 502, 503 or 504 is asked again (`max_retries`).
   - A failure part-way, with a store already written, fails the refresh: last-good is kept. With none, the pages
     read are written. Either way the marker names the page and the status, never the exception's text.
   - A 401, 403 or 429 stops every later request (Story 35.1's stop statuses): on the list, no files request goes
     out; on a PR's files, none after it. Ten PRs in a row whose files fail stop the files requests too.
   - A PR whose files are not read keeps its last-good file paths, so a refusal never empties the column.
   - A store whose last refresh stopped short (a board, list or files stop) is due again at once: inside its cadence
     it would otherwise read as fresh and its marker be cleared. A run that cannot fetch keeps the stop first in the
     marker. A count of files failures short of a stop is a one-run notice: the next refresh inside the cadence
     clears it and reads nothing again.
   - The first page's failure names its status or the GraphQL error.
4. **The caps cover the whole history.** The PR list reads up to 500 pages (Story 21.x: 200, which stopped at PR
   #14,827) and the files of up to 2,000 open PRs (500, of 1,222 open); about 1,600 requests, inside GitHub's 5,000
   an hour.
5. **Flag.** `pyforge.atlas.identity_live_sources` (dev on, staging and production off); the atlas suite pins it off.

Ledger key: `36-2-the-ot-board-and-the-staged-recipes-prs-fill-on-opt-in`.
Type / Effort / Deps: feature / M / Story 35.1 (the switch, bearer auth, the POST route), Story 34.6 (the public
identity sources).

### Living CAP citations

- **`spec-pyforge-atlas` ATLAS-CAP-67** (FR-75).
- **AD-2**, **AD-11** (attended, credentialed runs; the operator ruled 2026-10-18 that this story's live verification
  may set the switch, with the `gh` CLI's token).

## Acceptance Criteria

- **AC1 — The board.** Under the flag, the switch and a token: a bearer GraphQL POST per page; its issues land.
- **AC2 — The PRs.** Under the same: a bearer GET per page and per open PR's files; the PRs land.
- **AC3 — Nothing sent otherwise.** No switch, no token (a stub pair included), or another host: nothing sent, last-good
  under a marker that names why, never the token. Flag off: no live refresher.
- **AC3b — A stopped pagination never hides.** A failure part-way keeps a fuller last-good; a refusal stops the files
  requests; the marker names the page and the status; a 5xx page is asked again.
- **AC4 — Flag.** Registered in the flag tree, its overlays, pyforge-core's and the platform's tables; tested in both
  states; the real reader tested against a tree.
- **AC5 — Live.** See Verification: `identity_packages_primary` holds rows from each `identity_source` and carries the
  board's issue URLs and the PRs' URLs; `identity_complete_export` and `inventory_priority_assignments` hold rows.
- **AC6 — Gates.** `pyforge-atlas-test`, `kedro-catalog-check`, the coverage gate, `lint-types` (and mypy in
  `pyforge-foundry-full`), `flag-gate-check`; governing Specs reconciled and stamped scoped.

## Verification

- Unit, from the repo root: `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_identity_live_sources.py`.
- **Live, recorded 2026-10-18,** on a scratch data root (dev, flag on), with `PYFORGE_ATLAS_CREDENTIALED=1` and the
  `gh` CLI's token through a scratch `--env verify` (operator ruling); no token in any log:
  - First run, at the caps of Story 21.x: `--pipelines upstream_discovery --nodes refresh_ot_board,refresh_staged_recipes_prs,build_identity_packages_primary`
    (12 min) exit 0, no marker. The board: 9,814 issues (5,337 open, 4,477 closed). The PRs: 20,000 (1,222 open),
    numbers 14,827 to 35,250, files for 500 open PRs.
  - After review round 1, with the caps lifted: `--nodes refresh_staged_recipes_prs,build_identity_packages_primary`
    (19 min) exit 0, no marker. The PRs: 34,081, numbers 1 to 35,251 (the whole history), 1,223 open, files for
    1,222.
  - **`identity_packages_primary`:** 9,075 rows (8,204 `ot-board`, 868 `purl-associator`, 3 `inventory`);
    9,057 carry an OT issue URL and 3,858 a staged-recipes PR URL (2,129 at the old caps).
  - **Downstream,** `--pipelines derived_artifacts` with no switch exit 0: `identity_complete_export` 9,075 rows
    (3,858 with a PR URL), `inventory_priority_assignments` 9,075 rows. Every priority is P10: this root has no JFrog
    consumption.
  - The legacy identity script is retired, so there is no same-day oracle.

## Boundaries & Constraints

**Never:** a credential without the switch; a token in a log, a row or a marker; a test that reaches the network.

**Residual risk:**
- **The operator's own runs** need a real `github_token` in `conf/local/credentials.yml` (Story 35.1's README row).
- **The caps are a ceiling:** 50,000 PRs and 2,000 open PRs' files. Past them the run logs the cap; the feedstock URL
  and the conda PURL outrank a staged PR downstream (`identity_gist.py`, `derived_artifacts/nodes.py`).
- **The rate budget is shared:** about 1,600 requests a run (2,500 at the caps) against 5,000 an hour, but the `gh`
  token is the operator's, used by every other tool too; a refusal stops the run and keeps last-good.

## I/O & Edge-Case Matrix

| Situation | Before | After (flag on) |
|---|---|---|
| Switch and token | no fetch; stale | the board and the PRs fetch with the bearer |
| No switch | no fetch; "no refresher wired" | no fetch; the marker names the switch |
| A stub `[user, password]` credential | — | no fetch; "no github_token" |
| Flag off | no fetch | no fetch (unchanged) |

</intent-contract>

## Binding

- Parent Spec capability: `spec-pyforge-atlas` ATLAS-CAP-67 (FR-75), a feature.
- Dream: `docs/dreams/pyforge-atlas.md` § *Realization log*, 2026-10-18 (atlas fills its own data).
- Epic 36 / Story 36.2 in `planning-artifacts/epics.md`.

## Spec Change Log

- 2026-10-18: written with the implementation (branch `atlas-36-2-identity-sources`, cut from `main` at `24581b35b8`).
- 2026-10-21, review round 8 (PASS), should-fix applied: Kedro telemetry still looked up `heapanalytics.com` from
  two tests (`_copy_kedro_project` copied the project without its `.telemetry`, so Kedro assumed consent; before round
  7's guard the event could be sent). The copy now keeps `.telemetry`, the session sets `KEDRO_DISABLE_TELEMETRY` and
  `DO_NOT_TRACK`, and the guard also refuses name lookups of anything but `localhost` or a loopback address. The guard
  test now checks the guard is in place before it tries anything (a broken guard sends nothing), and pins `connect_ex`
  and a host name. Not covered, as the conftest says: subprocesses, C-level sockets, UDP without a connect, and the
  task's second pytest run (`tests/packaging`, `scripts/tests`), which does not load the atlas conftest.
- 2026-10-21, review round 7 (PASS), should-fix applied:
  - A run that wrote nothing and also carried a notice dropped the base's "write failed": the marker now names both
    (`<notice>; write failed: ...`), behind any stop it did not lift. The base's "refresh failed: RuntimeError: <stop>"
    is not repeated beside the stop it wraps.
  - The redundant same-stop check is gone; the same stop twice, and a marker that is not a stop, are each pinned.
  - The reviewer's probe reached the network once: a `monkeypatch.undo()` lifted the fake transport while the switch
    was on, and one GET with the test file's fake token went to `api.github.com` (401). `tests/conftest.py` now refuses
    every non-loopback connect for the whole session, installed outside any `monkeypatch`, so undoing a test's patches
    cannot lift it; a test pins it. The atlas suite (2,774 tests, unit and integration) passes under it.
- 2026-10-21, review round 6 (FAIL), fixed:
  - B1: a run that fetched, got a PR-files failure and then failed to write wrote its one-run notice over the stop
    (and over the base's "write failed"), and the next save inside the cadence cleared it, so a short store read
    fresh. `save` now decides from the base's own marker (cleared exactly when the store is written): a run that wrote
    nothing keeps the stop first, followed by its notice or the base's reason, and a new stop replaces it.
  - Should-fix: the stop no longer depends on the store's mtime changing (a coarse clock kept a false stop); a test
    pins that the "(since then: ...)" text never grows.
  - Nits: the flag-off case, a stop after a stop with nothing written, and a refusal on the tenth failure in a row
    are each pinned.
- 2026-10-19, review round 5 (FAIL), fixed:
  - B1: a run that cannot fetch (no switch, the flag off) wrote its own marker over a stop, and the next save inside
    the cadence cleared it; a stop now stays first in the marker until a run writes the store ("<stop> (since then:
    <reason>)").
  - Should-fix: the breaker fires at the failure that reaches ten, so ten failures that end the run still stop; the
    board's GraphQL-error and unparseable stops are tested as stop markers.
  - Nits: the board budget pinned at 1,200 s; the caps pinned.
- 2026-10-19, review round 4 (FAIL, tests only), fixed:
  - B1: each of the three stop markers (board, list, files) is tested to bring the next refresh forward.
  - Should-fix: the files-failures count is a one-run notice, said so in Approach 3 and tested.
  - Nits: the count is kept beside an earlier stop reason; "1 PR"; the notice no longer claims last-good paths a PR
    never had; the identity budgets are pinned by a test.
- 2026-10-19, review round 3 (FAIL, tests only), fixed:
  - B1: a test that the reasons add up in the marker. B2: a test that a clean store inside its cadence sends nothing.
  - Should-fix: the Dagster budgets match the measured runs (`refresh_staged_recipes_prs` 2,400 s, 19 min live;
    `refresh_ot_board` 1,200 s, part of a 12 min run); a test that scattered files failures never trip the
    ten-in-a-row breaker.
  - Nits: only this mixin's own stop markers bring a refresh forward (a flag-off or offline marker behaves as
    before); files failures short of the breaker are counted in the marker; the stale comment corrected.
- 2026-10-19, review round 2 (FAIL), fixed:
  - B1: the PR list's part-way tests (a fuller last-good kept; with no store, the pages read written).
  - B2: a store that stopped short is due again at once (`_HonestPagination._refresh_due`), so its marker never
    clears inside the cadence.
  - Should-fix: a refusal on the list sends no files request and the reasons add up in the marker; a PR whose files
    are not read keeps its last-good paths; 401 and 403 tested as well as 429; a log test that fails if the text or
    URL reaches it; the per-save reset tested; stale docstrings corrected.
  - Nits: ten files failures in a row stop the files requests; the shared rate budget is a residual risk.
- 2026-10-18, review round 1 (FAIL), fixed:
  - B1: `spec-pyforge-marshal` co-governs `pyforge-core/tests/unit/test_flags.py`; reconciled and stamped.
  - B2: a failure part-way replaced a fuller store and cleared the marker; `_HonestPagination` (Approach 3).
  - Should-fix: a refusal stops the files requests; the marker names the status; logs carry the status, never the
    exception's text; tests for the cursor, an open PR's files, another host and plain http, the timeouts, a 5xx
    asked again, the default; the caps lifted (Approach 4) rather than deferred.
  - Nit: the epics Surface line drops `conf/base/catalog.yml`: the catalog already declares `credentials:
    github_token` for both stores, so it did not change.

## Criteria from v6 epics.md (Story 36.2)

As the identity pipeline,
I want the OT project board and the staged-recipes PR list fetched with `github_token` under the opt-in,
So that `identity_packages_primary`, the identity exports and the inventory priorities fill.

**Type:** feature • **Effort:** M • **Deps:** 35.1, 34.6 • **FR/AD:** spec-pyforge-atlas ATLAS-CAP-67 (FR-75) • AD-2, AD-11
**Flag:** `pyforge.atlas.identity_live_sources`
**Surface:** `datasets/identity_sources.py` (`OTBoardDataset`, `StagedRecipesPRDataset`: their credentialed refreshers), flag registration, tests
**Given** both datasets are constructed with no `fetcher`
**When** a credentialed run reaches them with the flag on
**Then** `identity_packages_primary` holds rows from each `identity_source`, and `identity_complete_export` and `inventory_priority_assignments` hold rows; without the opt-in no request carries a credential
**Status:** done

## Covers (v7 ids)

Added 2026-12-18 by atlas Story 58.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `ATLAS-REQ-75` (FR-75). Restored on the evidence of `archive-v6/epics.md` line 2776: spec-pyforge-atlas CAP-67 (FR-75).
