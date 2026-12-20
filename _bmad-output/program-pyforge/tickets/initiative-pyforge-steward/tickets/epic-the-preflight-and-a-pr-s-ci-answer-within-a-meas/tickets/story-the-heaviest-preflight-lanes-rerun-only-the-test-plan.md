---
title: '117.51: The heaviest preflight lanes rerun only the tests a change can reach'
type: feature
ticket: 51
created: '2026-12-04'
status: blocked
story: 117-51-the-heaviest-preflight-lanes-rerun-only-the-tests-a-change-can-reach
spec: spec-pyforge-steward
difficulty: 'heavy'
flag-exempt: detector-or-gate   # the preflight is a check that judges; a gated gate reports a silent green (spec-feature-flag-governance Q2)
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py", "src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/", "pixi.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/tickets/story-every-pytest-preflight-lane-is-measured-for-test-plan.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Blocked** on Story 117.50's verdict (operator ruling of 2026-12-04, "50%"). It unblocks only on a go: a projected
saving of at least half of the follow-up lane work. On unblock, this spec takes 117.50's numbers, names its full
surface, and STEWRD-CAP-175 takes its amendment through a memlog decision and a render.

**Problem:** a follow-up commit's full preflight reruns every lane CI's rules select for its diff from `origin/main`.
Lane reuse (Story 117.49) stopped at its measurement: 34 lanes would always run, because their tests read
`origin/main`, the branch's diff or the home directory (or, for `preflight-prove-rows`, because it has no CI
counterpart), and the 32 of them with a budget row hold 92.5% of the budgeted lane work (the station Dream's entry of
2026-12-05). The lanes this story would change are the pytest lanes and detectors Story 117.50 measures; that story's
first scope, seven lanes, was widened by the operator's ruling of 2026-12-05.

**Approach:** rerun only the tests a change can reach, from what each test recorded reading.
- A green full run records, for each test and detector 117.50 measured, the source files it executed, the files it
  opened and whether it started a subprocess (the recorder 117.50 measured from its run's scratch; this story moves it
  into `pyforge-testing-kit`).
- A later full run, on a commit that descends from that run, the same local day, against the same `origin/main`
  commit, with the same gate variables and `pixi.lock`, reruns only the tests whose reads the diff since meets, the
  tests that started a subprocess, and the new and changed tests. It reuses the rest, and the journal names the run
  each reused test came from.

Ledger key: `117-51-the-heaviest-preflight-lanes-rerun-only-the-tests-a-change-can-reach`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (amended at this Story's unblock, and only on 117.50's go).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Rerun every test on any doubt: a red test, a dirty tree, another local day, `origin/main` commit, `pixi.lock` or
  gate variable, and `PYFORGE_PREFLIGHT_REUSE=0`.
- Rerun every test whose reads reach past the tree (git refs or history, the home directory, GitHub), as Story
  117.49 would have run such lanes.
- CI still runs every test.

**Never:**
- Never move a lane, workflow, trigger or path filter.
- Never reuse a test that started a subprocess.

## Acceptance Criteria

**Given** Story 117.50's verdict is go
**When** a follow-up commit's full preflight runs
**Then** the lanes 117.50 measured rerun only the tests a change can reach
**And** the follow-up lane work falls by at least the share 117.50 projected, less a tolerance this spec states at
unblock

- **AC1: the saving holds.** Replayed on 117.50's pairs, the follow-up lane work falls by at least the projected
  share, less the stated tolerance.
- **AC2: any doubt reruns every test.** Each doubt in the Always list's first item reruns every test of those
  lanes; a test whose reads reach past the tree always reruns, alone, and its lane's other tests may still be
  reused.
- **AC3: a reused test names its source.** The journal names the run each reused test came from.

## Verification

- Named at unblock, from 117.50's report.

</intent-contract>

## Criteria from v6 epics.md (Story 117.51)

As the operator who pushes a story's follow-up commits,
I want the lanes a follow-up commit runs to rerun only the tests whose recorded reads the change since meets,
So that a follow-up commit's full preflight saves at least half of its lane work.

**Type:** feature • **Effort:** L • **Deps:** 117.49, 117.50 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (amended at this Story's unblock, and only on 117.50's go); no AD moves
**Flag:** exempt, `detector-or-gate` (as Story 117.49). Opt-out: `PYFORGE_PREFLIGHT_REUSE=0` reruns every test
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py`, `src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/` (the recorder's home), `pixi.toml` (the measured lanes' tasks); the rest is named at unblock from 117.50's report
**Spec:** `planning-artifacts/specs/spec-117-51-the-heaviest-preflight-lanes-rerun-only-the-tests-a-change-can-reach.md`
**Given** Story 117.50's verdict is go: test-level reuse in the lanes it measures is projected to save at least half of the follow-up lane work
**When** a green full run records what each test of those lanes read, and a later full run on a commit that descends from it, on the same local day against the same `origin/main` commit with the same gate variables and `pixi.lock`, reruns only the tests whose reads the diff since meets, the tests that started a subprocess, and the new and changed tests
**Then** the follow-up run's lane work falls by at least the share 117.50 projected, less a tolerance its story spec states, measured on the same pairs
**And** a red test, a dirty tree, another local day, `origin/main` commit, `pixi.lock` or gate variable, and `PYFORGE_PREFLIGHT_REUSE=0` rerun every test, as does a test whose reads reach past the tree; CI still runs every test; and no lane, workflow, trigger or path filter moves
**Status:** blocked (on Story 117.50's verdict; operator ruling of 2026-12-04, "50%")

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8652, the archived Story 117.51's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (amended at this Story's unblock, and only on 117.50's go); no AD moves
