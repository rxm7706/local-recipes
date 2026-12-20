---
title: "117.56: The hook's receipt, push and tool tests run the hook in-process"
type: chore
ticket: 56
created: '2026-12-05'
status: done
story: 117-56-the-hook-s-receipt-push-and-tool-tests-run-the-hook-in-process
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["tests/scripts/test_pre_shell_hook.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/tickets/story-the-subprocesses-the-heaviest-preflight-lanes-te-plan.md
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

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change).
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
  branch's median CPU is lower by at least 30 CPU-seconds, and every test passes.
  - Amended 2026-12-05 by the operator's ruling ("Amend gate, land"), after the measurement: the gate was 40.
    Story 117.55's 53.1 CPU-seconds for 717 launches (74 ms each) were recorded under xdist, with the recorder's
    overhead. A launch without xdist costs about 55 ms. The `git` calls the hook makes itself stay in-process. So no
    change within this story's boundaries reaches 40 without xdist. The lane, which runs under xdist, saves more than
    the projection (AC5).
- **AC5: the lane is faster.** Run `pyforge-doctor-scripts-test` three times on main's files and three times on the
  branch, the same day, and record each run's wall and CPU. The branch's median CPU is lower, and no median grows by
  more than 10% and 2 seconds.

## Verification

- `pixi run --frozen -e pyforge-ci pytest tests/scripts/test_pre_shell_hook.py -q`
- `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test`

</intent-contract>

## Measurements (interactive build, 2026-12-05)

Built interactively on branch `hook-tests-in-process-2026-12-05` from `a754280e49`. The code is commits `47486a88a5`,
`3bf02e3292`, `d06137eff6` and `23d08c45a8`; the last three close the three independent reviews' findings (below). The
timings are of `3bf02e3292`; the later two add no work to a call that does not hang. Main's file is `origin/main`'s
`tests/scripts/test_pre_shell_hook.py` at `a754280e49`, copied into the same worktree for its runs. Runs alternate
main's file and the branch, one at a time, on one machine. Each run is its own `systemd-run --user` unit with CPU
accounting; CPU is the unit's user plus system time, the whole process tree.

**AC1 (met).** `test_117_56_hook_child_starts_no_hook_process` fails on main's `_hook_child` with
`AssertionError: _hook_child launched pre-shell.py` and passes on the branch.

**AC2 (met).** `test_117_56_hook_child_still_reports_a_crash_in_main` fails on main's file with `TypeError:
_hook_child() got an unexpected keyword argument 'hook_path'` and passes on the branch: a hook copy whose `main()`
raises fails with `crash: RuntimeError: planted crash`. Two tests hold the watchdog, each with it set to 0.5 s: a hook
copy whose `main()` sleeps, and the real hook with a `git` on `PATH` that sleeps. Both fail with `crash: the hook ran
past 0.5 s`, and no timer is left armed. The second fails on `47486a88a5`'s watchdog with `DID NOT RAISE`.

**AC3 (met).** `test_in_process_runs_match_the_real_process` runs 48 more cases both ways, with equal exit code,
stdout and stderr. It checks that each real run exits 0 without a traceback and gives the case's verdict:

- `git-push-to-main`, `git-push-skips-pre-push-hook`, `gh-pr-merge-admin`, `preflight-receipt-hand-post` and
  `protected-ref-deletion` denied, and `git push origin feature-x` allowed, each in Claude's `PreToolUse`, Cursor's
  `beforeShellExecution` and Cursor's captured `preToolUse:Shell` shape (18);
- `outward-mcp-submission` denied, and the same call with `dry_run` allowed, each in the three MCP envelopes (6);
- Antigravity (16): governed `write_file`, `edit_file` and `edit_file:multi` denied, with no `hookEventName` too,
  and allowed as `PostToolUse`; `pixi add` and an MCP submission denied; a read, an ordinary write, an `echo` and the
  captured dry-run MCP call allowed; the unverified tools with `TargetFile`, `Path` and `CommandLine`, both ways;
- Antigravity calls with unreadable args failing closed: `run_command`, `write_file`, `edit_file`, `call_mcp_tool` (4);
- the loop home: `~/.bmad-loops/pyforge-x` from Claude and, relative, from agy's hook cwd, and `BMAD_LOOP_HOME_ROOT`
  absolute and relative, all denied (4).

It also runs a hook copy whose tree holds no pyforge-core source on a loop-home deletion, and the in-process run
matches a real interpreter's. In `pyforge-ci`, where pyforge-core is not installed, both exit 2 (`cannot load
pyforge.core.loop_home`). On `47486a88a5`'s runner the in-process run denied instead, using the pyforge-core this test
process has on its own path. Where pyforge-core is installed (`pyforge-guild`), both deny.

**AC4 (met, against the amended gate).** `pixi run --frozen -e pyforge-ci pytest tests/scripts/test_pre_shell_hook.py
-q -p no:cacheprovider`, without xdist, on `3bf02e3292`:

| Files | Runs: wall, CPU | Medians: wall, CPU | Tests |
|---|---|---|---|
| main's | 76.4 s, 77.3; 73.9 s, 74.7; 75.5 s, 76.3 | 75.5 s, 76.3 | 734 passed |
| the branch | 42.1 s, 41.9; 42.0 s, 41.9; 42.7 s, 42.6 | 42.1 s, 41.9 | 738 passed |

The branch's median CPU is 34.4 CPU-seconds lower (-45%), and its median wall 33.5 s lower. That meets the amended
30 CPU-second gate; it misses the original 40. A first set on `47486a88a5`, before the review's fixes, gave
74.5 against 39.8 CPU-seconds: the fixes cost about 2 CPU-seconds.

**AC5 (met).** `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` (`-n auto --dist loadgroup`), on
`3bf02e3292`:

| Files | Runs: wall, CPU | Medians: wall, CPU | Tests |
|---|---|---|---|
| main's | 21.7 s, 232.6; 19.7 s, 228.2; 22.6 s, 234.7 | 21.7 s, 232.6 | 1635 passed, 110 skipped (third: 1636, 109) |
| the branch | 16.1 s, 158.9; 16.4 s, 158.3; 18.5 s, 171.5 | 16.4 s, 158.9 | 1639 passed, 110 skipped (third: 1640, 109) |

The lane's median CPU is 73.7 CPU-seconds lower (-32%) and its median wall 5.3 s lower. Under xdist each launch costs
more than without it, so the lane saves about twice what the module saves alone. In the third pair one test that
skips in the others ran, on main's files and on the branch alike.

## Review (2026-12-05)

An independent reviewer read `47486a88a5` and returned FAIL, with one blocking finding:

- **Blocking.** The watchdog raised `TimeoutError`, an `OSError`. The hook catches `OSError` around each `git` call
  and file read, so a hang there ended in a verdict. Fixed: the watchdog raises a `BaseException` subclass, and a call
  it interrupted fails even if something caught it. A test hangs `git` itself.
- **Should-fix.** `_run_in_process` put the hook's directory in front of this test process's own `sys.path`, which
  holds a conftest's pyforge-core source path. A hook copy without pyforge-core then gave a verdict where a real
  interpreter exits 2. Fixed: the call starts with the `sys.path` a real interpreter starts with under its
  environment, asked of one once per environment, and no `pyforge` module is preloaded. A parity case holds it.
- **Nits, all fixed.** `SIGALRM` is blocked while `_run_in_process` restores the process. The watchdog restores its
  handler on every path. The hang tests use 0.5 s, not 0.2. `_names_the_hook` reads bytes. The parity test asserts
  each case's verdict and gains the variants listed under AC3. Three comments no longer say the 157.x and 158.2
  nodes run the hook as a subprocess.

A second independent reviewer read `3bf02e3292` and returned FAIL, with one blocking finding:

- **Blocking.** The no-core parity case expected exit 2 everywhere, which holds only where pyforge-core is not
  installed. In `pyforge-guild`, which other specs' verification runs this file in, the test failed. Fixed: the case
  asks a real interpreter whether `pyforge.core.loop_home` is importable, and expects exit 2 only where it is not and a
  deny where it is; the in-process run equals the real one in both.
- **Nits, all fixed.** The watchdog re-arms an outer `ITIMER_REAL`, with its interval, on every path, after the handler
  is restored. A timer that fired just before `SIGALRM` is blocked no longer skips the restore, and the restore also
  puts back `sys.stdout` and `sys.stderr`. The module docstring no longer calls the rule layer a subprocess.

A third independent reviewer read `d06137eff6` and returned PASS. It ran the module in `pyforge-ci` (serially and with
`-n 4`) and in `pyforge-guild`, each 738 passed. It fired the watchdog 4,200 times at random points in the first 8 ms
of a call, and after every call the signal mask, handler, timer, streams, cwd, environment, `sys.path`, `argv` and
modules were as before. Its nits, fixed in `23d08c45a8`: the pyforge-core probe runs in the case's own cwd and environment;
the installed-core branch compares stderr too; the watchdog arms its timer before the `try` that cancels it; the module
docstring names the three tests that still start a real interpreter.

### Known limits

- The watchdog is a `SIGALRM` timer, so `_hook_child` needs the main thread; pytest and xdist workers run tests there.
- In one of the third review's probe runs, the watchdog interrupted Python's import machinery and a subprocess's
  cleanup, and the run hung on a lock instead of failing; nine reruns did not reproduce it. The watchdog fires only
  after a call has run for 15 seconds, so this needs a hook that already hangs; the cost is then a hung run rather
  than a failed test, never a wrong verdict.
- What the no-core parity case proves depends on the environment. It shows the in-process run ignores this test
  process's own path only where pyforge-core is not installed, as in `pyforge-ci`, which runs the lane.
- `_real_sys_path` keys a real interpreter's `sys.path` on the variables that change it, not on `HOME`. A test whose
  `HOME` held a user site directory would see the wrong path; none does.
- Main's file ran in this worktree, not in the primary checkout; both sets of runs share one checkout and one
  environment.

## Criteria from v6 epics.md (Story 117.56)

As the operator waiting on a follow-up commit's preflight,
I want the hook tests that run `pre-shell.py` once per payload in a fresh interpreter to run it in-process, as the rest of the file does,
So that `pyforge-doctor-scripts-test` stops paying about 74 ms of interpreter start for each of 708 payloads.

**Type:** chore • **Effort:** S • **Deps:** 117.37, 117.55, 157.3 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `tests/scripts/test_pre_shell_hook.py` (`_hook_child` runs through `_run` under a 15-second watchdog and takes a `hook_path`; the parity test gains a case per rule and payload shape; a new test that `_hook_child` starts no `pre-shell.py` process)
**Spec:** `planning-artifacts/specs/spec-117-56-the-hook-s-receipt-push-and-tool-tests-run-the-hook-in-process.md`
**Given** 117.55's profile: 717 launches of `.claude/hooks/pre-shell.py` used 53.1 of `pyforge-doctor-scripts-test`'s 140.1 recorded CPU-seconds, 708 of them through `_hook_child`, which 38 test functions of Stories 157.3, 157.4, 158.1, 158.2 and 158.6 reach; and Story 117.37's `_run` already runs the hook in-process at about 4 ms a call (the station Dream's entry of 2026-12-05; operator ruling "Yes, mint both")
**When** `_hook_child` runs the hook through `_run`
**Then** each payload's verdict, reason, exit code and crash check is the one a real interpreter gives, held by the parity test for every roster rule and payload shape those tests judge, and `_hook_child` starts no `pre-shell.py` process
**And** the module's median CPU, three runs each on main's file and the branch the same day, falls by at least 30 CPU-seconds (40 until the operator's ruling of 2026-12-05, "Amend gate, land": a launch costs about 55 ms without xdist, not 117.55's 74 ms under xdist), `pyforge-doctor-scripts-test`'s median CPU is lower with no median growing by more than 10% and 2 seconds, and the hook, the roster and every assertion stay as they are
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8732, the archived Story 117.56's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); no AD moves
