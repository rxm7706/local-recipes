---
title: "117.49: A full preflight reuses a lane's green verdict from the run its commit descends from"
type: 'feature'
created: '2026-12-04'
status: 'done'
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
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-17-a-push-reuses-the-green-verdict-its-tree-already-has.md
warnings: []
deferred:
  - summary: >-
      A corrupt journal line skipped by JSON parse is never withdrawn as red.
    evidence: |-
      `_journal_records` skips malformed lines; a later red run on that line would not enter `withdrawn`. Unverified without a fixture corrupt journal.
    location: >-
      src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py:593
    severity: medium (unverified)
  - summary: >-
      Duplicate `run_id` rows make receipt validation use the last journal match.
    evidence: |-
      `_reused_lanes` scans for the last matching run_id; duplicate ids are not tested. Unverified whether the journal can contain duplicates in practice.
    location: >-
      src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py:222
    severity: medium (unverified)
  - summary: >-
      Past-the-tree derivation may miss reads via non-literal subprocess argv.
    evidence: |-
      Meta derivation is static; lanes whose reads hide in generated commands may be absent until the meta test fails. Unverified gap list beyond fail-by-name.
    location: >-
      src/shared/packages/pyforge-steward/tests/meta/test_preflight_lanes_reading_past_the_tree.py:1
    severity: medium (unverified)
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

- spec-pyforge-steward CAP-159 (amended 2026-12-04: a full run reuses a lane's verdict across commits, and the receipt
  counts the reused lanes).
- spec-pyforge-steward CAP-175 / FR-49 (realized, no text change).
- No AD moves.

### Operator rulings and review (2026-12-04)

- "Yes, show reused count": a receipt may count lanes reused from an earlier green full run the commit descends from.
- "Same local day": a reused verdict holds for the local day its run recorded.
- The mint's independent review (2026-12-04) found the first receipt shape at 143 characters, past GitHub's 140, and
  the first reuse conditions short of Story 117.17's (no same-`origin/main` condition, no red withdrawing a green,
  nothing for lanes that read past the tree); CAP-159's amendment and this spec are worded after it.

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
else the full-run default). The plan is the shipped `preflight.plan_lane_reuse` itself, so the always-run set
(`preflight-prove-rows`, the 33 lanes in `READS_PAST_THE_TREE_TASKS`) and the dependency fixpoint are in it.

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

## Review Triage Log

### 2026-12-05 — Review pass
- verdicts: 18 findings — high 0, medium 2, low 1, false 12, maybe-false 3
- findings:
  - `[false]` `[reject]` Touched-scope lane reuse gap — `run_preflight` gates `_reuse_lanes_from_earlier_run` on `scope == SCOPE_FULL` at `preflight.py:2107`.
  - `[false]` `[reject]` Verification-gap touched journal `reused` — same guard; touched runs never enter lane reuse.
  - `[medium]` `[patch]` `_ANCESTRY_PROBES` counted every full journal row, not ancestor probes only — moved the increment to after `is_below(head)`.
  - `[low]` `[patch]` How-to cited `tests/meta/…` instead of the steward package path — corrected in `docs/how-to/run-and-read-pr-preflight.md`.
  - `[low]` `[patch]` Meta module docstring named `reusable_lanes` — updated to `plan_lane_reuse`.
  - `[false]` `[reject]` Missing receipt shape in how-to — deferral how-to and receipt tests document the Detectors shape; run-and-read covers journal reuse.
  - `[false]` `[reject]` oracle-map CAP-175 vs CAP-159 split — CAP-175 owns the meta derivation test row; CAP-159 owns implementation.
  - `[false]` `[reject]` No `test_preflight_budget.py` for reused timings — budget skip is indirect coverage in lane-reuse tests; not introduced regression.
  - `[false]` `[reject]` Memlog missing at review time — added steward and doctor surface-reconcile entries before finalize.
  - `[false]` `[reject]` AC9 missing in spec — AC9 is in `<intent-contract>` Verification section.
  - `[false]` `[reject]` CI only shape-checks `reused` — spec AC7 explicitly keeps journal proof on `receipt post` only.
  - `[false]` `[reject]` AC8 needs committed replay script — AC8 deliverable is the recorded replay in this spec; not a CI gate.
  - `[false]` `[reject]` Fail-closed on first non-qualifying descendant undocumented — matches Approach and AC3; tested via wrong-day/red-newest fixtures.
  - `[maybe-false]` `[defer]` Malformed journal line skipped then red withdrawal missed — would need corrupt journal; severity medium (unverified).
  - `[maybe-false]` `[defer]` Duplicate `run_id` rows pick last journal entry — no test; severity medium (unverified).
  - `[maybe-false]` `[defer]` Static derivation misses non-literal subprocess reads — meta test fails on drift; severity medium (unverified).
  - `[low]` `[reject]` Meta derivation gap list undocumented — follow-up is Story 117.50; fix cost exceeds direct correction.

## Auto Run Result

Status: done

### Summary
Full-scope `pr-preflight` reuses green lane verdicts from the newest qualifying ancestral full run when CI rules leave a lane out of the diff since, journals `reused`/`reused_from`, always runs past-the-tree and prove-rows lanes, and posts receipts with `reused <r>` within GitHub's 140-character limit.

### Files changed
- `preflight.py` / `preflight_ci.py` / `preflight_budget.py` / `preflight_receipt.py` — lane reuse planning, scratch `select_lanes_since`, budget medians, receipt validation.
- `scripts/preflight_receipt_check.py` — accepts the 2026-12-05 receipt shape.
- Unit and meta tests plus oracle-map and how-to updates; AC8 replay recorded in this spec.

### Review
- Patches applied: 3 (`_ANCESTRY_PROBES` counting, how-to path, meta docstring).
- Deferred: 3 maybe-false journal/derivation edges.
- Rejected: 12 findings (out of scope, by design, or not worth fix).

### Follow-up review recommendation
`followup_review_recommended: false` — one medium patch only; no unverified high-risk surface left unnamed.

### Verification
- Steward spec suite: 173 passed (`test_preflight_lane_reuse`, receipt, verdict reuse, past-tree meta, trigger map).
- `tests/scripts/test_preflight_receipt_check.py`: 13 passed.
- `python scripts/spec_surface_reconcile.py`: exit 0 after memlog entries on `spec-pyforge-steward` and `spec-pyforge-doctor`.

### Residual risks
- Large local journals with more than 100 ancestral full runs stop reuse (cap by design).
- Measured saving is ~2.6% of budgeted lane work; most station lanes always run because tests read git state.
