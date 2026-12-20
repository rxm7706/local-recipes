---
title: "117.2: A station's coverage floor is judged from its own suite's run, and coverage-gates.yml retires"
type: feature
ticket: 2
created: '2026-10-27'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a CI job, a test task or a preflight report (spec-feature-flag-governance Q1; roster list)
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/prd-pyforge-steward-2026-07-25/prd-pyforge-steward-2026-07-25.md
  - docs/dreams/pyforge-steward.md
  - docs/governance/ci-surfaces.yaml
  - .github/workflows/pyforge-station-tests.yml
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
---

<intent-contract>

## Intent

**Problem:** The coverage gate re-runs the suite it just watched: `scripts/coverage_gates_ci.py:_run_pytest_cov` starts a second pytest over `tests/unit tests/meta -m "not slow"` under `--cov`, in CI as its own workflow (1849 runner-s per PR) and locally as a lane that starts beside the suite lane. Story 71.4's suite reduction only lets the test lane skip what the gate ran, and not for atlas, doctor and mason, whose task cmds hold `&&`.

**Approach:** `scripts/station_suite_ci.py --station <s> --base <ref> --head HEAD` computes the gate segment and its complement with `preflight_suite_reduction._build_reduced_segments`, runs the gate segment through `_run_pytest_cov` (which writes the JSON), evaluates it with `_evaluate`, then runs the complement plain. `_parse_single_pytest` learns `&&` tasks. `coverage_gates_ci.py --report` evaluates an existing JSON. The pixi gate task depends on its suite task and reads `.steward/coverage/<s>.json`; the CI station jobs call the driver; `coverage-gates.yml` retires through the registry and `ci_surface_gates.py --render`.

Ledger key: `117-2-a-station-s-coverage-floor-is-judged-from-its-own-suite-s-run-and-coverage-gates-yml-retires`.
Type / Effort / Deps: feature / M / none.

### Living CAP citations

- **`spec-pyforge-steward` STEWRD-CAP-175** — the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves; this story is one of its eight parts (Epic 117). Operator rulings D1–D4 of 2026-10-27 in the Spec's `.memlog.md`.
- **`spec-pyforge-steward` STEWRD-CAP-159** (Epic 71: the preflight's journal, CI-rule lane selection, concurrency, coverage reuse, xdist for the then-large suites) and **STEWRD-CAP-166** (the CI surfaces registry, its switches and render) — extended, not rewritten.
- **`spec-pyforge-steward` STEWRD-CAP-174**, **`spec-pyforge-core:CORE-CAP-8`** (the shared-surface rule) and **`spec-coverage-gate-independence`** — kept as written.

## Acceptance Criteria

- **AC1 — One run.** On a PR touching one station, that station's unit+meta tests are collected exactly once across the head's jobs (`gh api …/jobs` step logs show one pytest run of `tests/unit tests/meta`).
- **AC2 — Same verdict.** `coverage_gates_ci.py --report` over the driver's JSON returns the same pass/fail and the same measured percentage (±0.1) as the two-run gate at the baseline commit, for every station with a non-trivial floor.
- **AC3 — Retired.** `docs/governance/ci-surfaces.yaml` carries `coverage-gates` with `state: retired`; `python scripts/ci_surface_gates.py --check` exits 0; the workflow file is removed or disabled by the render; `PAUSE_COVERAGE_GATES` is deleted from the repo variables (operator step, journaled).
- **AC4 — Locally too.** A touched-scope preflight on a steward-only diff journals one suite lane and a gate lane under 10 s that `depends_on` it.
- **AC5 — `&&` tasks.** `preflight_suite_reduction._parse_single_pytest` returns the segments of the atlas, doctor and mason tasks; `test_preflight_suite_reduction.py` covers them.

## Boundaries & Constraints

**Always:**
- Read every verdict from an exit code, never through a pipe; keep `PYFORGE_PREFLIGHT_SKIP=1` the one journaled opt-out.
- Regenerate `environment.yaml` in the same PR as any `pixi.toml` edit; label the PR `maintenance`.

**Never:**
- Never skip a lane where CI's own rule would run it; never delete, skip or re-mark a test to meet a budget; never narrow a `*_paths` array by hand (Story 98.1, rulings 2026-10-12); never pause, disable or set `continue-on-error` on a lane; never hand-edit `SPEC.md`.

</intent-contract>

## Binding

- Parent capability: `spec-pyforge-steward` STEWRD-CAP-175.

Parent: `spec-pyforge-steward` STEWRD-CAP-175

- Dream: `docs/dreams/pyforge-steward.md` § *Realization log*, the 2026-10-27 (the preflight answers in eleven minutes, a PR's CI in thirteen) entry.
- Epic: Epic 117, minted with this story.
- Ledger key: `117-2-a-station-s-coverage-floor-is-judged-from-its-own-suite-s-run-and-coverage-gates-yml-retires`.
- Deps: none.
- Surface: `marshal-policy.toml` `[epic_surfaces]."117"`.
- Minted 2026-10-27 in one chain commit (the preflight and CI budget effort: steward Epic 117; doctor, herald, mason, atlas, scribe and warden chains follow).

## Verification

**Commands:**
- `pixi run -e pyforge-steward python scripts/station_suite_ci.py --station steward --base origin/main --head HEAD` — expected: exit 0; one pytest run under `--cov`, one plain.
- `python scripts/ci_surface_gates.py --check` — expected: exit 0 with the `coverage-gates` row `retired`.
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (suite-reduction unit tests included).

**Run before the push:**
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` — expected: exit 0.
- `pixi run -e pyforge-guild chain-completeness-check`, `story-status-check`, `flag-gate-check`, `spec-surface-check` — expected: exit 0 each.

## Auto Run Result

Status: done

Summary: built in PR #2331 (2026-10-27): every station test task's first segment is the gate's own run (unit + meta, `not slow`, under `--cov`, writing `.steward/coverage/<s>-unit.json`; `PYTHONPATH` on the task so the report names `src/` paths); `coverage_gates_ci.py --report` judges that JSON and runs the pass itself only when it is absent; the eight gate tasks depend on their suite; each station job of `pyforge-station-tests.yml` gained the gate step (and `fetch-depth: 0`); `coverage-gates.yml` removed and its three registry rows `retired`; the steward selection tests now read a gate as riding its suite, with the retired matrix shape kept as a test fixture. Operator step after merge: delete the `PAUSE_COVERAGE_GATES` repository variable (`steward ci resume`).

## Spec Change Log

- 2026-10-27: minted from the station Dream's entry of 2026-10-27 and the operator's rulings D1–D4 of the same date.

- 2026-10-27: AC3's `PAUSE_COVERAGE_GATES` deletion is the operator's post-merge step (an outward write); the workflow file is gone so the variable is inert until then.
- 2026-10-27: `preflight_suite_reduction` now skips every station (each task is multi-segment), which is the intended end state: one full suite run writes the report, the gate reads it; `COVERAGE_PARITY_NOTE` is moot.

## Review Triage Log

- (none yet)

## Criteria from v6 epics.md (Story 117.2)

As the operator whose every push and every PR waits on these gates,
I want a station's coverage floor is judged from its own suite's run, and coverage-gates.yml retires,
So that a green local run still means a green CI run, and both answer in minutes, not a quarter of an hour.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (extends spec-pyforge-steward STEWRD-CAP-159 and STEWRD-CAP-166; works with STEWRD-CAP-174, spec-pyforge-core:CORE-CAP-8, spec-coverage-gate-independence); lands on AD-1 (wrap, never reimplement: pytest-xdist, buildx, the registry render are the tools' own), AD-5 (provision wraps pixi) and AD-8 (exit-code sole ownership)
**Flag:** none (`flag-exempt: detector-or-gate`: a CI job, a test task or a preflight report; `spec-feature-flag-governance` Q1)
**Surface:** `scripts/station_suite_ci.py` (new: gate segment under `--cov` via `coverage_gates_ci._run_pytest_cov`, verdict via `_evaluate`, the complement without `--cov`), `scripts/coverage_gates_ci.py` (`--report <json>`), `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_suite_reduction.py` (`_parse_single_pytest` returns segments for `&&` tasks), `pixi.toml` (`pyforge-<s>-coverage-gate` reads the report and `depends-on` its suite), `.github/workflows/pyforge-station-tests.yml` (station jobs call the driver), `.github/workflows/coverage-gates.yml` (retired), `docs/governance/ci-surfaces.yaml` (row `state: retired`; `PAUSE_COVERAGE_GATES` deleted), `tests/scripts/`, steward `tests/unit/test_preflight_suite_reduction.py`
**Spec:** `planning-artifacts/specs/spec-117-2-a-station-s-coverage-floor-is-judged-from-its-own-suite-s-run-and-coverage-gates-yml-retires.md`
**Given** each touched station's unit+meta suite runs twice per PR — once in `pyforge-station-tests.yml` and once under `--cov` in `coverage-gates.yml` (steward 547 s + 658 s, doctor 424 s + 394 s; 1849 runner-s per PR) — and locally the gate lane runs beside the suite lane (485 s beside 481 s) because `preflight_suite_reduction` refuses tasks whose cmd holds `&&`
**When** one driver runs the gate segment under `--cov`, judges the floor from that JSON with the unchanged thresholds, then runs the complement without `--cov`; CI and the preflight both call it; `coverage-gates.yml` reads `state: retired` in the registry and the render removes it (operator ruling D2, 2026-10-27)
**Then** every touched station's suite runs once per PR and once per preflight, the floor verdict for each station is byte-identical to the two-run verdict at the story's baseline, and `coverage-gates.yml` no longer runs
**And** `pixi run -e pyforge-guild ci-surface-gates` (check mode) and `detectors-ci` exit 0; `tests/scripts/test_ci_surface_gates.py` and doctor's `tests/meta/test_coverage_gate_stays_outside_every_station.py` stay green
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 7866, the archived Story 117.2's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (extends spec-pyforge-steward CAP-159 and CAP-166; works with CAP-174, spec-pyforge-core:CAP-8, spec-c
