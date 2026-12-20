---
title: "117.57: The preflight's tests fix the core count they run on"
type: bugfix
ticket: 57
created: '2026-12-11'
status: done
story: 117-57-the-preflight-s-tests-fix-the-core-count-they-run-on
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/tests/unit/test_preflight_concurrency.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_docs_site_mutex.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_lane_identity.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Story 117.3 made the preflight admit a lane only while its weight fits the free cores. `run_preflight` takes the core count from `logical_cores` when a caller passes it, else from the host (`_logical_core_count`, the process's CPU affinity). Sixteen test functions in three steward test files run several lanes at once and pass `jobs` but not `logical_cores`, so on a host with fewer cores than the lanes they need in flight, admission holds a lane back: fourteen go red, and two pass without running what they test:
- `test_preflight_docs_site_mutex.py::test_a_lane_with_a_service_key_and_the_docs_site_key_takes_both_without_deadlock` and `test_preflight_lane_identity.py::test_a_stop_marks_only_the_twin_it_terminated` failed `steward-test (1)` on pull request #2542 twice, attempts 1 and 2 of run 48765451303, and nothing else failed. That pull request changes no steward file.
- Pinned with `taskset`, both fail every time at two cores and pass at three and four. Across the steward unit tests whose names hold `preflight`, fifteen test ids (fourteen functions, one parametrized twice) fail at one core and four at two.
- The independent review found two more in `test_preflight_concurrency.py`. At one core `test_lanes_running_at_a_stop_are_journaled_from_their_own_results` passes, but its lane `a` crashes on a five-second wait for `b` ("lane a@pyforge-steward crashed: AssertionError: assert False"), so `b` and `c` run with no stop in progress; `test_sigint_between_reduced_segments_cancels_lane` passes after 30 s, because the lane it interrupts is admitted only once a 30-second sleeper ends.

**Approach:** each of the three files gains `LOGICAL_CORES = 8`, and the `run_preflight` call of each of the sixteen functions passes `logical_cores=LOGICAL_CORES`, as `test_preflight_critical_path.py` already passes `logical_cores` to `run_preflight`. Eight is above every `jobs` value these tests pass (2 to 4), so the pool, not the host, bounds the lanes in flight; with the critical-path flag off, admission ignores the count, so the verdict is the same either way.

Ledger key: `117-57-the-preflight-s-tests-fix-the-core-count-they-run-on`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 (the preflight answers within a measured budget; realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Each test keeps every assertion it had; only the core count it runs under is fixed.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never change `preflight.py` or any other preflight source.
- Never patch `_logical_core_count` globally; the tests use the parameter Story 117.3 made for them.
- Never add a flag, a capability or an architecture decision.

## Acceptance Criteria

**Given** fifteen test ids of the steward preflight files fail on a one-core host and four on a two-core host, and two more pass there without running what they test, because they read the host's core count
**When** each of their `run_preflight` calls passes `logical_cores=LOGICAL_CORES`
**Then** the same runs, at one core and at two, report no failure, and the two others run their stop and interrupt paths
**And** this Story's own pull request passes `steward-test`

- **AC1 — No preflight test fails at one or two cores.** Expected: each run ends with no `FAILED` line.

  ```bash
  taskset -c 0 pixi run --frozen -e pyforge-steward python -m pytest -q -p no:cacheprovider -p no:randomly src/shared/packages/pyforge-steward/tests/unit/ -k preflight
  taskset -c 0,1 pixi run --frozen -e pyforge-steward python -m pytest -q -p no:cacheprovider -p no:randomly src/shared/packages/pyforge-steward/tests/unit/ -k preflight
  ```

- **AC2 — The pull request's `steward-test` passes.** Expected: on pull request #2542, which carries this Story with doctor Story 85.1, every `steward-test` shard concludes `pass`.

  ```bash
  gh pr checks 2542 --repo rxm7706/local-recipes
  ```

</intent-contract>

## Result (2026-12-11)

- Red, before the change: `taskset -c 0` gave 15 failed and 717 passed; `taskset -c 0,1` gave 4 failed and 728 passed. The four at two cores are the two CI reported and two that CI's task never reached, `test_three_sleeping_lanes_finish_under_two_seconds_with_overlapping_offsets` (`assert 2.12... < 2.0`) and `test_late_lane_killed_at_registration_after_stop_on_red` (`assert 0 < 0`), each of those two failing three runs of three. The task runs `test_preflight_concurrency.py` in a second segment after `&&`, which the first segment's failure stopped.
- Cause, isolated: the fifteen failing ids, run at one core with `_logical_core_count` patched to return 8 (a scratch pytest plugin, not committed), gave 15 passed.
- After the fourteen: AC1 at `8c8e869e1c` gave 732 passed at one core (225.4 s) and 732 passed at two (186.0 s); the independent review's own run agreed (230.8 s and 193.3 s).
- Final, with all sixteen: AC1 gave 732 passed at one core (187.5 s) and 732 passed at two (184.2 s).
- The two the review found, at one core: before, the first passed in 5.67 s with lane `a` crashed and the second in 30.08 s; after, the first passes in 0.42 s with only lane `c`'s own planned failure, and the second in 0.13 s.
- Reviewed independently before landing. Its findings changed this record and the Dream entry: the ledger row and the TEA matrix, the two tests above, when `a`@other started, the count other tests already pass, the repository's visibility, and this Result's after-change runs. Left as they were: the wall-clock bounds the changed tests already carried (`elapsed < 2.0`, `OVERLAP_SECONDS = 0.6`, ten-second marker waits); all fifteen ids passed on one core shared with three CPU-bound processes in the review's run.

## Criteria from v6 epics.md (Story 117.57)

As the operator whose pull request into the execution branch failed `steward-test` on two tests it does not touch,
I want every preflight test whose verdict depends on how many lanes run at once to pass a fixed core count,
So that the host's own cores never decide whether those tests pass.

**Type:** fix • **Effort:** S • **Deps:** 117.3 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix to tests)
**Surface:** `src/shared/packages/pyforge-steward/tests/unit/test_preflight_concurrency.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_docs_site_mutex.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_lane_identity.py` (each gains `LOGICAL_CORES = 8`; the `run_preflight` call of each of sixteen tests passes `logical_cores=LOGICAL_CORES`)
**Spec:** `planning-artifacts/specs/spec-117-57-the-preflight-s-tests-fix-the-core-count-they-run-on.md`
**Given** Story 117.3's admission takes the core count from the host unless `run_preflight` is given `logical_cores`, so `test_a_lane_with_a_service_key_and_the_docs_site_key_takes_both_without_deadlock` and `test_a_stop_marks_only_the_twin_it_terminated` failed `steward-test (1)` on pull request #2542 twice (run 48765451303), and fifteen test ids of the steward preflight files fail at one core and four at two, while two more pass at one core without running what they test (the station Dream's entry of 2026-12-11; the operator's "Do this task here")
**When** the `run_preflight` call of each of those sixteen test functions passes `logical_cores=LOGICAL_CORES`, eight
**Then** `taskset -c 0` and `taskset -c 0,1` runs of `pytest src/shared/packages/pyforge-steward/tests/unit -k preflight` in `-e pyforge-steward` report no failure, where they reported fifteen and four, and at one core the two others run their stop and interrupt paths in under a second
**And** no assertion and no preflight source line changes, and this Story's own pull request passes `steward-test`
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8748, the archived Story 117.57's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); no AD moves
