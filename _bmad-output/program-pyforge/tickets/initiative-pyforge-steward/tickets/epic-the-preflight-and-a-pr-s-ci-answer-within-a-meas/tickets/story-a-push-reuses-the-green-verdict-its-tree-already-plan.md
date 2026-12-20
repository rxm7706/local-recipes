---
title: '117.17: A push reuses the green verdict its tree already has'
type: feature
ticket: 17
created: '2026-11-26'
status: done
story: 117-17-a-push-reuses-the-green-verdict-its-tree-already-has
spec: spec-pyforge-steward
difficulty: 'medium'
flag-exempt: detector-or-gate   # the preflight is a check that judges; a gated gate reports a silent green (spec-feature-flag-governance Q2)
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_preflight_verdict_reuse.py'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The operator runs the full preflight before a push, as AGENTS.md asks, and the pre-push hook then runs `pr-preflight` again on the same tree: 98 s at touched scope, about ten minutes at full, judging nothing a green run has not judged.

**Approach:** Before any install or lane, `pr-preflight` looks in its journal for a run with verdict `ok` whose recorded tree hash, base commit and gate-variable digest (`PYFORGE_*`, `HERALD_*`, `CI*` and `PYTEST_ADDOPTS`) equal this run's, and in which every lane this run selects passed; that makes a wider scope cover a narrower one and never the reverse. The tree hash covers the lane graph and `pixi.lock`, which are tracked files, so neither needs a digest of its own. On a clean working tree with such a run it prints the run it reuses, journals a `reuse` record naming it, and exits 0. Each run of a clean tree that did not move while its lanes ran journals those three values. Anything else runs the lanes. `PYFORGE_PREFLIGHT_REUSE=0` runs them regardless.

Ledger key: `117-17-a-push-reuses-the-green-verdict-its-tree-already-has`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-154 (un-preflighted pushes are refused; realized, no text change).
- spec-pyforge-steward STEWRD-CAP-175 / FR-49.
- No AD moves.

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe.
- Measure before and after with the harness that measured the baseline (same tree shape, same machine).
- Journal every reuse with the run id it reuses.

**Never:**
- Never reuse a red, interrupted or deferred-lane verdict, a verdict of a narrower scope, or a `reuse` record itself.
- Never reuse across a dirty or untracked file, another tree, another base or another lane graph.

## Acceptance Criteria

**Given** a journaled green run of this tree at this scope or wider
**When** `pr-preflight` runs again on the clean tree
**Then** it exits 0 without starting a lane and journals the reuse
**And** every difference the story names runs the lanes

- **AC1 — The reuse tests pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_verdict_reuse.py -q
  ```

- **AC2 — A second full preflight of an unchanged clean tree reuses the first.** Expected: exit 0 in under 15 s, a `reuse` record in `.steward/preflight-runs.jsonl`.

  ```bash
  PYFORGE_PREFLIGHT_SCOPE=full pixi run --frozen -e pyforge-guild pr-preflight
  ```

</intent-contract>

## Evidence (2026-11-26)

`grep -n head_sha src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py`: the head sha is journaled and never read back. Two full runs of one tree: 606 s and 652 s.

## Review round (2026-11-26)

The independent review found paths to a green verdict that no lane had earned, and sent the story back. Each is closed and held by a test in `test_preflight_verdict_reuse.py`:

- **The state was the tree, not the commit.** Some detectors judge history (commit subjects, per-commit diffs): a squash or a reworded subject keeps the tree. The commit is now part of the state.
- **No age limit.** Some detectors judge a date. The local day is part of the state, and a green run older than half an hour is not reused: lanes also read state no hash covers (loop homes, refs, what GitHub answers), so a verdict stands only for the push that follows it.
- **A later red run of the same state did not take the green back.** It does now.
- **`PYTEST_ADDOPTS` was not in the state**, and it can deselect tests. It is, and so is whether a GitHub token is set (never its value).
- **A full run did not cover a touched run**, the push the story is for: a touched run swaps `detectors-ci` for five detectors that `detectors-ci` runs. A green `detectors-ci` now stands for them.
- **A reuse record dropped the deferred lanes.** It lists them, and `verify-deferred` reads it.

Known limit, stated in the how-to: within the half hour, state outside the tree is as it was when the lanes ran.

## Criteria from v6 epics.md (Story 117.17)

As the operator who runs the full preflight and then pushes,
I want the pre-push preflight to pass at once when its journal holds a green run of the same tree at the same or a wider scope,
So that one tree is judged once.

**Type:** feature • **Effort:** M • **Deps:** 66.2, 71.3 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-154 (un-preflighted pushes are refused; realized, no text change: a tree with a journaled green run is preflighted), STEWRD-CAP-175 / FR-49; no AD moves
**Flag:** exempt, `detector-or-gate` (the preflight is a check that judges; a gated gate is a silent green). Opt-out: `PYFORGE_PREFLIGHT_REUSE=0` runs the lanes again
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py`, `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_verify.py`, `src/shared/packages/pyforge-steward/tests/unit/test_preflight_verdict_reuse.py` (new), `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md`, `docs/how-to/` page naming the preflight, if one states that every push runs every lane
**Spec:** `planning-artifacts/specs/spec-117-17-a-push-reuses-the-green-verdict-its-tree-already-has.md`
**Given** AGENTS.md has the operator run the full preflight before any push, and the pre-push hook then runs `pr-preflight` again on the same tree: a second run of 98 s at touched scope or about ten minutes at full, judging nothing new
**When** `pr-preflight` starts on a clean working tree whose commit, tree hash, base commit, local day and gate variables (`PYFORGE_*`, `HERALD_*`, `CI*`, `PYTEST_ADDOPTS`, and whether `GH_TOKEN` and `GITHUB_TOKEN` are set) equal those a journaled run recorded with verdict `ok` no more than half an hour ago, and every lane this run selects passed in that run, a touched run's fast-core detectors counting as passed where `detectors-ci`, which runs each of them, passed (so a full run covers the touched run of the same commit, never the reverse)
**Then** it prints the run it reuses, journals a `reuse` record naming that run, and exits 0 without starting a lane
**And** any difference (a dirty or untracked file, another tree hash, which a changed lane graph or `pixi.lock` gives, another base, another value of a gate variable, a lane the earlier run deferred, cut or failed, a red or interrupted run, a later run of the same state that was not green, a reworded or squashed commit of the same tree, another day, a green run older than half an hour, `PYFORGE_PREFLIGHT_REUSE=0`) runs the lanes as before; a reuse record is never itself the proof of another reuse, and it lists what its run leaves to CI, which `steward preflight verify-deferred` reads
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8107, the archived Story 117.17's `**FR/AD:**` field: spec-pyforge-steward CAP-154 (un-preflighted pushes are refused; realized, no text change: a tree with a journaled green run is preflighted
