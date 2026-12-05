---
title: '117.50: Every pytest preflight lane is measured for test-level reuse'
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
#2505): its replay reused 2.6% of the budgeted lane work. A full run has 53 lanes. 117.49's dispatched run (commit
`b551dbaf3b`, not landed) would always run 34 of them: 33 whose tests read `origin/main`, the branch's diff or the home
directory, and `preflight-prove-rows`, which has no CI counterpart. Of the 51 lanes with a row in
`docs/governance/preflight-budgets.toml`, those 34 hold 4,620 of 4,993 (92.5%); `platform-ci-local-test` and
`preflight-prove-rows` have no row. Any larger cut has to come from inside those lanes, test by test. Test-level reuse
costs a recorder and a way for a reused verdict to go stale. The operator's bar (2026-12-04, "50%"): build it only if
it would save at least half of the follow-up lane work.

This spec was first scoped to seven lanes: `pyforge-herald-live-test`, `pyforge-steward-live-test`,
`scripts-lib-test`, `pyforge-doctor-scripts-test`, `pyforge-marshal-live-test`, `pyforge-doctor-live-test` and
`detectors-ci`. The scope rested on the 2026-12-04 estimate that they held 81% of what lane reuse would leave.
117.49's measurement superseded that estimate: the seven hold 1,994 of the 4,993 (40%). The heaviest lane,
`test-ci@cfe` (986), and the third, `pyforge-marshal-test` (566), are not among them. The operator's ruling of
2026-12-05 ("Amend, then dispatch"; the station Dream's entry of that date) widens the scope. The entry of
2026-12-04 named its twenty pairs by worktree, and their journals are gone, so this spec names a new set. The ledger
key keeps the slug it was minted with.

**Approach:** measure before building. Write the record's commit as `R`, the full SHA of `origin/main` when the
spike starts; the report names it.

- **The lanes.** Every lane `pyforge.steward.preflight.list_preflight_lanes` lists at `R`. A lane whose command runs
  pytest is *measured*, and so is `detectors-ci`, judged per detector. Every other lane (ruff, mypy, the docs-site
  lanes and the like) is *unmeasured* and counts as rerun in full. The report lists every lane and its class.
- **The weights.** Run every lane once at `R` without the recorder:
  - in the order `list_preflight_lanes` gives;
  - with `pixi run --frozen --skip-deps -e <environment> <task>`, as the preflight runs its lanes;
  - each lane in its own `systemd-run --user` unit.

  A lane's weight `w` is the CPU seconds its unit's cgroup used. Lanes may run side by side, since a cgroup counts
  only its own processes. The budgets file is not used for weights: it mixes wall and CPU seconds, and some of its
  rows are stale.
- **The record.** Run every measured lane once more at `R`, the same way, with a recorder loaded from the run's
  scratch (for example through `PYTEST_ADDOPTS` and `PYTHONPATH`). Under xdist, each worker writes its own record file
  keyed by test node id, and the files are merged after the run. For `detectors-ci`, run each detector alone, as its
  own process under the recorder, with the command `scripts/detectors.py --list --json` gives for it.

  For each test (or detector) the recorder notes:
  - the files it opened, from `open` audit events, and the directories it listed (`os.listdir`, `os.scandir`);
  - its `socket.connect` events;
  - whether it started a process (`subprocess.Popen`, `os.system`, `os.posix_spawn`, `os.fork`, `os.exec` audit
    events);
  - its duration (setup, call and teardown).

  Reads made outside any test's own window count as read by every test of that lane: at collection (every module
  imported then), in session- or module-scoped fixtures, and in plugin hooks. For each lane the record also notes
  `O`, its time outside its tests: the number of workers times the lane's wall, less the sum of its tests' durations.
  For `detectors-ci`, `O` is 0.
- **The pairs.** Walk `git log --first-parent --merges R` on `main`. For each merge `M`, the branch's commits are
  `git rev-list --no-merges M^1..M^2`. Skip a merge whose branch has fewer than two. Take the first twenty. For each:
  - `L` is the newest branch commit, `E` the one before it;
  - `F` is `git merge-base M^1 L`, the fork point a full run at `L` would see.

  The report lists each pair's `M`, `F`, `E` and `L` in full.
- **The replay.** For each pair:
  - The follow-up lane work is the sum of `w` over the lanes `preflight_ci.select_lanes` selects at `L`.
    `select_lanes` reads `refs/remotes/origin/main` and the checked-out tree. Run it in a clean scratch clone with
    `HEAD` at `L` and `refs/remotes/origin/main` at `F`, never in the real repository.
  - A test reruns when any of these holds:
    - a file it read changed in `E..L`;
    - a directory it listed gained or lost a file in `E..L`;
    - it started a process;
    - it connected anywhere but `localhost` or opened a path under `.git` or under the home directory outside the
      checkout (it read past the tree);
    - its test file is new or changed in `E..L`.
  - A selected measured lane `ℓ` leaves `w(ℓ) × (T_rerun(ℓ) + O(ℓ)) / (T_all(ℓ) + O(ℓ))`, where `T` sums the
    recorded durations of its rerun tests and of all its tests. A selected unmeasured lane leaves `w(ℓ)`.
  - The pair's saving is one minus what its lanes leave over its follow-up lane work.
- **The verdict.** The total saving is one minus the sum over the twenty pairs of what their lanes leave, over the sum
  of their follow-up lane work.
- **Known limits, reported, not hidden.**
  - The reads are recorded once, at `R`, and stand for each pair's reads at `E`. Per pair, the report counts the test
    files of the measured lanes that differ between `E` and `R`.
  - A path's existence checked without opening or listing it (`os.stat`, `Path.exists`) raises no audit event. Per
    pair, the report counts the files added or deleted in `E..L` that no recorded open or listing covers.
- The recorder and the replay script live in the run's scratch. No tracked file changes except this story spec.

Ledger key: `117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse`.

### Living CAP citations

- spec-pyforge-steward CAP-175 / FR-49 (measured, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Report the numbers per lane, per pair and in total, with the method and `R`, here.
- Count every case the recorder cannot see through as rerun: a test that started a process or read past the tree,
  reads outside a test's window (counted for every test of the lane), a lane's time outside its tests, and every
  unmeasured lane.
- Run `select_lanes` and every git command that moves a ref in a scratch clone, never in the real repository.

**Never:**
- Never commit the recorder, a plugin, a `conftest.py`, a replay script, a task or a budget change.
- Never judge the verdict against any bar but the operator's 50%, or against a baseline that assumes lane reuse.

## Acceptance Criteria

**Given** the lanes and the twenty pairs named above
**When** one unrecorded and one recorded run at `R` measure the lanes, and the pairs are replayed
**Then** this spec reports the share of the follow-up lane work a test-level reuse would save
**And** its verdict reads go at 50% or more and stop below it

- **AC1: the record.** At `R`, every lane `list_preflight_lanes` lists has a weight from its own cgroup. Every
  measured lane, and each detector of `detectors-ci`, has a record. Each test's record holds its opened files, listed
  directories, connections, process flag and duration, from every xdist worker. Each lane's record holds the reads made
  outside its tests and its time outside its tests. A lane the run could not record is named with the reason and
  counts as unmeasured.
- **AC2: the replay.** Each of the twenty pairs is named by `M`, `F`, `E` and `L`. Each reports its follow-up lane
  work and what test-level reuse would leave, per lane and in total, with the two known-limit counts.
- **AC3: the cost.** The report states:
  - the recorded run's CPU and wall overhead over the unrecorded run of the same lanes;
  - the share of the measured lanes' test time in tests that started a process or read past the tree;
  - the share of the follow-up lane work in unmeasured lanes and in time outside tests.
- **AC4: the verdict.** Go when the total saving over the twenty pairs is at least 50%; stop below it. Go leaves
  Story 117.51 blocked until the operator unblocks it. Stop says why.

## Verification

- `test -z "$(git diff --name-only origin/main...HEAD -- src scripts tests pixi.toml pixi.lock .github docs/governance)"`

</intent-contract>
