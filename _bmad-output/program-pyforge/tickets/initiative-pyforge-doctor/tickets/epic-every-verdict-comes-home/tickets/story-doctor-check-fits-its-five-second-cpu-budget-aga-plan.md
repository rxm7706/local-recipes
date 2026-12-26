---
title: "6.14: `doctor check` fits its five-second CPU budget again on the folded tree"
type: chore
ticket: 14
created: '2026-12-17'
status: done
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-every-verdict-comes-home/tickets/story-doctor-check-fits-its-five-second-cpu-budget-aga-plan.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-every-verdict-comes-home/tickets/tickets.toml
  - docs/dreams/pyforge-doctor.md
  - src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `test_check_speed_budget.py` holds `doctor check` against the monorepo root to a median under 5.0 s of CPU
(PRD SM-C1), counting the CPU of the check's own process and of every child process it waits on. Since the move to
BMAD v7 folded the planning store into one program tree, the check sits close enough to that budget that a loaded host
tips it over: the full `pr-preflight` of the planning queue's branch failed the test three times on one commit
(`5fb6b7fbf5`), at medians of 5.10 s and 5.57 s with `--jobs 4` and 5.02 s with `--jobs 2`. The lead session measured
an idle median of 4.88 s on this branch and 4.97 s on the execution branch at `a19a4a270c`.

**What the profile found.** `doctor check` runs three categories: engines (warden's self-check), env (the
credential-hygiene scan) and durability (`sources/marshal.py` `gather`). The durability gather is the move's addition:
doctor Story 83.5 (commit `e129c0ac44`, 2026-12-12) made it read every plan's frontmatter twice, once at `HEAD` and once
in the working tree, each with one `git grep` built by `sources/store.py` `plan_grep_argv`. On this tree those greps
cover 2,263 plans holding 39 MB (444,390 lines). The command handed git four patterns (`-e ^---`, `-e ^status:`,
`-e ^story:`, `-e ^ticket:`). With more than one pattern git cannot search a whole file for its next match; it tests
every line against each pattern. Measured alone on an idle host, each read spent about 1.2 s of CPU in git's worker
threads (about 1.9 s on a loaded host), which is child CPU the budget counts and a Python profiler does not show (`cProfile` sees only the 0.13 s each
read waits in `poll`).

**Approach:** hand git the fence and the three keys as one extended pattern, `^(---|status:|story:|ticket:)` with
`-E`. The set of matched lines is the same by construction (an alternation of the same anchored literals), so git's
output, and every plan's status read from it, is byte-identical; git can now search each file for its next match at
once. Measured alone on an idle host, a read fell from about 1.2 s to 0.3 to 0.5 s of CPU. No check is dropped, no read is skipped, the
child process still goes through `cli_bridge.run_git` (AD-5), and the budget does not move.

Rejected, stated: `-P` (PCRE) was faster still (on a loaded host about 0.45 s a read, against 0.85 s with `-E`) but git may be built without PCRE, and there the
grep would fail and the durability gather would turn to a `ledger-unreadable` WARN, a changed finding. `--max-count` would
stop reading each file early, but a plan whose frontmatter repeats a key could lose its closing fence and so its status.
Reading the working tree as `HEAD` plus a diff would cut the second read entirely but adds two git calls and a merge of
two listings whose equivalence is harder to show; the one-pattern change already puts the check well under 4.0 s.

### Living CAP citations

- spec-pyforge-doctor DOCTOR-REQ-15 and PRD SM-C1 (the five-second budget Story 6.1 first brought `doctor check`
  inside); a fix-forward of Story 6.1. No CAP text and no AD moves.

## Boundaries & Constraints

**Always:**
- The same lines are read: the one pattern matches exactly what the four did, at a revision and in the working tree.
- Every child process goes through `cli_bridge.run_git` (AD-5); exception classes stay rooted at `PyforgeError`.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never move `_BUDGET_SECONDS = 5.0` (`test_check_speed_budget.py:74`) or change how the test measures.
- Never drop a check, skip a plan or change a finding.
- Never edit a the initiative ticket, a `.memlog.md`, a Dream, a `tickets.toml` or a deferred-work ledger from this build.

## Acceptance Criteria

**Given** measured on 2026-12-17 by the lead session with the `pyforge-doctor` environment's python on an idle host,
`main(["check", <root>])` spends a median 4.97 s of CPU on the execution branch at `a19a4a270c` and 4.88 s on the
planning-queue branch, five runs after one warm-up; under the full `pr-preflight` the same test failed three times on
one commit (`5fb6b7fbf5`)
**When** a profile of `doctor check` against the monorepo root names where the CPU goes and the hot path is cut, with no
check dropped and no finding changed
**Then** the median CPU of `doctor check` against the monorepo root, measured as `test_check_speed_budget.py` measures
it on an idle host, is at or below 4.0 s, and `test_check_speed_budget.py` passes inside a full `pr-preflight` with
`--jobs 4` on three runs in a row; `doctor check`'s findings on the monorepo root are the same set before and after
(compared by check id and status)
**And** the profile, its top entries before and after, and the measured medians are written in the Story's plan;
nothing raises the budget

- **AC1 — The idle median is at or below 4.0 s.** Expected: the timing script below (one warm-up, five timed runs,
  CPU of self plus children, stdout swallowed, as the test does) reports a median at or below 4.0 s, on a host with no
  `pyforge-preflight-*` unit active and a one-minute load under 2.

  ```bash
  PYTHONPATH=src/shared/packages/pyforge-doctor/src:scripts pixi run -e pyforge-doctor python - <<'EOF'
  import contextlib, io, os, statistics
  from pyforge.doctor.__main__ import main
  cpu = lambda: (t := os.times()) and t.user + t.system + t.children_user + t.children_system
  runs = []
  for i in range(6):
      c0 = cpu()
      with contextlib.redirect_stdout(io.StringIO()):
          main(["check", "."])
      runs.append(cpu() - c0)
  print(statistics.median(runs[1:]), runs[1:])
  EOF
  ```

- **AC2 — The findings are the same.** Expected: `doctor check --json` on the root before and after the change differ
  only in `generated_at`; the text output is identical.

  ```bash
  pixi run -e pyforge-doctor python -m pyforge.doctor check --json .
  ```

- **AC3 — The new test fails on the unoptimized read and passes on the change.** Expected: it fails on `084df4056c`'s
  `store.py` (four `-e` patterns) and passes after.

  ```bash
  pixi run -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py -q -k one_extended_pattern
  ```

- **AC4 — Doctor's suites and the speed test pass.** Expected: each exits 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-test
  pixi run -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC5 — The test passes inside three full `pr-preflight` runs in a row (`--jobs 4`).** The lead session's to run; a
  build session does not run `pr-preflight`.

  ```bash
  TMPDIR=$HOME/.cache/pyforge-preflight-tmp PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight -- --jobs 4
  ```

</intent-contract>

## Verification

Measured on 2026-12-17 in the build lane (`v7-build-doctor-6-14`, cut from `084df4056c`), against the lane's root, with
the `pyforge-doctor` environment's python and its `bin/` on `PATH` (so warden finds `deptry` and `osv-scanner`, as under
`pixi run`). "Before" is the lane's tree with `sources/store.py` as it stood at `084df4056c`; "after" is commit
`55a21051e1` in rounds 1 and 2 and `4d6032d7cf` in rounds 3 and 4 (the amend between them changed only two docstrings
and the commit message). Every timing ran with no `pyforge-preflight-*` unit active; the one-minute load was 1.5 to
1.9 in rounds 1 and 2 and 1.8 to 2.4 in rounds 3 and 4, so rounds 1 and 2 are the measure.

**Medians (CPU, self plus children; one warm-up, five timed runs):**

| Round | Code | Five timed runs (s) | Median (s) |
|---|---|---|---|
| 1 | before | 3.70, 3.72, 3.84, 3.82, 3.92 | 3.82 |
| 1 | after | 2.59, 2.61, 2.52, 2.51, 2.48 | 2.52 |
| 2 | after | 2.57, 2.60, 2.58, 2.55, 2.74 | 2.58 |
| 2 | before | 3.82, 4.04, 3.80, 3.94, 4.23 | 3.94 |
| 3 | after | 2.90, 3.26, 2.84, 2.87, 2.80 | 2.87 |
| 4 | after | 2.61, 2.47, 2.46, 2.61, 2.62 | 2.61 |
| 4 | before | 4.17, 4.04, 4.48, 4.50, 4.18 | 4.18 |

The cut is about 1.3 s a run, a third of the check's CPU. The wall time of a run hardly moves on an idle host (about
2.0 s either way: git's worker threads ran the old reads in parallel), so the gain is CPU, which is what the budget
judges and what a loaded host is short of. The lane's "before" reads lower than the lead's 4.88 s on the same commit;
the build did not establish why (the lead's root, or the host's state after a preflight, are the likely differences).
Under load (a full `pr-preflight` running beside it, load 15 to 30) the before-code's durability gather alone spent
4.0 to 4.3 s of child CPU a run.

**Where the CPU goes, per category (idle, third iteration in one process):**

| Category | before: self / child CPU (s) | after: self / child CPU (s) |
|---|---|---|
| engines (warden self-check) | 0.01 / 0.13 | 0.00 / 0.14 |
| env (credential-hygiene scan) | 1.56 / 0.20 | 1.51 / 0.19 |
| durability (plans at `HEAD` and in the working tree) | 0.07 / 1.88 | 0.06 / 0.66 |

**One read alone (`git grep` over the 2,263 plans; user + system CPU, two runs each):** on an idle host, at `HEAD`
1.25 to 1.31 + 0.05 s with four patterns against 0.42 to 0.45 + 0.05 s with the one extended pattern, and in the
working tree (`--untracked`) 1.13 to 1.18 + 0.06 s against 0.28 + 0.03 to 0.05 s; under load (a full `pr-preflight`
beside it, load about 14), 1.94 + 0.08 s against 0.73 + 0.12 s at `HEAD` and 1.83 + 0.10 s against 0.50 + 0.10 s in
the working tree. The two outputs are byte-identical, measured at the build lane's earlier commit, before this plan was committed: sha256 `279abb79991b0c86…` at `HEAD` and `f65d2b85e8db9d2a…` in the
working tree, for both forms.

**Profile (`cProfile`, one run after a warm-up, idle; sorted by cumulative time; paths shortened).** The profile sees
the check's own process only: the git reads appear as time waiting in `poll`, and their CPU, spent in git's worker
threads, is the child CPU the table above counts.

```text
before: 13965722 function calls (12192489 primitive calls) in 4.487 seconds
   ncalls  tottime  cumtime  function
        1    0.000    4.487  doctor/__main__.py:710(_run_check)
        1    0.002    3.942  doctor/__main__.py:644(_gather_env)
        1    0.106    3.940  doctor/checks/env_hygiene.py:866(gather)
     1586    0.077    2.991  doctor/checks/env_hygiene.py:811(_scan_file)
652143/125  0.222    2.349  ast.py:502(visit)
642723/125  0.546    2.348  doctor/checks/env_hygiene.py:708(generic_visit)
     3842    0.001    2.180  doctor/checks/env_hygiene.py:727(visit_FunctionDef)
    16785    0.012    1.011  doctor/checks/env_hygiene.py:781(visit_Assign)
        1    0.028    0.843  doctor/checks/env_hygiene.py:255(_discover_python_files)
      494    0.565    0.565  {method 'poll' of 'select.poll' objects}
        4    0.000    0.467  doctor/cli_bridge.py:71(run_git)
        1    0.001    0.429  doctor/sources/marshal.py:422(gather)
      125    0.410    0.410  {built-in method builtins.compile}
        2    0.004    0.372  doctor/sources/ledger.py:204(plan_statuses_at)
        2    0.000    0.258  doctor/sources/ledger.py:168(_git_grep)
        1    0.000    0.205  doctor/checks/env_hygiene.py:208(_git_ignored_dirs)

after: 13969218 function calls (12195985 primitive calls) in 4.355 seconds
        1    0.000    4.356  doctor/__main__.py:710(_run_check)
        1    0.002    3.909  doctor/__main__.py:644(_gather_env)
        1    0.090    3.908  doctor/checks/env_hygiene.py:866(gather)
     1586    0.086    2.974  doctor/checks/env_hygiene.py:811(_scan_file)
652143/125  0.224    2.331  ast.py:502(visit)
642723/125  0.548    2.331  doctor/checks/env_hygiene.py:708(generic_visit)
     3842    0.001    2.163  doctor/checks/env_hygiene.py:727(visit_FunctionDef)
    16785    0.012    1.004  doctor/checks/env_hygiene.py:781(visit_Assign)
        1    0.028    0.843  doctor/checks/env_hygiene.py:255(_discover_python_files)
      743    0.464    0.464  {method 'poll' of 'select.poll' objects}
      125    0.406    0.406  {built-in method builtins.compile}
        4    0.000    0.364  doctor/cli_bridge.py:71(run_git)
        1    0.001    0.328  doctor/sources/marshal.py:422(gather)
        2    0.004    0.272  doctor/sources/ledger.py:204(plan_statuses_at)
        1    0.000    0.199  doctor/checks/env_hygiene.py:208(_git_ignored_dirs)
        2    0.000    0.161  doctor/sources/ledger.py:168(_git_grep)
```

**Findings, before and after.** `doctor check` on the lane's root reads `10 finding(s) -- 7 ok, 2 warn, 1 fail` both
times. The text output is byte-identical; the `--json` output differs only in `generated_at`. By `(source, check,
status)` the two sets are equal.

**Red, then green.** `test_the_plans_are_read_by_one_extended_pattern_that_matches_the_lines_the_four_did`
(`tests/unit/test_sources_store.py`, the package half) failed on the unoptimized `store.py` at its first assertion
(`assert (4 == 1)`: four `-e` patterns) and passes on `4d6032d7cf`. Its second half builds a store with the testing
kit, with body lines that look like a key or a fence (`status: in the body`, `----`, an indented key, `statuses:`,
`storyline:`, an empty `ticket:`) and an untracked plan, and checks that the one pattern's output equals the
four-pattern output at `HEAD` and in the working tree.

## Result (2026-12-17)

- `sources/store.py` `plan_grep_argv` hands git one extended pattern, `^(---|status:|story:|ticket:)`, built from the
  same constants as before; its docstring says why.
- The idle median of `doctor check` against the root fell from 3.82 to 3.94 s to 2.52 to 2.58 s of CPU, at or below
  4.0 s with about 1.4 s to spare; findings are unchanged; the budget did not move.
- One test added to `tests/unit/test_sources_store.py` (package half), red first.
- Not done by this build: AC5, three full `pr-preflight` runs in a row with `--jobs 4` (the lead's to run).

### Review and `done`, 2026-12-17 (the lead session)

- One full review, by a separate session (operator ruling (bx)): PASS, no send-back, three low deferrals, each fixed at
  integration by the lead session: the test's `body` gains empty and tab-separated `status:` and `story:` lines (a
  regex that needs a trailing space after `status:` or `story:` now reds it, shown on a scratch mutant; the earlier body
  passed it); the entry's Surface names `tests/unit/test_sources_store.py`; this plan's sha256 sentence says when the
  hashes were taken. As the reviewer measured: idle medians 3.83-3.86 s before and 2.59-2.65 s after; 13 of 15 mutants
  red before the body fix; output byte-identical to the four-pattern form in 10 of 10 fuzz comparisons; doctor package
  half 3219 passed, live half 1628 passed.
- Operator ruling (cq), 2026-12-17, 'Close on a load check (Recommended)': the Story closes on a load check, and its
  Given carries the corrected idle figure (3.7-4.2 s before the fix; the lead's earlier 4.88-4.97 s was taken without
  the environment's `bin` on `PATH`). The load check: `test_check_speed_budget.py` passed with 16 busy loops running on
  this 16-CPU host (4 passed, rc 0); the lead's own timing under the same load gave a median of 4.55 s (load average
  15.6), and 2.46 s idle. The budget and its statistic did not move.
- Open: nothing of this Story's. The speed budget's margin under full saturation is about 9%; an ordinary preflight
  load is well below that.

