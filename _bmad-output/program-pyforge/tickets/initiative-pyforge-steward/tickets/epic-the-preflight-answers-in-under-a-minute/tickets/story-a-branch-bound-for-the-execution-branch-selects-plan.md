---
title: '71.15: A branch bound for the execution branch selects its preflight lanes against that branch, and its receipt names its base'
type: chore
ticket: 15
created: '2026-12-17'
status: done
spec: spec-pyforge-steward
difficulty: 'medium'
baseline_revision: '50a016ef4a'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py", "scripts/preflight_receipt_check.py", "scripts/pre_push_preflight.sh", ".github/workflows/detectors.yml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "docs/how-to/run-and-read-pr-preflight.md", "docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_base.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_stranded_lane.py", "tests/scripts/test_preflight_receipt_check.py", "tests/scripts/test_pre_push_preflight_scope.py", "tests/scripts/test_pre_shell_hook.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-answers-in-under-a-minute/tickets/tickets.toml
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md
  - docs/how-to/run-and-read-pr-preflight.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - docs/governance/guild-roster.json
warnings: []
deferred:
  - summary: >-
      The pre-push hook's `gh pr list` lookup of an open pull request's base is bounded at 20 s only where `timeout`
      exists, so on a stock macOS shell, which has none, it is unbounded.
    evidence: |-
      2026-12-17, the separate review of Story 71.15 (its first deferral); the owner is a steward follow-up of Story
      71.15. `scripts/pre_push_preflight.sh` sets `bound=(timeout 20)` only when `command -v timeout` finds it; the
      reviewer verified the bound with `timeout` present (a hanging fake `gh` gave no base after 20 s).
    location: scripts/pre_push_preflight.sh:180
    severity: low
  - summary: >-
      Under pre-commit the pre-push hook sees only the first pushed ref, so a push of a branch bound for the execution
      branch together with `main` runs against the execution branch's base while `main` is pushed too.
    evidence: |-
      2026-12-17, the separate review of Story 71.15 (its second deferral). `scripts/pre_push_preflight.sh` reads the
      pre-commit form's single `PRE_COMMIT_REMOTE_BRANCH`; the hook already states this limit, and `main` is guarded on
      the server by its pull request.
    location: scripts/pre_push_preflight.sh:30
    severity: low
  - summary: >-
      The hook's `gh pr list --head <branch>` takes the first of possibly several open pull requests, or a fork's branch
      of the same name; a wrong pick can only narrow the local run, and the receipt check then rejects it for a pull
      request into `main`.
    evidence: |-
      2026-12-17, the separate review of Story 71.15 (its third deferral). `scripts/pre_push_preflight.sh` reads
      `.[0].baseRefName` of the list; the reviewer judged the failure safe.
    location: scripts/pre_push_preflight.sh:182
    severity: low
  - summary: >-
      No test pins `base` on the preflight's interrupt record or its reuse record, nor the base ref of the dirty-tree
      snapshot; and the receipt's record-base check is redundant with the base-keyed record path.
    evidence: |-
      2026-12-17, the separate review of Story 71.15 (its seventh deferral): mutants M26 (the interrupt record,
      `preflight.py`, now line 2457), M29 (the reuse record, now line 2053), M28 (the snapshot's `update-ref`,
      `preflight_ci.py`, now line 652) and M9 (`preflight_receipt.py:255`) survived. The reviewer verified the real
      behaviour of each as correct.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py:2457
    severity: low
---

# 71.15: A branch bound for the execution branch selects its preflight lanes against that branch, and its receipt names its base

## Intent

Lane selection read every diff against `refs/remotes/origin/main`, a constant (`preflight_ci.py` `BASE_REF`). The BMAD
v7 execution branch is about 1,285 commits ahead of `main`, so every push of a branch on that stack ran 53 of 53 lanes,
whatever its own change. Operator ruling (co) of 2026-12-17, 'Yes, base-qualified receipt (Recommended)': a branch
bound for the execution branch is judged on the lanes CI selects against that branch, with a receipt that names that
base and can never satisfy a pull request into `main`. The design is the Fable pass's section 1 (L4 and the receipt),
on which the ruling was asked.

## Boundaries & Constraints

- One source of truth for the base: `PYFORGE_PREFLIGHT_BASE`, read only by `preflight_ci.base_branch`; unset or empty
  is `main`. A value that is not a branch name, or whose `refs/remotes/origin/<base>` does not resolve, refuses the run
  (exit 2, the existing `EXIT_CONFIG`); never a silent fallback to `main`.
- A run against another base is judged as a pull request into it: the diff against `refs/remotes/origin/<base>`, the
  workflows' `pull_request` and `push` branch filters, `github.base_ref` and `GITHUB_BASE_REF` read for it, the
  snapshot git's base ref, and a main-only twin judged as the push to the base the merge makes. `job_can_run` and
  `main_only_jobs` (the registry's `trigger: main` marks) stay about `main`.
- The receipt's description keeps its one shape (138 characters at most, `preflight_receipt.py`); the base is in the
  context only.
- The hook's scope rule (Story 165.11) is unchanged. No edit to `docs/governance/guild-roster.json`,
  `.claude/hooks/pre-shell.py` or any permission file: the `preflight-receipt-hand-post` denial already matches any
  status context.
- No new CLI flag and no new exit code: the detached waiter inherits the run's environment
  (`pyforge.core.process.spawn_detached` hands the child `os.environ`), and `receipt post` reads the same variable.
- New exception `PreflightBaseError` roots at `pyforge.core.errors.PyforgeError`; the one new child process
  (`base_resolves`) goes through `pyforge.core.process`.

## Acceptance Criteria

1. Given a planted repository whose `origin/main` is behind an execution branch carrying station code, and a branch on
   it with a planning-only commit, when the preflight runs with `PYFORGE_PREFLIGHT_BASE` set to the execution branch,
   then it selects exactly the lanes CI selects for that diff against that branch, not all lanes, and fewer than a
   main-based run of the same head (red on the start commit: the base stayed `refs/remotes/origin/main`).
2. Given a pull request into `main`, then only `pyforge/preflight-full` satisfies the receipt check, never
   `pyforge/preflight-full:<base>`, which is named in a warning; given a pull request into the execution branch, then
   `pyforge/preflight-full:bmad-v7-execution-2026-12-11` satisfies it (red on the start commit), as does the main
   receipt, and another base's receipt does not.
3. Given a push of `main` or of the execution branch, then the hook sets no base, and drops one the pusher's
   environment carries (red on the start commit for the carried case); given a push of a branch bound for the
   execution branch (its `branch.<name>.pyforge-base`, or its open pull request's base), then the hook sets it.
4. A green full run against another base posts `pyforge/preflight-full:<base>`, records `<sha>@<base>.json` naming
   the base, and posts only for a journal run that names the same base; the journal names the base of every run.
5. A session still cannot hand-post either context (the hook denial, pinned by a test).

## Verification

Each from the lane root, with the lead worktree's environments
(`PYTHONPATH=<lane>/src/shared/packages/pyforge-steward/src:<lane>/src/shared/packages/pyforge-core/src:<lane>/scripts`,
the steward environment's `bin` first on `PATH`):

- `python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py -k 71_15` (live half)
- `python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_base.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py` (package half)
- guild: `python -m pytest tests/scripts/test_preflight_receipt_check.py tests/scripts/test_pre_push_preflight_scope.py tests/scripts/test_pre_shell_hook.py -k "71_15 or 157_3"`
- steward's package half and live half (the `pyforge-steward-test` and `pyforge-steward-live-test` commands), the two
  cross-station ratchets, `python scripts/lint_types.py ruff` and `ruff-format`, `mypy -p pyforge.steward`.

## Result

Built on `v7-build-steward-71-15` from `50a016ef4a`; status `in-review` for a separate review session.

**What was built.** `preflight_ci.base_branch` reads `PYFORGE_PREFLIGHT_BASE` (unset: `main`) and `base_ref`,
`base_resolves` name and probe `refs/remotes/origin/<base>`; `_State` carries the base into the trigger filters,
`github.base_ref`, `GITHUB_BASE_REF`, the push-judged `github.ref` and the snapshot git; `select_lanes` takes `base=`.
`run_preflight` refuses a malformed or unresolvable base (exit 2), prints the base when it is not `main`, journals
`base` on every run and reuse record, and ties the reuse state to that base's commit. `_lane_scratch_env` drops the
variable, so no lane's tests inherit the run's base. `preflight_receipt` posts `context_for(base)`, records
`<sha>@<base>.json` with `base`, and posts only for a journal run of the same base (a record or run with no base is
`main`'s). `scripts/preflight_receipt_check.py` takes the context from the event's `pull_request.base.ref`. The hook
sets the base from `branch.<name>.pyforge-base`, then the open pull request's base (`gh pr list`, 20 s), only when it
is the execution branch, and drops a carried base on a push of `main` or the execution branch. The contract gains the
variable's row; the oracle map names the new test module; both how-to pages say it.

**Then 1, red first.** `test_71_15_a_planning_only_branch_bound_for_the_execution_branch_selects_ci_s_lanes_against_it`
(live half): red on the start commit (`assert 'refs/remotes/origin/main' == 'refs/remotes/origin/bmad-v7-...'`),
green now; with it `test_71_15_run_preflight_runs_the_base_s_lanes_and_journals_the_base` and
`test_71_15_a_base_that_cannot_be_read_refuses_the_run_never_falls_back_to_main` (both red on the start commit).
Real what-if, `select_lanes` over this tree's real workflows: at `084df4056c` (the Fable pass's tree, 23 changed paths
against the execution tip `a19a4a270c`) 53 of 53 lanes against `main`, 24 of 53 against the execution branch, as the
Fable pass measured; at the start commit `50a016ef4a` (32 paths) 53 against 32; at this branch's head (14 paths
against the execution tip `6211c987f1`, which has since merged the planning queue) 53 against 33.

**Then 2, red first.** `tests/scripts/test_preflight_receipt_check.py::test_71_15_*`: a pull request into `main`
(and an event with no base) is never satisfied by `pyforge/preflight-full:<base>` and names it in a warning (red on
the start commit: no warning); a pull request into the execution branch takes its own context (red on the start
commit) or the main one, never another base's. Steward's `test_preflight_receipt.py::test_71_15_*` (package half):
the run posts the qualified context with the 138-character description, records the base, and refuses a journal run
of another base (red on the start commit).

**Then 3, red first.** `tests/scripts/test_pre_push_preflight_scope.py::test_71_15_*` with a fake `gh`: a push of the
execution branch or `main` sets no base and drops a carried one (red on the start commit for the carried case); a
branch bound by its config or its open pull request runs against the execution branch (red on the start commit); a
pull request into `main`, another base, no answer, or two branches pushed, sets none. The session hook's denial
covers the base-qualified context unchanged (`tests/scripts/test_pre_shell_hook.py::test_71_15_*`, a guard: it
passes on the start commit too).

**One bar (counts; lead environments, lane sources on `PYTHONPATH`).** Start: package half 2863 passed, 4 skipped;
its concurrency file 33 passed; live half 2378 passed, 7 skipped; its scope and scratch files 75 passed. Final:
2899 passed, 4 skipped; 33 passed; 2382 passed, 7 skipped; 75 passed. No test id fails at the final commit that did
not at the start. `test_three_sleeping_lanes_finish_under_two_seconds_with_overlapping_offsets` failed twice at load
average 46 to 63 (2.17 s and 2.29 s against 2.0 s) and passed on its own at load about 30: a timing test, not this
change. Cross-station ratchets: core 18 passed, steward trigger map 69 passed, at start and final. Scripts:
the receipt-check, hook-scope and session-hook files 812 passed. `lint_types.py ruff` and `ruff-format` exit 0;
`mypy -p pyforge.steward` reports no issues in 87 files. `tickets.py status initiative-pyforge-steward` exits 0 and
reads 71.15 `review`.

**Restated test.** `test_preflight_stranded_lane.py`'s `NOTHING_STRANDED_RECORD` pinned a run record without a base;
it now carries `base: main`, and still fails on the start commit's record, which has none.

**Not verified.** The hook against a real `gh` and GitHub; a real status post; the Detectors step in CI; the hook
under macOS's bash 3.2. `pr-preflight` and `detectors-ci` were not run (the lead's).

### Reviews and `done`, 2026-12-17 (the lead session)

- One full review, by a separate session (operator ruling (bx)): PASS, no send-back, eight low deferrals. As the reviewer
  measured on a clone of the lane: package half 2899 passed, 4 skipped; live half 2382 passed, 7 skipped; the
  receipt-check, hook-scope and session-hook files 812 passed; the two cross-station ratchets 18 and 69 passed; the real
  tree's what-if (`select_lanes`) 53 of 53 lanes against `main` and 33 of 53 against the execution branch; 28 mutants,
  24 killed and 4 survived, none a wrong verdict. The reviewer found no path by which a base-qualified receipt
  satisfies a pull request into `main`.
- Built under operator rulings (co) 'Yes, base-qualified receipt (Recommended)' and (cr), "release the four churn
  Stories and build 71.15 first".
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the builder's five decisions stand (a main-based receipt also satisfies a pull request into
  the execution branch; the check reads the base only from the event's `pull_request.base.ref`; a main-only twin is
  judged as the push to the base; the hook drops a carried base on a push of `main` or the execution branch; `receipt
  post` reads the base from the environment), each of which the review judged honest. Four of the review's deferrals
  were fixed at integration rather than deferred: `receipt post` names the base it looked for when it finds no record
  (`df51afba81`); a test pins that `pyforge/preflight-full:main` never clears a pull request into `main`
  (`3a96bae2ac`); `HEAD` and git's other pseudo-ref names are refused as a base (`ef22708f24`); the how-to says a pull
  request retargeted from the execution branch to `main` needs a fresh main-based run (`145e24c263`). With Story
  117.58, `PYFORGE_PREFLIGHT_BASE` left the reuse key (`972fb60225`).
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `e1e36cebac` (lane commits
  `5ba472ad14` to `15484f917a`), then the four fixes above; Story 117.58's merge `e6b01979a5` resolved the four
  `preflight.py` hunks both Stories touched. Epic 71's ticket reads `done` with this close.
- Open: four low deferrals (above): the hook's lookup unbounded without `timeout`, the first ref under pre-commit, the
  first of several pull requests, and four test gaps on the base of the records.

## Spec Change Log

- None written by this build. The lead reconciles the surface: see the hand-back.

## Covers (v7 ids)

Named 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-CAP-159`, and the plan names them here so the ticket trace finds them. The entry's `covers` carries it since the conversion.
