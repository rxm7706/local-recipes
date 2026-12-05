---
title: "117.49: A full preflight reuses a lane's green verdict from the run its commit descends from"
type: 'feature'
created: '2026-12-04'
status: 'backlog'
story: 117-49-a-full-preflight-reuses-a-lane-s-green-verdict-from-the-run-its-commit-descends-from
spec: spec-pyforge-steward
difficulty: 'medium'
flag-exempt: detector-or-gate   # the preflight is a check that judges; a gated gate reports a silent green (spec-feature-flag-governance Q2)
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py'
  - 'scripts/preflight_receipt_check.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_preflight_lane_reuse.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py'
  - 'tests/scripts/test_preflight_receipt_check.py'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md'
  - 'docs/how-to/run-and-read-pr-preflight.md'
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-17-a-push-reuses-the-green-verdict-its-tree-already-has.md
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
commit (53 lanes to 8) down to none for a story's follow-up commits inside one station.

**Approach:** judge each lane once per change it can see, by the same rules that choose it.
- At full scope, on a clean tree, `pr-preflight` finds the newest journaled green full run on a clean tree whose
  commit `HEAD` descends from, recorded the same local day with the same gate variables and the same `pixi.lock`.
- It asks `preflight_ci.select_lanes`, with that run's commit as the base instead of `origin/main`, which lanes the
  diff since selects. A lane the full run selects, that the diff since does not select, and that ran green in that run
  is reused and not run. The journal names the run each reused lane came from.
- `preflight-prove-rows`, a lane with no CI counterpart and a lane the source run itself reused always run, so reuse
  never chains. A selection CI's rules cannot evaluate reuses nothing.
- The receipt gains the count: `pr-preflight full run <run uuid> head <40-hex sha> lanes <n> reused <r> proved <k>
  unjudged <m>`. `scripts/preflight_receipt_check.py` accepts it beside the 2026-11-30 shape. `receipt post` refuses,
  exit 2, a record whose run reused a lane that no green full run of the same journal, on a commit `HEAD` descends
  from, ran green.

Ledger key: `117-49-a-full-preflight-reuses-a-lane-s-green-verdict-from-the-run-its-commit-descends-from`.

### Living CAP citations

- spec-pyforge-steward CAP-159 (amended 2026-12-04: a full run reuses a lane's verdict across commits, and the receipt
  counts the reused lanes).
- spec-pyforge-steward CAP-175 / FR-49 (realized, no text change).
- No AD moves.

### Operator rulings (2026-12-04)

- "Yes, show reused count": a receipt may count lanes reused from an earlier green full run the commit descends from.
- "Same local day": a reused verdict holds for the local day its run recorded.

## Boundaries & Constraints

**Always:**
- Read which lanes the diff since selects from the workflows, through `preflight_ci.select_lanes`, never from a list
  kept here.
- Reuse only a lane that ran green in its source run; a reused lane is never the proof of another reuse.
- Keep Story 117.17's whole-tree reuse as it is: it still answers a run on the same tree first.

**Never:**
- Never change a workflow, trigger, path filter or lane.
- Never reuse `preflight-prove-rows`.
- Never post a receipt whose reused lanes the journal does not back.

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
- **AC3: any doubt runs every lane.** A dirty tree, another local day, another `pixi.lock` or gate variable, a red or
  interrupted R, an R whose commit `HEAD` does not descend from, a selection that cannot be evaluated and
  `PYFORGE_PREFLIGHT_REUSE=0` reuse nothing.
- **AC4: reuse never chains.** `preflight-prove-rows` and a lane R itself reused always run.
- **AC5: the receipt counts what it reused.** A green full run that reused lanes posts `... lanes <n> reused <r>
  proved <k> unjudged <m>`; the CI step's script exits 0 on that shape and on the 2026-11-30 shape, and non-zero on a
  malformed count; `receipt post` exits 2 on a record whose reused lane names no green full run of that journal, on a
  commit `HEAD` descends from, that ran it green.
- **AC6: the receipt tests own their environment.** `test_receipt_after_run_never_raises` clears
  `PYFORGE_PREFLIGHT_SKIP`, as its siblings do. Found 2026-12-04: a measurement run whose lanes inherited
  `PYFORGE_PREFLIGHT_SKIP=1` turned that test red, because `after_run` returned before the failing `gh`.

## Verification

- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_lane_reuse.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_verdict_reuse.py -q`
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
