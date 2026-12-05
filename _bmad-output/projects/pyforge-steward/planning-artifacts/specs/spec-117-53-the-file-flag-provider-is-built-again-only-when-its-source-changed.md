---
title: "117.53: The FILE flag provider is built again only when its source changed"
type: 'chore'
created: '2026-12-05'
status: 'backlog'
story: 117-53-the-file-flag-provider-is-built-again-only-when-its-source-changed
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
so most of its time is waiting:
- It calls `django_pyforge.flags.configure_file_provider` 1,356 times: once per key in `_three_readings` and again
  inside each `evaluate_from_source` call.
- Each call builds a new flagd FILE provider, registers it with `api.set_provider`, and polls `wait_until_ready` every
  50 ms until it reads READY. Twenty calls in a row took 1.00 s.
- Almost every call names the same file with the same bytes as the call before it. An evaluation through a ready
  provider takes about 20 µs.
- The module's six shipped-tree tests (`test_the_shipped_tree_with_metadata_evaluates_as_it_did_without` and
  `test_the_shipped_tree_and_overlay_agree_across_the_three_readers`, three environments each) take 9.0 to 9.5 s each
  in the `-n 4` suite.
- A replaced provider's file-watcher thread exits within its 5 s poll, so this is wasted time, not a leak.

**Approach:** `configure_file_provider` keeps the provider it set while nothing it reads has changed.
- It remembers the last provider it registered, the path that provider reads, and a digest of that file's bytes
  taken when it was registered.
- A later call returns at once, building nothing and waiting for nothing, only when all of these hold:
  - the call names the same path;
  - the file's bytes still have that digest;
  - the provider the OpenFeature API serves is that same provider object;
  - that provider reads READY.
- Otherwise it builds, registers and waits as today, and remembers the new provider.
- It sets `FLAGD_OFFLINE_FLAG_SOURCE_PATH` and the default `PYFORGE_FLAGS_PATH` on every call, as today.
- `evaluate_from_source` and the tests gain the reuse through `configure_file_provider`, so no caller changes.

Ledger key: `117-53-the-file-flag-provider-is-built-again-only-when-its-source-changed`.

### Living CAP citations

- spec-pyforge-steward CAP-175 / FR-49 (realized, no text change).
- No AD moves. The code is governed by `spec-pyforge-unifying-strategy`; the change lands with a Surface reconcile line
  on its memlog.

## Boundaries & Constraints

**Always:**
- Reuse a provider only when the path, the file's bytes, the registered provider and its READY status all say that
  nothing changed; when in doubt, build.
- Read the file's bytes on every call; never trust a timestamp.

**Never:**
- Never remove or weaken an assertion, skip or re-mark a test, or change a coverage report or floor.
- Never keep the reuse state outside the process, or change the FILE provider's poll, the rendered file's location or
  what `resolve_flags_path` renders.

## Acceptance Criteria

**Given** `configure_file_provider` called again for the same unchanged file
**When** the provider it set is still registered and READY
**Then** it builds no provider and does not wait
**And** every test passes with the same assertions

- **AC1: an unchanged file reuses the provider.** Two calls for one path whose bytes do not change build one flagd
  provider, counted by a test.
- **AC2: anything changed builds again.** Each of these builds a new provider and waits for it, counted by a test:
  - the file at the same path rewritten with other bytes;
  - another path, such as another environment's rendering;
  - a provider registered with `api.set_provider` by other code in between;
  - the remembered provider not reading READY.
- **AC3: production's first call is unchanged.** The first call in a process builds, registers and waits as before.
  It sets both environment variables as before.
- **AC4: the module is faster.** `test_openfeature_file_flags.py` alone, without xdist, takes under 20 s of wall, from
  70 s on main's files. This spec records the wall, CPU and test count of both runs.
- **AC5: the lane is faster, and no step grows.** Measure `platform-ci-local-test` alone, three runs on main's files
  and three on the branch, on the same day and machine:
  - the full-suite step's median is shorter on the branch;
  - no step's median grows by more than 10%;
  - this spec records every run's lane wall, CPU and full-suite step time.

## Verification

- `pixi run --frozen -e platform-ci-test pytest src/platform/tests/test_openfeature_file_flags.py -q`
- `pixi run --frozen -e pyforge-guild platform-ci-local-test`

</intent-contract>
