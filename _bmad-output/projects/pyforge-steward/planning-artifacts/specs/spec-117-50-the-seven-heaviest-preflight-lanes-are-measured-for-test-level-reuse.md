---
title: '117.50: Every lane a follow-up commit runs is measured for test-level reuse'
type: 'spike'
created: '2026-12-04'
status: 'backlog'
story: 117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
surface: ["_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse.md"]
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-49-a-full-preflight-reuses-a-lane-s-green-verdict-from-the-run-its-commit-descends-from.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** every follow-up commit on a pull request runs the full preflight again over every lane CI's rules select
for its diff from `origin/main`. Story 117.49 tried to skip whole lanes and stopped at its measurement (2026-12-05, PR
#2505): its replay reused 2.6% of the budgeted lane work. On main's code a full run has 53 lanes. The 34 lanes 117.49
would always run, because their tests read `origin/main`, the branch's diff or the home directory, hold 92.5% of the
budgeted work. Any larger cut has to come from inside those lanes, test by test. Test-level reuse costs a recorder and
a way for a reused verdict to go stale. The operator's bar (2026-12-04, "50%"): build it only if it would save at
least half of the follow-up lane work.

This spec was first scoped to seven lanes, chosen while lane reuse was expected to land. Amended by the operator's
ruling of 2026-12-05 ("Amend, then dispatch"; the station Dream's entry of that date): without lane reuse those seven
hold 1,994 of the 4,993 budgeted across the 53 lanes (40%), and the two heaviest lanes, `test-ci@cfe` and
`pyforge-marshal-test`, are not among them. The entry of 2026-12-04 named its twenty pairs by worktree, and their
journals are gone. The ledger key keeps the slug it was minted with.

**Approach:** measure before building.
- **The lanes.** Every lane `pyforge.steward.preflight.list_preflight_lanes` lists whose command runs pytest, plus
  `detectors-ci` judged per detector. The record names each lane and says which lanes it measured. Every other lane
  (ruff, mypy, the docs-site lanes and the like) counts as rerun in full.
- **The record.** On one named `origin/main` commit, run each measured lane once, directly
  (`pixi run --frozen -e <environment> <task>`), with a recorder loaded from the run's scratch (for example through
  `PYTEST_ADDOPTS` and `PYTHONPATH`). A full `pr-preflight` on `origin/main` itself selects few lanes, because its
  diff is empty. For each test (and each detector) the recorder notes:
  - the files it read: the source files it imported or executed, and the files it opened (a `sys.addaudithook`
    recorder of `open` events);
  - its network connections (`socket.connect` events);
  - whether it started a subprocess;
  - its duration.
  It also notes each lane's time outside its tests: environment, collection and worker start.
- **The pairs.** The twenty pull requests most recently merged into `main` before the record's commit whose branch
  carries two or more non-merge commits. For each, the pair is the branch's last two commits, and the follow-up's full
  run is judged against the branch's fork point. The record names every pair by commit.
- **The replay.** For each pair, the follow-up lane work is the budgeted work of the lanes
  `preflight_ci.select_lanes` gives for the later commit against the fork point. Weights come from
  `docs/governance/preflight-budgets.toml`: a lane's `[work]` row where it has one, else its `[lanes]` seconds, else
  `[defaults] full`. `test-ci@cfe` takes the row still keyed `test-ci@local-recipes`. Test-level reuse leaves:
  - every unmeasured lane in full;
  - each measured lane's time outside its tests;
  - and the tests that rerun.

  A test reruns when any of these holds:
  - what it read meets the diff since the earlier commit;
  - it started a subprocess;
  - it read past the tree: the checkout's git refs or history, a path under the home directory outside the checkout,
    or the network;
  - it, or its file, is new or changed.

  A measured lane's rerun share is its rerun tests' recorded time over all its tests' recorded time.
- The recorder and the replay script live in the run's scratch. No tracked file changes except this story spec.

Ledger key: `117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse`.

### Living CAP citations

- spec-pyforge-steward CAP-175 / FR-49 (measured, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Report the numbers per lane, per pair and in total, with the method, here.
- Count a test that started a subprocess, or read past the tree, as rerun every time: the recorder cannot see what a
  child read, and no diff names what lies past the tree.
- Count a lane's time outside its tests, and every lane the record did not measure, as rerun.

**Never:**
- Never commit the recorder, a plugin, a `conftest.py`, a replay script or a task change.
- Never judge the verdict against any bar but the operator's 50%, or against a baseline that assumes lane reuse.

## Acceptance Criteria

**Given** the lanes and the twenty pairs named above
**When** one recorded run on a named `origin/main` commit records what each test of those lanes read, and the pairs
are replayed
**Then** this spec reports the share of the follow-up lane work a test-level reuse would save
**And** its verdict reads go at 50% or more and stop below it

- **AC1: the record.** Every pytest lane `list_preflight_lanes` lists, and each detector of `detectors-ci`, is recorded
  from one run on a named `origin/main` commit. For each test this means its read files, network connections,
  subprocess flag and duration; for each lane, its time outside its tests. A lane the run could not record is named
  with the reason, and counts as rerun.
- **AC2: the replay.** Each of the twenty pairs is named by commit and reports two figures, per lane and in total:
  the lane work a full run selects, and what test-level reuse would leave.
- **AC3: the cost.** The report states three figures: the recorded run's overhead over an unrecorded run of the same
  lanes on the same commit and machine; the share of the measured lanes' recorded test time in tests that started a
  subprocess or read past the tree; and the share of the follow-up lane work outside tests or in unmeasured lanes.
- **AC4: the verdict.** Go when the projected saving over the twenty pairs, in total, is at least 50% of their
  follow-up lane work; stop below it. Go is the operator's to act on: Story 117.51 stays blocked until the operator
  unblocks it. Stop says why.

## Verification

- `test -z "$(git diff --name-only origin/main...HEAD -- src scripts tests)"`

</intent-contract>
