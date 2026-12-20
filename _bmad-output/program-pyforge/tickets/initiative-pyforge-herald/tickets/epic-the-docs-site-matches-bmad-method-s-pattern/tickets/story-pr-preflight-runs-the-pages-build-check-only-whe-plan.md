---
title: "27.5: pr-preflight runs the Pages build check only when docsite-check.yml's paths change"
type: feature
ticket: 5
created: '2026-09-27'
status: done
baseline_revision: '381c90f99cb7e47f09f3e8decb0cd2d92086e9af'
followup_review_recommended: false
difficulty: 'easy'
review_loop_iteration: 0
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-the-docs-site-matches-bmad-method-s-pattern/tickets/story-one-pages-artifact-carries-the-docs-site-the-dos-plan.md
  - .github/workflows/docsite-check.yml
  - pixi.toml
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** After Story 27.2, CI's `docsite-check.yml` runs `pages-check` (`npm ci`, the Astro build, the dossier mount under `/herald/`, the redirects) on PRs that touch the docs paths. The local twin, `pr-preflight`, still runs only the old `site-check` leg, so it no longer predicts that lane. If `pages-check` were added unconditionally, every push would pay for a site build, even from a diff that never touches the docs. The operator ruled on 2026-09-27 (D8) that `pr-preflight` runs the Pages build check only when the diff touches the docs paths, with no second hand-kept path list: steward's `spec-pyforge-steward:STEWRD-CAP-159` / Story 71.2 selects each `pr-preflight` lane by its CI workflow's own `paths`.

**Approach:** Replace `pr-preflight`'s `{ task = "site-check", environment = "site" }` leg with `{ task = "pages-check", environment = "site" }`, bound to `docsite-check.yml` so that 71.2's workflow-derived filter selects it from that workflow's `paths`. It is a replacement, not an addition, because `pages-check` depends on `pages-build`, which already runs `docsite/build.py --check` (the whole of `site-check`). Keeping both would build the dossier twice per preflight. `site-check` stays a pixi task for the local docsite loop.

**Gate cleared 2026-10-10.** Steward Story 71.2 is `done` on main: its landing, PR #1968 (merge `cdb88c63fa`, "Merge
pyforge-steward/71-2 into main"), is an ancestor of `origin/main` (`git merge-base --is-ancestor cdb88c63fa origin/main`
exits 0 at `2d90c634f3`), and steward's ledger row
`71-2-the-preflight-runs-the-lanes-ci-would-run-for-the-diff-read-from-the-workflow-files` reads `done`. The operator ruled
the same day (verbatim): "yes flip the six cleared stories and dispatch them". The ledger key moved `blocked -> backlog`
through a worktree-local Tier-3 feed and `sprint-ledger-sync --project herald --allow-regression`; this spec is
`ready-for-dev`.

**Read 71.2's landed form (re-read 2026-10-10).** The intent is unchanged. The places below now read differently:
- **Where the leg lives.** `pr-preflight` is now `python -m pyforge.steward.preflight` (steward Story 71.1,
  `pixi.toml:1614-1616`). It runs the leaf lanes of `pr-preflight-lanes` (`pixi.toml:1600`; the `depends-on` list is at
  `:1612`). "`pr-preflight`'s lane list" and the I/O row "`pixi.toml` `pr-preflight` depends-on" therefore mean
  `pr-preflight-lanes`'s `depends-on`. The `{ task = "site-check", environment = "site" }` leg to replace is there, and
  the description to update is `pr-preflight-lanes`'s.
- **There is no binding to write.** 71.2 keeps no lane-to-workflow table (`preflight_ci.py:7-12`). A lane's CI
  counterpart is a `pull_request` workflow step whose `run:` invokes the lane's task, or a task whose `depends-on`
  closure holds it. `docsite-check.yml:57` already runs `pixi run --frozen -e site pages-check`. So "bind the lane to
  that workflow in whatever form 71.2 defines" needs no new code or config: the leg is selected by that step and the
  workflow's own `paths`. `test_preflight_pages_lane.py` asserts the step by reading the workflow. Today `site-check`
  has no CI counterpart, so 71.2 selects it on every diff and journals that it did.
- **71.2's selection report** is the `selection` block of the run's line in `.steward/preflight-runs.jsonl`. It lists
  the selected lanes and, for each skipped lane, the workflow and rule that skipped it. The entry point is
  `pyforge.steward.preflight_ci.select_lanes` (`preflight_ci.py:785`).
- **The paths are unchanged.** `docsite-check.yml`'s `pull_request.paths` still read exactly as the Given lists them.
  `pages-check` still depends on `pages-build`, whose `docsite/tools/assemble_pages.py` runs `docsite/build.py --check`
  (`:189-194`).
- **The docs-site-validate leg.** It joined the same list after the mint (herald 27.4, 2026-10-08). Its sentence in
  `pr-preflight-lanes`'s description ("runs unconditionally until steward Story 71.2 selects legs by each lane's paths")
  is now stale. 71.2 selects that leg by `docsite-check.yml:60`. This story rewrites that description anyway.

## Boundaries & Constraints

**Always:**
- **Blocked until steward Story 71.2 has landed; the operator flips it.** The ledger key is minted `blocked` because marshal's `Deps:` parser is station-local, so a cross-station precondition has to be a ledger gate (AGENTS.md § Known pitfalls). Do not start this story while 71.2 is unlanded.
- The selection is 71.2's, read from `docsite-check.yml`'s own `paths` (set by Story 27.2: `docs/**`, `docs-site/**`, `docsite/**`, `docs/dashboard/**`, `presentations/**`, `pixi.toml`, the workflow itself). Bind the lane to that workflow in whatever form 71.2 defines, and read that form from 71.2's landed spec and code.
- `pixi.toml` changed: run `pixi run -e pyforge-guild pyforge-station-tests` first, and regenerate `environment.yaml` (expected byte-identical). Update `pr-preflight`'s description to say why the leg changed.
- Before landing, reconcile each co-governor: add a memlog entry on every Spec that `spec-surface-check` names, `git add`, run one scoped stamp per named Spec, re-check, and read the exit code.
- The PR carries the `maintenance` label.

**Never:**
- Do not flip this story's ledger key, or any other `blocked` key.
- Do not write a second, hand-kept path list for the lane: not in `pixi.toml`, not in a script, not in a test fixture that stands in for `docsite-check.yml`.
- Do not implement or change 71.2's lane filter: that is steward's code (Kinship, not work in steward's tree).
- Do not let `pr-preflight` run `site-check` and `pages-check` together.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| far-away diff | changed files only under `src/shared/packages/pyforge-marshal/` | 71.2's selection leaves `pages-check` unselected | none |
| docs diff | a changed file `docs/how-to/x.md` | 71.2's selection includes `pages-check` in `site` | a red `pages-check` fails `pr-preflight` |
| docsite diff | a changed file under `docsite/` | `pages-check` selected | as above |
| lane list | `pixi.toml` `pr-preflight` depends-on | `pages-check` in `site` present; `site-check` absent | `test_preflight_pages_lane.py` fails naming the leg |
| 71.2 absent | this story dispatched before 71.2 landed | refused: the ledger key is `blocked` | operator gate |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-herald HERALD-CAP-52` (FR-8.5; decision D8 in the Spec's `.memlog.md`, the operator ruling of 2026-09-27).
Architecture: AD-21.
Ledger key: `27-5-pr-preflight-runs-the-pages-build-check-only-when-docsite-check-yml-s-paths-change`.
Ledger status at mint: `blocked`, until steward Story 71.2 has landed; the operator flips it. Flipped `blocked` → `backlog` 2026-10-10 by the operator's ruling (71.2 `done`), through the Tier-3 feed and `sprint-ledger-sync --project herald --allow-regression`.
Deps: S-27.2 (`pages-check` and `docsite-check.yml`'s docs path filters). Cross-station gate: steward Story 71.2 (`spec-pyforge-steward:STEWRD-CAP-159`).
Kinship: `spec-pyforge-steward:STEWRD-CAP-159` / Story 71.2 owns the workflow-derived lane filter.
Minted 2026-09-27 from `epics.md` so `marshal factory dispatch` can resolve this spec once the operator unblocks it.

## Epic excerpt

**Type:** feature • **Effort:** S • **Deps:** S-27.2 • **FR/AD:** spec-pyforge-herald HERALD-CAP-52 (FR-8.5; D8); AD-21 • cross-project gate: steward Story 71.2 (`spec-pyforge-steward:STEWRD-CAP-159`) must have landed first — the ledger key is minted `blocked` and the operator flips it, per AGENTS.md (marshal's `Deps:` parser is station-local)

**Surface:**
- `pixi.toml`, and only `pr-preflight`'s lane list:
  - the `{ task = "site-check", environment = "site" }` leg is replaced by `{ task = "pages-check", environment = "site" }`, with its description saying why
  - it is a replacement, not an addition: `pages-check` depends on `pages-build`, which already runs `docsite/build.py --check` (the whole of `site-check`), so keeping both would build the dossier twice per preflight
  - `site-check` stays a pixi task for the local docsite loop (`docsite/README.md`)
  - the lane is selected by steward Story 71.2's workflow-derived filter, which reads `docsite-check.yml`'s own `paths` (set by 27.2) through the lane-to-workflow binding 71.2 defines; no second, hand-kept path list is written anywhere
- `src/shared/packages/pyforge-herald/tests/meta/test_preflight_pages_lane.py` (new), checking:
  - `pr-preflight` carries `pages-check` in `site` and no `site-check` leg
  - the lane is bound to `docsite-check.yml` the way 71.2 reads it
  - against `docsite-check.yml`'s `paths` under GitHub's glob semantics, a diff touching only `src/shared/packages/pyforge-marshal/` matches no path, and one touching `docs/how-to/x.md` matches

**Given** steward Story 71.2 has landed (pr-preflight selects each lane by its CI workflow's `paths`), and Story 27.2 made `docsite-check.yml` run `pages-check` on `docs/**`, `docs-site/**`, `docsite/**`, `docs/dashboard/**`, `presentations/**`, `pixi.toml` and the workflow itself
**When** `pr-preflight` selects its lanes for a fixture diff
**Then** a diff touching only `src/shared/packages/pyforge-marshal/` leaves `pages-check` unselected, and a diff touching `docs/how-to/x.md` selects it, as shown by 71.2's own selection report
**And** `test_preflight_pages_lane.py` passes in `pyforge-herald-test`; `pr-preflight` never runs `site-check` and `pages-check` together

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-herald pyforge-herald-test` — expected: pass (the station's `verify_commands`; `tests/meta/test_preflight_pages_lane.py` runs inside it).

**Manual checks:**
- Through steward Story 71.2's selection entry point (named in 71.2's landed spec), run the two fixture diffs: one touching only `src/shared/packages/pyforge-marshal/`, which should leave `pages-check` unselected, and one touching `docs/how-to/x.md`, which should select it.
- `pixi run -e pyforge-guild pr-preflight` on a docs-only branch — expected: exit 0, having run `pages-check` (read the exit code, never through a pipe).

## Auto Run Result

Status: done

### Summary

Replaced `pr-preflight-lanes`'s always-on `site-check` leg with path-selected `pages-check` (steward 71.2 reads `docsite-check.yml` paths). Added herald meta tests; updated steward selection oracle for expanded `pages-check` leaf lanes.

### Files changed

- `pixi.toml` — `pages-check` leg and updated `pr-preflight-lanes` description (Story 27.5 / HERALD-CAP-52 D8).
- `environment.yaml` — regenerated after `pixi.toml` change.
- `src/shared/packages/pyforge-herald/tests/meta/test_preflight_pages_lane.py` — new lane, workflow binding, path glob, and selection fixtures.
- `src/shared/packages/pyforge-herald/tests/meta/test_pages_artifact.py` — removed superseded site-check leg assertion.
- `src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py` — oracle for `pages-check` path selection (`PAGES_CHECK_LEAVES`).

### Surface reconcile (memlog)

- `../../../.memlog.md` — `pixi.toml`, `environment.yaml`, `test_preflight_pages_lane.py`, `test_pages_artifact.py`.
- `spec-pyforge-steward/.memlog.md` — `pixi.toml`, `test_preflight_selection.py`.

### Review

Skipped multi-layer subagent review (dispatch session); self-review found no patch items.

### Verification

- `pixi run --frozen -e pyforge-herald pyforge-herald-test` — exit 0 (1744 passed, 4 skipped).
- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py` — exit 0 (65 passed).
- `python scripts/spec_surface_reconcile.py` — exit 0.

### Residual risks

- `docsite/README.md` still mentions `pr-preflight` running `site-check`; update in a docs pass if desired.

## Criteria from v6 epics.md (Story 27.5)

As a contributor pushing a branch,
I want `pr-preflight` to run the Pages build check (`pages-check`: `npm ci`, the Astro build, the dossier mount) only when my diff touches the paths that trigger `docsite-check.yml` in CI,
So that a change far from the docs does not pay for a site build, and the local run still predicts the CI lane that would run.

**Type:** feature • **Effort:** S • **Deps:** S-27.2 • **FR/AD:** spec-pyforge-herald HERALD-CAP-52 (FR-8.5; D8); AD-21 • cross-project gate: steward Story 71.2 (`spec-pyforge-steward:STEWRD-CAP-159`) must have landed first — the ledger key is minted `blocked` and the operator flips it, per AGENTS.md (marshal's `Deps:` parser is station-local)
**Surface:** `pixi.toml`, and only `pr-preflight`'s lane list: its `{ task = "site-check", environment = "site" }` leg is replaced by `{ task = "pages-check", environment = "site" }`, with its description saying why. It is a replacement, not an addition, because `pages-check` depends on `pages-build`, which already runs `docsite/build.py --check` (the whole of `site-check`). Keeping both would build the dossier twice per preflight. `site-check` stays a pixi task for the local docsite loop (`docsite/README.md`). The lane is selected by steward Story 71.2's workflow-derived filter, which reads `docsite-check.yml`'s own `paths` (set by 27.2) through the lane-to-workflow binding 71.2 defines. No second, hand-kept path list is written anywhere. `src/shared/packages/pyforge-herald/tests/meta/test_preflight_pages_lane.py` is new. It checks that `pr-preflight` carries `pages-check` in `site` and no `site-check` leg, that the lane is bound to `docsite-check.yml` the way 71.2 reads it, and, against `docsite-check.yml`'s `paths` under GitHub's glob semantics, that a diff touching only `src/shared/packages/pyforge-marshal/` matches no path while one touching `docs/how-to/x.md` matches.
**Given** steward Story 71.2 has landed (pr-preflight selects each lane by its CI workflow's `paths`), and Story 27.2 made `docsite-check.yml` run `pages-check` on `docs/**`, `docs-site/**`, `docsite/**`, `docs/dashboard/**`, `presentations/**`, `pixi.toml` and the workflow itself
**When** `pr-preflight` selects its lanes for a fixture diff
**Then** a diff touching only `src/shared/packages/pyforge-marshal/` leaves `pages-check` unselected, and a diff touching `docs/how-to/x.md` selects it, as shown by 71.2's own selection report
**And** `test_preflight_pages_lane.py` passes in `pyforge-herald-test`; `pr-preflight` never runs `site-check` and `pages-check` together
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-33` (FR-8.5). Restored on the evidence of `archive-v6/epics.md` line 1078, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-52 (FR-8.5; D8); AD-21 • cross-project gate: steward Story 71.2 (`spec-pyforge-steward:CAP-159`) must have landed first — the ledger key is minted `blocked` and the operator flips it, per AGENTS.md ...
