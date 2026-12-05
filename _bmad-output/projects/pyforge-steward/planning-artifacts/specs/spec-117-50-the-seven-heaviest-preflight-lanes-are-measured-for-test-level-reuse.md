---
title: '117.50: The seven heaviest preflight lanes are measured for test-level reuse'
type: 'spike'
created: '2026-12-04'
status: 'backlog'
story: 117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
surface:
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse.md'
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

**Problem:** lane reuse (Story 117.49) can skip only the lanes CI's own rules leave out for a change. Over twenty past
pairs of green full runs that saved 21% of the follow-up lane work, and seven lanes held 81% of what still ran,
because CI's rules select them for almost any diff: `pyforge-herald-live-test`, `pyforge-steward-live-test`,
`scripts-lib-test`, `pyforge-doctor-scripts-test`, `pyforge-marshal-live-test`, `pyforge-doctor-live-test` and
`detectors-ci`. Most of their tests read the live tree (specs, memlogs, ledgers), and nearly every story commit
touches it. Reuse finer than a lane, test by test, could save more, but it costs a recorder and a way for a reused
verdict to go stale. The operator's bar (2026-12-04, "50%"): build it only if it would save at least half of the
follow-up lane work.

**Approach:** measure before building.
- On one green full run on `origin/main`, record for each test of the six pytest lanes, and for each detector of
  `detectors-ci`: the source files it executed (coverage contexts per test), the files it opened and the network
  connections it made (a `sys.addaudithook` recorder of `open` and `socket.connect` events), and whether it started a
  subprocess.
- Replay the twenty pairs of the station Dream's entry of 2026-12-04 (listed in Story 117.49's evidence) against
  those records. A test reruns when what it read meets the diff since, when it started a subprocess, when it read past
  the tree (the checkout's git refs or history, a path under the home directory outside the checkout, the network:
  the rule Story 117.49 applies to lanes), or when it or its file is new or changed. Weight each test by its recorded
  duration and workers.
- The recorder and the replay script live in the run's scratch. No tracked file changes except this story spec.

Ledger key: `117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse`.

### Living CAP citations

- spec-pyforge-steward CAP-175 / FR-49 (measured, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Report the numbers per lane and in total, with the method, here.
- Count a test that started a subprocess as rerun every time: the recorder cannot see what the child read.

**Never:**
- Never commit the recorder, a plugin, a `conftest.py` or a task change.
- Never judge the verdict against any bar but the operator's 50%.

## Acceptance Criteria

**Given** the seven lanes and the twenty pairs of the station Dream's entry of 2026-12-04
**When** one green full run records what each of their tests read and the pairs are replayed
**Then** this spec reports the follow-up lane work a test-level reuse would save
**And** its verdict reads go at 50% or more and stop below it

- **AC1: the record.** Each test of the six pytest lanes, and each detector of `detectors-ci`, has its executed source
  files, opened files, network connections, subprocess flag and duration recorded from one green full run on a named
  `origin/main` commit.
- **AC2: the replay.** Each of the twenty pairs reports the lane work a full run selects, what lane reuse leaves, and
  what test-level reuse would leave, per lane and in total.
- **AC3: the cost.** The report states the recording run's overhead over an unrecorded run of the same lanes, and the
  share of the seven lanes' work in tests that started a subprocess.
- **AC4: the verdict.** Go when the projected saving on the twenty pairs is at least 50% of the follow-up lane work,
  stop below it. Go unblocks Story 117.51; stop leaves it blocked and says why.

## Verification

- `test -z "$(git diff --name-only origin/main...HEAD -- src scripts tests)"`

</intent-contract>
