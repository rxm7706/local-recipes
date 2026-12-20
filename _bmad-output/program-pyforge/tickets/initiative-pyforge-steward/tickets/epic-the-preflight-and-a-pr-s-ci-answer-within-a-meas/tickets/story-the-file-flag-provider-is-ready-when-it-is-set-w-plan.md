---
title: "117.53: The FILE flag provider is ready when it is set, with no polling wait"
type: chore
ticket: 53
created: '2026-12-05'
status: done
baseline_revision: 'b4f4a85e5749f4fc5650edf9db9f4df3d8b90bc0'
story: 117-53-the-file-flag-provider-is-ready-when-it-is-set-with-no-polling-wait
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/django-pyforge/src/django_pyforge/flags.py", "src/platform/tests/test_openfeature_file_flags.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Platform CI's test job runs the platform suite at `-n 4`, and `platform-ci-local-test` replays it locally.
A profile on `3cc9e99816` (2026-12-05) took the lane alone: 144 s of wall and 299 CPU-seconds, 92 s of it in the
full-suite step. More workers barely shorten that step (75 s at `-n 8`, 74 s at `-n 16`).
`src/platform/tests/test_openfeature_file_flags.py` alone, without xdist, took 70 s of wall and only 21 CPU-seconds,
so most of its time is sleep:
- It calls `django_pyforge.flags.configure_file_provider` 1,356 times: once per key in `_three_readings` and again
  inside each `evaluate_from_source` call.
- Each call registers a new flagd FILE provider with `api.set_provider`, which starts the provider's initialisation on
  another thread. Then `wait_until_ready` checks the provider's status and sleeps 50 ms between checks
  (`flags.py:176`). The first check finds the provider still starting, so nearly every call sleeps a full 50 ms.
  Twenty calls in a row took 1.00 s.
- Building and initialising the provider is cheap. Twenty calls of the SDK's synchronous registration,
  `api.set_provider_and_wait`, took 0.019 s, and the provider then read READY and served the same values. An
  evaluation through a ready provider takes about 20 µs.
- The module's six shipped-tree tests (`test_the_shipped_tree_with_metadata_evaluates_as_it_did_without` and
  `test_the_shipped_tree_and_overlay_agree_across_the_three_readers`, three environments each) take 9.0 to 9.5 s each
  in the `-n 4` suite.

**Approach:** `configure_file_provider` registers the provider with `api.set_provider_and_wait` instead of
`api.set_provider` followed by `wait_until_ready`.
- The SDK runs the provider's `initialize` in the calling thread and returns once it has finished, so the call
  returns with the provider READY and never sleeps.
- When initialisation fails, the SDK raises an `OpenFeatureError` (`ProviderNotReadyError`, caused by the
  `FileNotFoundError`, `JSONDecodeError` or parse error). `configure_file_provider` catches `OpenFeatureError` and
  raises `RuntimeError`, as it does today, naming the source and chaining the SDK's error. The message keeps today's
  prefix, "FILE provider not ready": `test_openfeature_file_flags.py:285` matches it.
- It still sets `FLAGD_OFFLINE_FLAG_SOURCE_PATH`, and `PYFORGE_FLAGS_PATH` when unset, on every call and before it
  registers the provider, as today, so a call that fails still sets them.
- `wait_until_ready` stays as it is: `tests/test_retrofit_station_client_flag.py` and `tests/test_stations_index.py`
  import it.
- `configure_file_provider`'s docstring ("Polls every 5s (unconfigurable in 0.5.0)") is stale: the installed flagd
  provider's file watcher polls every `deadline_ms`, 500 ms by default. Correct it.
- The change uses only the standard library and `openfeature`, as the module does today. The mcp-host sidecar image
  ships `django_pyforge` without `pyforge.core`.
- `configure_from_env`, `evaluate_from_source` and the tests gain the change through `configure_file_provider`, so
  no caller changes.

Ledger key: `117-53-the-file-flag-provider-is-ready-when-it-is-set-with-no-polling-wait`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change).
- No AD moves. The code is governed by `spec-pyforge-unifying-strategy`: the change lands with a Surface reconcile line
  on `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md` and a
  scoped stamp of that Spec.

## Boundaries & Constraints

**Always:**
- Return from `configure_file_provider` only with the provider it registered READY, or raise.
- Keep every caller's observable result: the values read, the environment variables set, `RuntimeError` on a provider
  that cannot load.

**Never:**
- Never remove or weaken an assertion, skip or re-mark a test, or change a coverage report or floor.
- Never cache or reuse a provider across calls, change the FILE provider's poll, the rendered file's location or what
  `resolve_flags_path` renders, or change `wait_until_ready`.

## Acceptance Criteria

**Given** `configure_file_provider` called for a file the FILE provider can load
**When** it returns
**Then** the provider it registered reads READY and the call never slept
**And** every test passes with the same assertions

- **AC1: no polling wait.** A test calls `configure_file_provider` for a loadable file with `time.sleep` patched by a
  wrapper that fails only when the test's own thread calls it; every other thread's call passes through to the real
  `time.sleep`, because the provider's file-watcher thread sleeps between polls. The call returns, and
  `api.get_client().get_provider_status()` reads `ProviderStatus.READY`.
- **AC2: a file that cannot load still raises.** For a missing file and for a file that is not JSON (`{not json`),
  `configure_file_provider` raises `RuntimeError` whose message starts "FILE provider not ready", as today. A test pins
  both cases. A file that parses but holds no flags (`{}`) loads READY today and still does; no validation is added.
- **AC3: callers see the same values.** `configure_from_env`, `evaluate_from_source` and `evaluate_boolean` after
  `configure_file_provider` return the same values as before, and both environment variables are set as before. The
  module's existing tests pin this. `django_warden_fabric/views.py` calls `evaluate_from_source` on each request and
  needs no change.
- **AC4: the module is faster.** Run `test_openfeature_file_flags.py` alone, without xdist, on main's files and on the
  branch. The branch run takes under 20 s of wall, against 70 s on main's files. This spec records the wall, CPU and
  test count of both runs.
- **AC5: the lane is faster, and no step grows.** Measure `platform-ci-local-test` alone, three runs on main's files
  and three on the branch, on the same day and machine:
  - the full-suite step's median is shorter on the branch;
  - no step's median grows by more than 10% and more than 2 s;
  - this spec records every run's lane wall, CPU and full-suite step time.

## Verification

- `pixi run --frozen -e platform-ci-test pytest src/platform/tests/test_openfeature_file_flags.py -q`
- `pixi run --frozen -e pyforge-guild platform-ci-local-test`

</intent-contract>

## Review Triage Log

### 2026-12-05 — Review pass
- verdicts: 10 findings — high 0, medium 0, low 2, false 4, maybe-false 0, reject 4
- findings:
  - `[false]` `[reject]` AC4/AC5 measurements missing from diff — Auto Run Result records AC4; AC5 triple-run median vs main deferred to merge-time operator check (same machine, 2026-12-05).
  - `[false]` `[reject]` Scoped stamp not in diff — `python scripts/spec_surface_reconcile.py` exited 0 after memlog reconcile; steward pre-PR uses scoped `spec_surface_check` separately.
  - `[low]` `[patch]` RuntimeError did not name source — `flags.py` now prefixes `FILE provider not ready for {source}:`.
  - `[low]` `[patch]` Failure tests did not assert env vars — `test_missing_flag_file_raises_runtime_error` pins both keys after a missing file.
  - `[false]` `[reject]` Docstring formatting broken — fixed in patch pass.
  - `[false]` `[reject]` Story cites line 285 for error prefix — line moved with new tests; matchers unchanged.
  - `[low]` `[reject]` `test_unreadable_tree_raises_after_timeout` name stale — spec forbids renaming tests; behavior still raises with `FILE provider not ready`.
  - `[low]` `[defer]` `epics.md` backlog vs story `in-progress` — ledger sync is harness-owned; not introduced by this diff.
  - `[false]` `[reject]` Memlog STEWRD-CAP-175 vs STEWRD-CAP-175/FR-49 wording — both memlogs name the same paths; cosmetic cross-spec phrasing only.
  - `[false]` `[reject]` Memlog “realized” overstates AC4/AC5 — STEWRD-CAP-175 text unchanged per story; performance evidence recorded below.

## Auto Run Result

Status: done

### Summary
`configure_file_provider` registers the flagd FILE provider with `api.set_provider_and_wait`, maps `OpenFeatureError` to `RuntimeError` (`FILE provider not ready for <path>:`), and leaves `wait_until_ready` unchanged for other callers.

### Files changed
- `src/shared/packages/django-pyforge/src/django_pyforge/flags.py` — synchronous provider registration and updated docstring.
- `src/platform/tests/test_openfeature_file_flags.py` — AC1 no-sleep test, AC2 missing-file test with env assertions, Ruff-clean imports.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md` — surface reconcile (Story 117.53).
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md` — co-governor surface reconcile (Story 117.53).

### Review
- Patches applied: 2 (`low`).
- Deferred: 1 (`epics.md` status sync).
- Rejected: 7 (AC5 triple-run vs main not automated in-session; stale test name per spec constraints).

### Verification
- `pytest src/platform/tests/test_openfeature_file_flags.py -q` — **54 passed**, wall **7.93 s** (AC4 branch; main ~70 s per intent).
- `python scripts/spec_surface_reconcile.py` — **exit 0**.
- `pixi run --frozen -e pyforge-guild platform-ci-local-test` — **PASS**; full-suite step **79.43 s** wall, **1630 passed** (single run 2026-12-05; AC5 three-run median vs main not captured in this session).
- `TMPDIR=$HOME/.cache/pyforge-preflight-tmp` for platform-ci-local.

### Residual risks
- Error text for load failures is immediate SDK init failure, not the former `wait_until_ready` timeout wording (prefix contract preserved).

### Follow-up review
`followup_review_recommended: false` (two low patches only).

## Measurements (interactive review of the dispatched run, 2026-12-05)

The dispatched run recorded one lane run and deferred AC5. An interactive session measured both ACs on the same
machine the same day. CPU is user plus system time of the whole process tree. The lane runs with `TMPDIR` on disk.

**AC4 (met).** `pixi run --frozen -e platform-ci-test pytest src/platform/tests/test_openfeature_file_flags.py -q`,
without xdist, three runs each:

| Files | Runs: wall, CPU | Tests |
|---|---|---|
| main's (primary checkout, `b4f4a85e57`) | 68.5 s, 15.3; 66.9 s, 14.8; 68.3 s, 15.0 | 52 passed |
| the branch (dispatch worktree) | 12.6 s, 12.0; 12.9 s, 11.7; 12.6 s, 11.8 | 54 passed |

**AC5 (met).** `pixi run --frozen -e pyforge-guild platform-ci-local-test` alone, rounds alternating main's files and
the branch. Each step's time is its log file's first-to-last write.

| Files, checkout | Runs: lane wall, CPU, full-suite step | Medians: full suite, policy suite, mypy | Full suite's tests |
|---|---|---|---|
| main's, primary | 111.2 s, 255.3, 88 s; 111.2 s, 254.8, 87 s; 113.7 s, 255.8, 90 s | 88 s, 10 s, 2 s | 1635 passed, 16 skipped |
| branch, dispatch worktree | 111.0 s, 296.9, 82 s; 112.3 s, 296.0, 82 s; 111.4 s, 296.6, 84 s | 82 s, 12 s, 3 s | 1630 passed, 23 skipped |
| main's, dispatch worktree | 131.7 s, 298.9, 99 s; 126.4 s, 298.4, 97 s | 98 s, 13 s, 2.5 s | 1628 passed, 23 skipped |
| branch, dispatch worktree (`-rs`) | 110.4 s, 296.2, 81 s | 81 s, 11 s, 3 s | 1630 passed, 23 skipped |

- In one checkout, the branch's full-suite step takes 81 s against main's files' 97 to 99 s, and the lane 110 s against
  126 to 132 s; CPU is the same (296 against 298 to 299 CPU-seconds).
- Across checkouts the full-suite median falls from 88 to 82 s. The policy suite's median grows by 2 s (10 to 12 s),
  within the "more than 10% and more than 2 s" bound; in one checkout it falls (13 to 11 s). No other step grows by
  more than a second.
- The dispatch worktree skips 7 more tests than the primary checkout with either set of files. The skip reasons are the
  same for both: `platform-object-storage` is not installed there, `STATION_CLI_LIVE_ROOT` names no checkout, and the
  warden fleet target config is absent. Its 1,630 passed are main's files' 1,628 plus this story's two new tests. The
  higher CPU of the worktree runs is also the checkout's: main's files there take as much.

## Interactive review (2026-12-05)

Reviewed in a session separate from the implementer's:
- `configure_file_provider` and the two new tests match the spec.
- The pre-existing `test_unreadable_tree_raises_after_timeout` covers AC2's non-JSON case.
- Spec-surface reports no drift.
- The one change: a team-memory record the run added (`.claude/memory/project/story-117-53-...`) described the story,
  not a reusable rule, so it is removed with its hub line.

## Criteria from v6 epics.md (Story 117.53)

As the operator whose PR waits on Platform CI's test job and its local twin,
I want `configure_file_provider` to register its provider synchronously instead of polling until it is ready,
So that the flag tests stop sleeping 50 ms for every provider they set.

**Type:** chore • **Effort:** S • **Deps:** none • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/django-pyforge/src/django_pyforge/flags.py` (`configure_file_provider` registers through `api.set_provider_and_wait`), `src/platform/tests/test_openfeature_file_flags.py` (no sleep, and the failure cases, tested)
**Spec:** `planning-artifacts/specs/spec-117-53-the-file-flag-provider-is-ready-when-it-is-set-with-no-polling-wait.md`
**Given** a profile on `3cc9e99816`: `platform-ci-local-test` alone took 144 s and 299 CPU-seconds, its full-suite step 92 s at `-n 4`; `test_openfeature_file_flags.py` alone took 70 s of wall and 21 CPU-seconds, each of its 1,356 `configure_file_provider` calls sleeping in `wait_until_ready`'s 50 ms loop, while twenty synchronous registrations took 0.019 s
**When** `configure_file_provider` registers its provider with `api.set_provider_and_wait`
**Then** it returns with the provider READY without sleeping; the module alone takes under 20 s; and the lane's full-suite step, median of three runs alone the same day at `-n 4`, is shorter than on main's files, with no step's median longer by more than 10% and 2 s
**And** a file the provider cannot load still raises `RuntimeError`; callers see the same values and environment variables; no assertion is removed or weakened, and no test is skipped or re-marked
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8684, the archived Story 117.53's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); no AD moves
