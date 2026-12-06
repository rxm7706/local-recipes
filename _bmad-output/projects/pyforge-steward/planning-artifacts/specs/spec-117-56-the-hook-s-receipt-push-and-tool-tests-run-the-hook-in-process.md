---
title: "117.56: The hook's receipt, push and tool tests run the hook in-process"
type: 'chore'
created: '2026-12-05'
status: 'backlog'
story: 117-56-the-hook-s-receipt-push-and-tool-tests-run-the-hook-in-process
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["tests/scripts/test_pre_shell_hook.py"]
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-55-the-subprocesses-the-heaviest-preflight-lanes-tests-start-are-profiled.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Story 117.55 profiled the subprocesses the tests of the six heaviest preflight lanes start (2026-12-05,
`b5d5fb5a76`).
- In `pyforge-doctor-scripts-test`, 717 launches of `.claude/hooks/pre-shell.py` from
  `tests/scripts/test_pre_shell_hook.py` used 53.1 of the recorded run's 140.1 CPU-seconds, about 74 ms each.
- 708 of them come from `_hook_child`. That helper serves 38 test functions of Stories 157.3, 157.4, 158.1, 158.2 and
  158.6, directly or through `_assert_denied_with`, `_assert_allowed` and the Antigravity helpers, and runs each payload
  in a real interpreter (`_run_process`). It asserts first that the child left no traceback on stderr, so a crash never
  counts as proof (ruling D49).
- The other 9 run a real interpreter on purpose: `test_in_process_runs_match_the_real_process` (7),
  `test_a_failed_import_exits_2_naming_the_hook_and_the_module` (1) and
  `test_158_1_unknown_payload_with_a_prefixed_name_fails_closed` (1).
- The rest of the file already runs the hook in-process. Story 117.37's `_run` compiles the script once and executes it
  as a fresh `__main__`, with the call's cwd, environment, stdin and argv, at about 4 ms a call. The parity test holds
  it to a real interpreter for each kind of result.
- The hook's `__main__` guard catches any exception raised in `main()`, prints its traceback to stderr and exits 2.
  `_run` captures that stderr, so `_hook_child`'s crash check reads the same text in-process. An exception raised
  while the module body is still loading, outside `main()`, escapes `_run` as the test's own error. That still fails
  the node, so D49 holds, but the message is not `crash: …`.
- Removing the launches' cost entirely projects at most 3.0% of the follow-up lane work Story 117.50 measured over
  twenty pairs.

**Approach:** `_hook_child` runs the hook through `_run` instead of `_run_process`.
- **The crash check stays:** a traceback on the result's stderr still raises `crash: <its last line>`.
- **A hook path:** `_hook_child` gains a `hook_path` keyword, passed on to `_run`, so a test can run a hook copy.
- **A watchdog:** `_run_process` stops a call after 15 seconds, and the in-process path has no timeout. Each in-process
  `_hook_child` call therefore runs under a 15-second watchdog that raises in the test, failing that test only and
  never the xdist worker. For example, a `signal.setitimer(signal.ITIMER_REAL, 15)` handler raising `TimeoutError`
  (tests run on the worker's main thread), cancelled when the call returns.
- **Parity:** `test_in_process_runs_match_the_real_process` gains cases, each run both ways with equal exit code,
  stdout and stderr:
  - one denied command for each roster rule id that the tests through `_hook_child` judge: `git-push-to-main`,
    `git-push-skips-pre-push-hook`, `gh-pr-merge-admin`, `preflight-receipt-hand-post`, `protected-ref-deletion`, and
    the MCP-submission, Antigravity and loop-home rules the 158.x tests judge;
  - one allowed command;
  - each payload shape `_hook_child` is given (Claude, Cursor shell, Cursor captured, MCP, Antigravity).
- **Real interpreters stay:** the parity test, the failed-import test and
  `test_158_1_unknown_payload_with_a_prefixed_name_fails_closed` keep `_run_process`.

Ledger key: `117-56-the-hook-s-receipt-push-and-tool-tests-run-the-hook-in-process`.

### Living CAP citations

- spec-pyforge-steward CAP-175 / FR-49 (realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Keep D49: a node whose hook raised still fails with `crash: …`.
- Keep every assertion and every command each test judges.

**Never:**
- Never change `.claude/hooks/pre-shell.py`, the roster, or a deny reason.
- Never remove or weaken an assertion, skip or re-mark a test, or change a coverage report or floor.

## Acceptance Criteria

**Given** the tests that call `_hook_child`
**When** they run
**Then** the hook runs in-process for each of their payloads
**And** each verdict, reason and crash check is the one a real interpreter gives

- **AC1: no hook process per payload.** A new test patches `subprocess.run` and `subprocess.Popen` to fail on a call
  whose argv names `pre-shell.py`, letting every other call through (the hook runs `git` itself). It then calls
  `_hook_child` on a denied and an allowed payload, and both return. On main's file it fails, which is the red first.
- **AC2: a crash still fails.** `_hook_child(..., hook_path=<a copy whose main() raises>)` fails with an
  `AssertionError` whose message starts `crash:`.
- **AC3: parity.** The parity test runs the cases the Approach lists both ways, with equal exit code, stdout and
  stderr.
- **AC4: the module is faster.** Run `tests/scripts/test_pre_shell_hook.py` alone, three times on main's file and three
  times on the branch, the same day, in `pyforge-ci`, without xdist. Record each run's wall, CPU and test count. The
  branch's median CPU is lower by at least 40 CPU-seconds, and every test passes.
- **AC5: the lane is faster.** Run `pyforge-doctor-scripts-test` three times on main's files and three times on the
  branch, the same day, and record each run's wall and CPU. The branch's median CPU is lower, and no median grows by
  more than 10% and 2 seconds.

## Verification

- `pixi run --frozen -e pyforge-ci pytest tests/scripts/test_pre_shell_hook.py -q`
- `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test`

</intent-contract>
