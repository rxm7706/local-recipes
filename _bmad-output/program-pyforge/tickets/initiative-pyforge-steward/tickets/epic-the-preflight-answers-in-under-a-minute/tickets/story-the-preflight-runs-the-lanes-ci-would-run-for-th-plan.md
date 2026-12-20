---
title: '71.2: The preflight runs the lanes CI would run for the diff, read from the workflow files'
type: feature
ticket: 2
created: '2026-09-27'
status: done
baseline_revision: '55178370efd04ed67215393fb3ea4f27acf21ce0'
followup_review_recommended: false
review_loop_iteration: 0
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** the preflight runs all 28 lanes for every diff, where CI runs a lane only when its workflow's rules fire. For a marshal-only branch CI runs `pyforge-core-test` and `pyforge-marshal-test` (`.github/workflows/pyforge-station-tests.yml`: the workflow's `on.pull_request.paths`, then its `changes` job — a station's suite on that station's paths, core on any station, all nine on `pyforge-core` / `pyforge-testing-kit` / `pixi.toml` / `pixi.lock` / the workflow file); the preflight ran all nine — 250.4 s of suites CI would not run (Dream, 2026-09-27). `test-ci` (111.5 s) ran too, where `cfe-regression-net.yml` fires only on the CFE paths, `pixi.toml`, `pixi.lock` and its own file; `site-check` runs where `docsite-check.yml` would not.

**Approach:** before running, the runner (Story 71.1) computes the changed paths — `git diff --name-only refs/remotes/origin/main...HEAD` (the full ref: spec-pyforge-core CORE-CAP-10, steward STEWRD-CAP-158), plus the working tree's staged, unstaged and untracked paths, since a dirty file can only add lanes. For each lane it finds its CI counterpart in `.github/workflows/*.yml`: a step, in a workflow with an `on.pull_request` trigger, whose `run:` invokes `pixi run … <task>` for the lane's own task or for a task whose `depends-on` closure holds it (CI's `atlas-test` runs `kedro-test`, which depends on `pyforge-atlas-test`), or whose `run:` carries the lane's own command line (the `named-module-gates` matrix runs `python scripts/coverage_gates_ci.py` per station; `detectors.yml` runs `scripts/detectors.py --scope repo`). The lane runs when that workflow fires for the changed paths — `on.pull_request.paths` matched by GitHub's filter-pattern rules (`*` stops at `/`, `**` crosses it; never `fnmatch`), a trigger with no `paths` always fires — and the step's job `if:` holds. A job condition of the form `needs.changes.outputs.<x> == 'true'` or `!= '[]'` (and a matrix over `fromJSON(needs.changes.outputs.<x>)`) is evaluated from that workflow's own `changes` step, run against the same base with `github.event_name` = `pull_request`, `GITHUB_BASE_REF=main` and a scratch `GITHUB_OUTPUT` — its path lists are never copied into steward. Anything the reader cannot evaluate runs the lane: no `refs/remotes/origin/main`, a `paths-ignore`, another `if:` shape or expression, a matrix it cannot expand, a `changes` step that fails, a lane with no CI counterpart (`docs-map-render-test` and `docs-gen-test` today — CI only sees them skip under `pyforge-ci`). The journal line records the selection and, for each skipped lane, the workflow and rule that skipped it.

Ledger key: `71-2-the-preflight-runs-the-lanes-ci-would-run-for-the-diff-read-from-the-workflow-files`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: feature / M / S-71.1.

### Living CAP citations

- `spec-pyforge-steward` STEWRD-CAP-159 (FR-32); `spec-pyforge-core` CORE-CAP-8 / CORE-CAP-10 (the station-tests rule and its full-ref base) as Kinship; steward STEWRD-CAP-158 (full refs).

## Acceptance Criteria

- Given a fixture git repository carrying copies of the real `.github/workflows/` files and `pixi.toml`, with one commit on `refs/remotes/origin/main` and a branch commit touching one file under `src/shared/packages/pyforge-marshal/` When the preflight selects lanes Then it selects exactly the five lint-types lanes, `detectors-ci`, `pyforge-doctor-scripts-test`, `docs-map-render-test`, `docs-gen-test`, `pyforge-core-test`, `pyforge-marshal-test` and `pyforge-marshal-coverage-gate`
- Given a branch touching `pixi.toml` When lanes are selected Then every lane is selected except the eight coverage gates — `coverage-gates.yml`'s own trigger paths leave `pixi.toml` out (its `changes` job lists it as shared surface, but the workflow never starts)
- Given a branch touching only a file under `.claude/skills/conda-forge-expert/` When lanes are selected Then `test-ci` is selected and no station suite or coverage gate is
- Given a branch touching only a file under `docs/dreams/` When lanes are selected Then only `detectors-ci`, `pyforge-doctor-scripts-test`, `docs-map-render-test` and `docs-gen-test` are selected
- Given each fixture diff above plus one under `docsite/` When the selection is compared with the lanes the workflows' own rules select (the `changes` steps executed in the fixture repository, the `paths` globs matched by GitHub's rules) Then the two sets are equal, apart from the lanes with no CI counterpart, which are always selected
- Given no `refs/remotes/origin/main` When lanes are selected Then every lane is selected and the journal says why
- Given a workflow whose job `if:` or `paths-ignore` the reader does not recognise When lanes are selected Then that workflow's lanes are selected and the journal names the rule it could not evaluate
- Given an untracked file under `src/shared/packages/pyforge-steward/` on an otherwise marshal-only branch When lanes are selected Then the steward suite and gate are selected too

## Boundaries & Constraints

**Always:**
- Skip a lane only where CI's own rule, read from the workflow files at run time, skips it; a lane that cannot decide runs.
- Read the diff against `refs/remotes/origin/main`, never the short `origin/main`.
- Model the `pull_request` event against `main` — the event that gates a PR.
- The per-lane verdicts stay the lanes' own: a stricter-than-CI lane stays stricter (`detectors-ci` reds locally on any finding, where `detectors.yml`'s sweep is advisory on the runner apart from `cfe_rebuild_guard_check` and `ledger-regression`).

**Never:**
- Do not copy a path list, a station list or a lane-to-workflow table into steward code or data.
- Do not edit a workflow file to make it easier to read — the workflows belong to their own Specs (`spec-pyforge-core` for `pyforge-station-tests.yml`, `spec-coverage-gate-independence` for `coverage-gates.yml`, STEWRD-CAP-153 for `lint-types.yml`).
- Do not run lanes concurrently (Story 71.3).
- Do not hand-edit `sprint-status-ledger.yaml` or `SPEC.md`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| one station | marshal files only | core + marshal suite + marshal gate + lint-types + always-on lanes | — |
| shared surface | `pixi.toml` | every lane but the eight coverage gates | `coverage-gates.yml` does not trigger on `pixi.toml` |
| CFE only | `.claude/skills/conda-forge-expert/**` | `test-ci` + always-on lanes | — |
| Dream only | `docs/dreams/*.md` | the four always-on lanes | — |
| no base | `refs/remotes/origin/main` absent | every lane | journaled reason |
| unknown rule | `paths-ignore`, unrecognised `if:` or matrix | that lane runs | journaled rule |
| `changes` step fails | non-zero exit or unreadable output | its workflow's lanes run | journaled |
| dirty tree | untracked station file | that station's lanes added | — |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-steward` STEWRD-CAP-159 (FR-32).
Dream: `docs/dreams/pyforge-steward.md` § Realization log → *2026-09-27 — Proposed: the preflight answers in under a minute*.
Ledger key: `71-2-the-preflight-runs-the-lanes-ci-would-run-for-the-diff-read-from-the-workflow-files`.
Ledger status at mint: `backlog`.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (the station's `verify_commands`).

**Manual checks:**
- On a marshal-only branch, `pixi run -e pyforge-guild pr-preflight` — expected: the journal line lists 12 selected lanes and names the rule that skipped each of the other 16.

## Review Triage Log

### 2026-10-08 — Review pass
- verdicts: 13 findings — high 0, medium 0, low 1, false 8, defer 4
- findings:
  - `[false]` `[reject]` paths-ignore runs lanes — spec requires unevaluable path keys to run lanes; tested in `test_unrecognised_paths_ignore_*`.
  - `[false]` `[reject]` compound job `if:` runs extra lanes — spec boundary: unrecognised `if:` runs the lane; conservative superset is intended.
  - `[false]` `[reject]` matrix include/exclude refused — spec I/O matrix row for unexpandable matrix; runs gates with journaled rule.
  - `[false]` `[reject]` broad `except Exception` selects all — matches spec fail-open when selection cannot complete.
  - `[false]` `[reject]` no CI counterpart on push-only workflows — PR preflight models `pull_request` only per spec boundaries.
  - `[false]` `[reject]` journal stores path counts not paths — selection block lists tasks and skip rules; path list not required by AC.
  - `[false]` `[reject]` only `run:` steps bind lanes — matches spec approach (pixi task in step `run:` or depends-on closure).
  - `[false]` `[reject]` firing[0].rule only on selected — selected lanes carry human reason string; skipped lanes carry workflow+rule.
  - `[low]` `[patch]` `run_preflight` docstring still said “all lanes” — updated to “CI-selected lanes”.
  - `[defer]` `[defer]` dirty snapshot `commit-tree` may leave unreachable objects — acceptable for throwaway evaluation; no user-visible leak; severity: low
  - `[defer]` `[defer]` `--no-renames` on diff may diverge from GitHub on rename-only PRs — rare; would need rename-aware diff to settle; severity: medium (unverified)
  - `[defer]` `[defer]` `uses:` composite steps not scanned for tasks — no PR workflow in this repo relies on it for gated pixi tasks; severity: low
  - `[defer]` `[defer]` spec AC literal lane counts (12 marshal / 4 dream) stale vs live workflows — tests document live parity; spec text update deferred to planning pass; severity: medium

## Auto Run Result

Status: done

**Summary:** Added `preflight_ci.py` to select `pr-preflight-lanes` leaf tasks from live `.github/workflows` (`pull_request` paths, job `if:`, executed `changes` jobs, matrix expansion) against `refs/remotes/origin/main...HEAD` plus dirty-tree paths; `run_preflight` runs the selected subset and journals `selection` with skip provenance.

**Files changed:**
- `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py` — workflow reader and lane selector
- `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py` — integrate selection and journal field
- `src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py` — fixture-git parity tests (63 cases)
- `../../../.memlog.md` and `spec-pyforge-core/.memlog.md` — surface reconcile paths

**Review:** 1 patch (docstring); 4 deferred; 8 rejected as spec-intended conservative behavior.

**Verification:** `pixi run --frozen -e pyforge-steward pyforge-steward-test` — 2181 passed, 2 skipped, exit 0. `python scripts/spec_surface_reconcile.py` — exit 0 after memlog reconcile (paths named above; no `--write-baseline`).

**Residual risks:** Rename-only diffs; spec AC lane enumerations lag live workflow/pixi graph (tests follow CI rules).

## Criteria from v6 epics.md (Story 71.2)

As the operator pushing a one-station branch,
I want the preflight to run exactly the lanes CI's own rules would run for my diff,
So that I never wait on suites CI will not run, and never skip one it will.

**Type:** feature • **Effort:** M • **Deps:** S-71.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-159 (FR-32); AD-1; spec-pyforge-core:CORE-CAP-8 / CORE-CAP-10 (the station-tests rule and its full-ref base) as Kinship
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py` (the changed paths: `git diff --name-only
refs/remotes/origin/main...HEAD` plus staged, unstaged and untracked paths; per lane, its CI counterpart in
`.github/workflows/*.yml` — a `pull_request` workflow's step that runs the lane's task, a task whose `depends-on` closure holds
it, or the lane's own command line; the lane runs when that workflow's `on.pull_request.paths` match, by GitHub's pattern rules,
and the step's job `if:` holds, with `needs.changes.outputs.*` taken from the workflow's own `changes` step run against the same
base with a scratch `GITHUB_OUTPUT`; the journal line records the selection and the rule that skipped each skipped lane), tests:
`src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py` (new; a fixture git repo carrying copies of the real
workflow files).
**Given** fixture diffs: one file under `src/shared/packages/pyforge-marshal/`, `pixi.toml`, one under `.claude/skills/conda-forge-expert/`,
one under `docsite/`, one under `docs/dreams/`
**When** the preflight selects lanes for each
**Then** the marshal diff selects the five lint-types lanes, `detectors-ci`, `pyforge-doctor-scripts-test`, `docs-map-render-test`,
`docs-gen-test`, `pyforge-core-test`, `pyforge-marshal-test` and the marshal coverage gate, and nothing else; `pixi.toml` selects
every lane but the eight coverage gates (`coverage-gates.yml` does not trigger on it); the Dream-only diff selects only
`detectors-ci`, `pyforge-doctor-scripts-test`, `docs-map-render-test` and `docs-gen-test`; and for every fixture the selection equals the one the workflows' own rules compute
**And** with no `refs/remotes/origin/main`, a `paths-ignore`, an `if:` or matrix the reader cannot evaluate, or a lane with no CI
counterpart, that lane runs and the journal says why; `pixi run --frozen -e pyforge-steward pyforge-steward-test` green
