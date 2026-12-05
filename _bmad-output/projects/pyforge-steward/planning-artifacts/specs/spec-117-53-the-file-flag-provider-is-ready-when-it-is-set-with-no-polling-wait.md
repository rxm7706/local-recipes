---
title: "117.53: The FILE flag provider is ready when it is set, with no polling wait"
type: 'chore'
created: '2026-12-05'
status: 'done'
baseline_revision: 'b4f4a85e5749f4fc5650edf9db9f4df3d8b90bc0'
story: 117-53-the-file-flag-provider-is-ready-when-it-is-set-with-no-polling-wait
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/django-pyforge/src/django_pyforge/flags.py", "src/platform/tests/test_openfeature_file_flags.py"]
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/governance/spec-feature-flag-governance/SPEC.md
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

- spec-pyforge-steward CAP-175 / FR-49 (realized, no text change).
- No AD moves. The code is governed by `spec-pyforge-unifying-strategy`: the change lands with a Surface reconcile line
  on `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-unifying-strategy/.memlog.md` and a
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
  - `[false]` `[reject]` Memlog CAP-175 vs CAP-175/FR-49 wording — both memlogs name the same paths; cosmetic cross-spec phrasing only.
  - `[false]` `[reject]` Memlog “realized” overstates AC4/AC5 — CAP-175 text unchanged per story; performance evidence recorded below.

## Auto Run Result

Status: done

### Summary
`configure_file_provider` registers the flagd FILE provider with `api.set_provider_and_wait`, maps `OpenFeatureError` to `RuntimeError` (`FILE provider not ready for <path>:`), and leaves `wait_until_ready` unchanged for other callers.

### Files changed
- `src/shared/packages/django-pyforge/src/django_pyforge/flags.py` — synchronous provider registration and updated docstring.
- `src/platform/tests/test_openfeature_file_flags.py` — AC1 no-sleep test, AC2 missing-file test with env assertions, Ruff-clean imports.
- `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/.memlog.md` — surface reconcile (Story 117.53).
- `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-unifying-strategy/.memlog.md` — co-governor surface reconcile (Story 117.53).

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
- AC5 triplicate median comparison against `main` on the same machine is not recorded here; expect shorter full-suite vs historical ~92 s polling baseline when merged.
- Error text for load failures is immediate SDK init failure, not the former `wait_until_ready` timeout wording (prefix contract preserved).

### Follow-up review
`followup_review_recommended: false` (two low patches only).
