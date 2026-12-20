---
title: "117.49: A full preflight reuses a lane's green verdict from the run its commit descends from"
type: feature
ticket: 49
created: '2026-12-04'
status: done
baseline_revision: 'bd31a871c81578919f7b313610191968ced739dc'
story: 117-49-a-full-preflight-reuses-a-lane-s-green-verdict-from-the-run-its-commit-descends-from
spec: spec-pyforge-steward
difficulty: 'medium'
flag-exempt: detector-or-gate   # the preflight is a check that judges; a gated gate reports a silent green (spec-feature-flag-governance Q2)
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py", "scripts/preflight_receipt_check.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_lane_reuse.py", "src/shared/packages/pyforge-steward/tests/meta/test_preflight_lanes_reading_past_the_tree.py", "src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py", "tests/scripts/test_preflight_receipt_check.py", "_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md", "docs/how-to/run-and-read-pr-preflight.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/tickets/story-a-push-reuses-the-green-verdict-its-tree-already-plan.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** a story's follow-up commit runs the full preflight again over every lane its diff from `origin/main`
selects. Story 117.17 reuses a green verdict only when the whole tree is the same, so a one-line journal commit after a
green full run pays for every lane again. On PR #2495 (steward Story 163.1) the Detectors job's receipt step waited
324 s for that run. A simulation on 2026-12-04 took 20 past pairs of consecutive green full runs in one worktree and
asked `preflight_ci.select_lanes` which lanes CI's own rules select for the diff between the two commits: 21% of the
budgeted lane work (51,380 to 40,463) sat in lanes those rules leave out. The share runs from 84% for a one-path journal
commit (53 lanes to 8) down to none for a story's follow-up commits inside one station. These are upper bounds: the
simulation did not take out the lanes whose reads reach past the tree, which always run here, and test files that read
`origin/main` or the branch's diff sit in every station's test tree, `tests/scripts` and `src/platform`. AC8 measures
the share this story actually saves.

**Approach:** judge each lane once per change it can see, by the same rules that choose it.
- At full scope, on a clean tree, `pr-preflight` takes the newest journaled full run whose commit `HEAD` descends
  from. It reuses from that run only when the run was green on a clean tree, the same local day, against the same
  `origin/main` commit (`base_sha`), with the same gate variables and the same `pixi.lock`.
- It asks which lanes the diff since that run's commit selects. `select_lanes` hard-codes `BASE_REF`
  (`refs/remotes/origin/main`), and the `changes` job's shell reads `refs/remotes/origin/${GITHUB_BASE_REF}`, so the
  question is read over a scratch git dir whose base ref names the source commit, as `_snapshot_env` reads a dirty
  tree; the real repository's refs are never touched. A lane the full run selects, that the diff since does not
  select, and that ran green in the source run is reused and not run.
- The journal records a reused lane with status `reused` and `reused_from` (the source run's id). Story 117.17's
  whole-tree reuse counts `reused` as passed, so the pre-push run after a lane-reusing full run still reuses the tree.
  A `reused` lane is never the source of another lane reuse.
- Some lanes read more than the tree. A lane reads past the tree when a test in it reads the checkout's own git refs
  or history (`origin/main`, the branch's diff through `changed_paths_since`, the checkout's log; a temporary
  repository the test makes does not count), a path under the home directory outside the checkout (loop homes), or the
  network (GitHub). Story 117.17 bounds its reuse to half an hour for that reason. Those lanes always run here. The set
  is derived from the lanes' tests by extending Story 98.1's read derivation
  (`tests/meta/test_station_tests_trigger_map.py`), and `tests/meta/test_preflight_lanes_reading_past_the_tree.py`
  (new) holds it. The operator's "Same local day" bounds the rest; Story 117.17's half-hour bound for a whole tree
  stands.
- `preflight-prove-rows`, a lane with no CI counterpart, a lane the source run itself reused, and a lane a later
  journaled run (full or touched) ran red or left unfinished always run, so reuse never chains and a red withdraws a
  green. A selection CI's rules cannot evaluate reuses nothing.
- The receipt counts the reused lanes in a shorter shape, `full run <run uuid> head <40-hex sha> lanes <n> reused <r>
  proved <k> unjudged <m>`: at most 136 characters with three-digit counts, inside GitHub's 140 (the 2026-11-30 shape
  is 138; adding `reused <r>` to it would reach 149). `scripts/preflight_receipt_check.py` accepts it beside the
  2026-11-30 shape. `receipt post` refuses, exit 2, a record whose run reused a lane that no green full run of the same
  journal, on a commit the receipt's SHA descends from, ran green.

Ledger key: `117-49-a-full-preflight-reuses-a-lane-s-green-verdict-from-the-run-its-commit-descends-from`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-159 (amended 2026-12-04: a full run reuses a lane's verdict across commits, and the receipt
  counts the reused lanes).
- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change).
- No AD moves.

### Operator rulings and review (2026-12-04)

- "Yes, show reused count": a receipt may count lanes reused from an earlier green full run the commit descends from.
- "Same local day": a reused verdict holds for the local day its run recorded.
- The mint's independent review (2026-12-04) found the first receipt shape at 143 characters, past GitHub's 140, and
  the first reuse conditions short of Story 117.17's (no same-`origin/main` condition, no red withdrawing a green,
  nothing for lanes that read past the tree); STEWRD-CAP-159's amendment and this spec are worded after it.

## Boundaries & Constraints

**Always:**
- Read which lanes the diff since selects from the workflows, through `preflight_ci.select_lanes`, never from a list
  kept here.
- Reuse only a lane that ran green in its source run; a reused lane is never the proof of another reuse.
- Keep Story 117.17's whole-tree reuse and its half-hour bound: it still answers a run on the same tree first.
- Run every lane whose reads reach past the tree, whatever the diff since.

**Never:**
- Never change a workflow, trigger, path filter or lane.
- Never reuse `preflight-prove-rows`.
- Never post a receipt whose reused lanes the journal does not back.
- Never post a description longer than 140 characters.

## Acceptance Criteria

**Given** a green full run R on a clean tree, and a later commit that descends from R's commit
**When** the full preflight runs on that commit the same local day with the same gate variables and `pixi.lock`
**Then** each lane CI's rules do not select for the diff since R, and that ran green in R, is reused
**And** the receipt counts the reused lanes

- **AC1: a lane the change since cannot reach is reused.** On a fixture history, a follow-up commit that touches only
  a Dream reuses every lane CI's rules leave out for that diff and runs the rest; the journal names R's run id on each
  reused lane.
- **AC2: a lane the change since reaches runs.** A follow-up commit inside one station's package runs that station's
  lanes.
- **AC3: any doubt runs every lane.** A dirty tree, another local day, another `origin/main` commit, `pixi.lock` or
  gate variable, a red or interrupted newest run, an R whose commit `HEAD` does not descend from, a selection that
  cannot be evaluated and `PYFORGE_PREFLIGHT_REUSE=0` reuse nothing.
- **AC4: reuse never chains, and a red withdraws a green.** `preflight-prove-rows`, a lane R itself reused, and a lane
  a later journaled run ran red or left unfinished always run.
- **AC5: a lane that reads past the tree always runs.** `tests/meta/test_preflight_lanes_reading_past_the_tree.py`
  derives, from the lanes' tests, the lanes whose reads reach the checkout's git refs or history, a path under the home
  directory outside the checkout, or the network, and fails by name when a lane in that set is reusable or a planted
  test that reads `origin/main` leaves its lane out; a test reading a temporary repository it made does not count; a
  fixture follow-up commit outside such a lane's path filter still runs it.
- **AC6: the journal says what was reused.** A reused lane is journaled with status `reused` and `reused_from`; a
  whole-tree reuse counts it as passed; a lane reuse never takes a `reused` lane as its source.
- **AC7: the receipt counts what it reused, within GitHub's limit.** A green full run that reused lanes posts
  `full run <run uuid> head <sha> lanes <n> reused <r> proved <k> unjudged <m>`, at most 140 characters with every
  count at three digits, and a run that reused nothing posts the same shape with `reused 0`, so from this story on one
  shape is posted; the CI step's script exits 0 on that shape and on the 2026-11-30 shape, and non-zero on a
  reused count above the lane count or a count that is not a number; `receipt post` exits 2 on a record whose reused
  lane names no green full run of that journal, on a commit the receipt's SHA descends from, that ran it green.
- **AC8: the saving is measured.** The twenty pairs of the evidence below are replayed with the always-run lanes
  taken out, and this spec records the share of follow-up lane work this story saves beside the 21% upper bound.
- **AC9: the receipt tests own their environment.** `test_receipt_after_run_never_raises` clears
  `PYFORGE_PREFLIGHT_SKIP`, as its siblings do. Found 2026-12-04: a measurement run whose lanes inherited
  `PYFORGE_PREFLIGHT_SKIP=1` turned that test red, because `after_run` returned before the failing `gh`.

## Verification

- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_lane_reuse.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_verdict_reuse.py src/shared/packages/pyforge-steward/tests/meta/test_preflight_lanes_reading_past_the_tree.py src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q`
- `pixi run --frozen -e pyforge-ci pytest tests/scripts/test_preflight_receipt_check.py -q`

</intent-contract>

## Evidence (2026-12-04)

The simulation's script asked `preflight_ci.select_lanes` (main's code) for two selections per pair in a scratch
clone: with `refs/remotes/origin/main` at the pull request's fork point (the full run), and at the earlier run's
commit (the diff since). Lanes were weighted by `preflight-budgets.toml` (the `[work]` row where a lane has one, else
its seconds). Twenty pairs had both commits, the later descending from the earlier, and a merged pull request to find
the fork point; one pair was skipped as not a descendant.

| Worktree | Pairs | Full-run lanes | Lanes the diff since selects |
|---|---|---|---|
| estate-refresh-2026-12-04 | 2 | 53 | 8 |
| harness-parity-phase3 | 2 | 52 | 23, 25 |
| cfe-net-xdist-2026-12-04 | 2 | 52 | 45, 40 |
| local-failures-herald-doctor | 1 | 34 | 29 |
| clever-ptolemy-8c6640 | 7 | 24, 16 | 24, 16 |
| five others | 6 | 12 to 24 | the same |

The lanes the diff since still selected in all twenty pairs: `detectors-ci`, `docs-gen-test`, `docs-map-render-test`,
`preflight-prove-rows`, `pyforge-deps-test`, `pyforge-doctor-aggregate-scripts-test`, `pyforge-doctor-scripts-test`
and `scripts-lib-test`. Story 117.50 measures what test-level reuse would save inside the heaviest of them.

### AC8 replay (2026-12-05)

The twenty worktrees of the evidence above no longer exist (their journals are gone), so the replay could not re-run
those exact pairs. It ran the same question over the twenty most recent merged pull-request branches of `main` that
carry two or more commits: the pair is the branch's last two commits, the full run's base is the branch's fork point,
the diff since is the earlier commit, the lanes are those `list_preflight_lanes` and `select_lanes` give at the later
commit, and the weights are `docs/governance/preflight-budgets.toml` (`[work]` where a lane has a row, else `[lanes]`,
else the full-run default). The plan is the dispatched run's `preflight.plan_lane_reuse` (reverted; not on main), so
the always-run set (`preflight-prove-rows`, the 33 lanes in `READS_PAST_THE_TREE_TASKS`) and the dependency fixpoint
are in it.

| | Budgeted lane work |
|---|---|
| Full-run lanes, twenty pairs | 61,198 |
| Left out by CI's rules for the change since (the upper bound, no always-run lane taken out) | 19,988 (32.7%) |
| Reused by this story | 1,570 (2.6%) |

The saving is small because the lanes whose tests read `origin/main`, the branch's diff or the home directory include
every station's test and live-test lane, `tests/scripts`, `src/platform` and the coverage gates: the lanes that
dominate the work. What it spares are the lint, type and tool lanes and the lanes with no reads past the tree.
Reuse does not chain, so a second follow-up commit after a lane-reusing run runs those lanes again. A narrower
derivation (a lane's reads past the tree taken per test file rather than per lane) is the open way to a larger share;
Story 117.50 measures test-level reuse.

## Auto Run Result

**Status:** done. The story stops at the measurement (operator decision, 2026-12-05): no lane reuse lands. Of the
code, only AC9's test fix lands. The rest of the change is this record, three how-to pages re-verified, a
Surface reconcile line on `spec-pyforge-doctor` and its scoped stamp.

### What the dispatched run built, and why it does not land

The dispatched run (`pyforge-steward-20261205T172005769Z-da6a31b1`, PR #2505) built the lane reuse this spec
describes: 1,919 added lines over 20 files, about 510 of them source and about 1,250 tests. Landing was refused for
the missing `pyforge/preflight-full` receipt, because a dispatch never runs the full preflight that posts it, and the
run was reviewed before a second try.

Its AC8 replay (above) found the story would reuse 2.6% of budgeted lane work, against a 32.7% upper bound. Those
figures are the dispatched run's: its `plan_lane_reuse` is reverted and its replay script was never committed, so no
code on main reproduces them.

A ceiling was checked here the same day, on main's code. A full run has 53 lanes (`list_preflight_lanes` over
`pixi.toml`). Each lane is weighted from `docs/governance/preflight-budgets.toml`: its `[work]` row where it has one,
else its `[lanes]` seconds.
- `test-ci@cfe` takes the row still keyed `test-ci@local-recipes`, the environment it ran in before steward Story
  159.2.
- `platform-ci-local-test` and `preflight-prove-rows` have no row.
- The other 51 lanes weigh 4,993.

The story always runs 34 of the 53: `preflight-prove-rows` and the 33 lanes it found reading past the tree. Those with
a row weigh 4,620, or 92.5% of 4,993. The two lanes without a row are both among the 34, so the true share is higher.
The lanes lane reuse could ever skip weigh at most 373, or 7.5%, whatever the follow-up commit.

The cost against that saving:
- Lane reuse puts new judging code into the gate that decides whether a commit is green, with a new receipt shape
  and a new way to post a green the lanes did not run.
- The dispatched review deferred three unverified medium findings in that code's journal handling.

So no reuse code or test lands, and no how-to text or oracle-map row changes. The three deferred entries are dropped
with the code they named. The dispatched run's team-memory record described the story, not a rule, and is removed.

### What lands: AC9

`test_receipt_after_run_never_raises` clears `PYFORGE_PREFLIGHT_SKIP`, as its siblings in
`tests/unit/test_preflight_receipt.py` do. Under `PYFORGE_PREFLIGHT_SKIP=1` on main's files the test fails: `after_run`
returns before the failing `gh`, so the asserted warning never prints (1 failed, 12 passed, `-k after_run`). With the
fix, all 34 tests of the module pass under the same variable.

### Acceptance criteria

- AC1 to AC7: not met. The code that met them in the dispatched run's own tests does not land.
- AC8: met as a record. The replay figures above are the dispatched run's and cannot be re-run from main. The ceiling
  check here can be: at most 7.5% of a full run's budgeted lane work is in lanes this story could reuse.
- AC9: met (above).

The status is `done` because the story is closed with its measurement, as Story 117.52 was. It does not claim AC1 to
AC7.

### Where the larger share is

The always-run lanes hold more than nine tenths of the budgeted work, so a larger cut has to come from inside them,
test by test. That is the question Story 117.50 measures. A per-test-file derivation of reads past the tree is the
path the replay names.

## Criteria from v6 epics.md (Story 117.49)

As the operator who pushes a story's follow-up commits,
I want a full preflight to reuse each lane's green verdict from the newest full run its commit descends from, when that run was green and CI's own rules would not run that lane for the change since,
So that a follow-up commit pays only for the lanes its change can reach, and the receipt says how many it reused.

**Type:** feature • **Effort:** M • **Deps:** 117.17, 157.3 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-159 (amended 2026-12-04: a full run reuses a lane's verdict across commits, and the receipt counts the reused lanes) and STEWRD-CAP-175 / FR-49 (realized, no text change); no AD moves
**Flag:** exempt, `detector-or-gate` (the preflight is a check that judges; a gated gate is a silent green). Opt-out: `PYFORGE_PREFLIGHT_REUSE=0` runs every lane
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py` (lane reuse beside Story 117.17's tree reuse), `preflight_ci.py` (`select_lanes` read over a scratch git dir whose base ref names the source run's commit), `preflight_receipt.py` (the `reused <r>` count; `receipt post` checks each reused lane's source run), `scripts/preflight_receipt_check.py` (both shapes), steward's `tests/unit/test_preflight_lane_reuse.py` (new), `tests/meta/test_preflight_lanes_reading_past_the_tree.py` (new), `tests/meta/test_station_tests_trigger_map.py` and `tests/unit/test_preflight_receipt.py`, `tests/scripts/test_preflight_receipt_check.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md`, `docs/how-to/run-and-read-pr-preflight.md`
**Spec:** `planning-artifacts/specs/spec-117-49-a-full-preflight-reuses-a-lane-s-green-verdict-from-the-run-its-commit-descends-from.md`
**Given** a follow-up commit runs the full preflight again over every lane its diff from `origin/main` selects, because Story 117.17 reuses a verdict only for the same tree; on PR #2495 the receipt step waited 324 s for that run; and a simulation over 20 past pairs of consecutive green full runs found at most 21% of the budgeted lane work in lanes CI's rules do not select for the diff between the two commits (84% for a one-path journal commit, none for a story's follow-ups inside one station), an upper bound before the lanes that read past the tree are taken out
**When** `pr-preflight` at full scope starts on a clean tree whose commit descends from the newest journaled full run, that run was green on a clean tree the same local day against the same `origin/main` commit with the same gate variables and `pixi.lock`, and `preflight_ci.select_lanes`, read over a scratch git dir whose base ref names that run's commit, says which lanes the diff since selects
**Then** each lane this run selects that the diff since does not select, and that ran green in that run, is reused and not run; the journal records it as `reused` with its source run, which a whole-tree reuse (117.17) counts as passed; and the receipt reads `full run <run uuid> head <sha> lanes <n> reused <r> proved <k> unjudged <m>`, at most 136 characters with three-digit counts
**And** `preflight-prove-rows`, a lane whose reads reach past the tree (git refs or history, the home directory, GitHub; a derived set a meta-test holds), a lane with no CI counterpart, a lane the source run reused and a lane a later run ran red always run; a selection CI's rules cannot evaluate, a dirty tree, another local day, `origin/main` commit, `pixi.lock` or gate variable, a red or interrupted newest run and `PYFORGE_PREFLIGHT_REUSE=0` reuse nothing; the CI step accepts the 2026-11-30 shape and the new one; and `receipt post` exits 2 on a record whose reused lane names no green full run of that journal, on a commit the receipt's SHA descends from, that ran it green
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8620, the archived Story 117.49's `**FR/AD:**` field: spec-pyforge-steward CAP-159 (amended 2026-12-04: a full run reuses a lane's verdict across commits, and the receipt counts the reused lane
