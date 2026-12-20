---
title: '85.1: The live writer-lock proof runs on a pull request into another base'
type: bugfix
ticket: 1
created: '2026-12-11'
status: done
story: 85-1-the-live-writer-lock-proof-runs-on-a-pull-request-into-another-base
spec: spec-pyforge-doctor
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ['.github/workflows/pyforge-station-tests.yml']
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-live-writer-lock-proof-runs-on-a-dispatched/tickets/story-the-live-writer-lock-proof-runs-on-a-dispatched-plan.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/writer_lock.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_live_cutover_ledger.py
  - docs/dreams/pyforge-doctor.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `test_writer_lock_reports_this_checkout_is_the_writer` (doctor's live half) reads `git merge-base refs/remotes/origin/main HEAD` through `writer_lock.gather` (DOCTOR-CAP-100). Story 57.3's step "Name the base tip as origin/main" names the merge commit's first parent as `origin/main` on a pull request whose base is `main`; Story 71.1 made a dispatched branch run fetch `main` and deepen. A pull request into any other base gets neither. Its two-commit checkout holds only the merge commit and its parents, so the source answers the cannot-evaluate WARN where the test asserts OK. Pull request #2541, the first planning change into `bmad-v7-execution-2026-12-11`, failed this way on run 48759281336. The full local `pr-preflight` passed on the same commit, because a local checkout has `origin/main`.

**Approach:** run the step on every pull request. On one whose base is `main` it keeps Story 57.3's path: the base tip is `main`'s tip, named as the ref. On one whose base is anything else, the base tip is not `main`'s, so the step takes Story 71.1's path: fetch `main` at depth 1, then deepen `main` and the checked-out commit by 25, 100 and 400 commits until `git merge-base` resolves. The step fails on the last `git merge-base` when the two never meet. The push and dispatch paths do not change.

Ledger key: `85-1-the-live-writer-lock-proof-runs-on-a-pull-request-into-another-base`.

### Living CAP citations

- spec-pyforge-doctor DOCTOR-CAP-100 (a chain write off the writer is named; its live proof; realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- The paths for a pull request into `main`, a push and a dispatch stay as they were.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never change the test, `writer_lock.py`, or what either asserts.
- Never name a base tip that is not `main`'s as `origin/main`.
- Never add a flag, a capability or an architecture decision.

## Acceptance Criteria

**Given** a pull request into a base other than `main` has no `refs/remotes/origin/main`, so the live writer-lock test finds no merge base
**When** the step runs on that pull request, fetches `main` and deepens both sides until they meet
**Then** the merge base resolves at the point where the base branch left `main`, and a pull request into `main` and a dispatched branch run resolve as before
**And** `doctor-live-test` passes on a pull request into the execution branch

- **AC1 — A pull request into the execution branch passes `doctor-live-test`.** Expected: on this Story's own pull request, whose base is `bmad-v7-execution-2026-12-11`, every `doctor-live-test` shard the `changes` job sets concludes `pass`.

  ```bash
  gh pr checks bmad-v7-exec-ci-base-2026-12-11 --repo rxm7706/local-recipes
  ```

- **AC2 — The workflow still parses, and its pull request and push path lists still match.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_workflow_path_filters_match.py -q
  ```

</intent-contract>

## Result (2026-12-11)

- Against GitHub, as CI runs it: a fresh repository fetched #2541's merge commit `a680007f6c` (parents `fa1314b136` and `d4bf8f1e1d`) at `--depth=2`, as `actions/checkout` does, with no `refs/remotes/origin/main`. The step's script, taken from the workflow file, ran with `EVENT=pull_request`, `BASE_REF=bmad-v7-execution-2026-12-11` and `GITHUB_SHA` set to that commit, under `git` 2.56.1, the version the runner's `/usr/bin/git` reports in run 48759281336. It exited 0 after one deepening, and the merge base is `fa1314b136`, where the execution branch left `main`. `writer_lock.gather` on that checkout read OK ("is the writer"). Before the change the step's `if:` skipped it on such a pull request, and CI read the WARN "no merge base of origin/main and HEAD" (run 48759281336).
- On simulated checkouts from a local bare remote that borrows the repository's objects: a pull request into `main` reads OK at the base tip `bb49b2c66b` with no fetch, before and after the change, and a branch run dispatched at `d4bf8f1e1d` reads OK at `fa1314b136`, before and after. In that simulation the dispatched path's deepening met only under this machine's `git` 2.53.0, not 2.56.1; against GitHub 2.56.1 meets, so that difference belongs to the local remote, not to the step.
- Reviewed independently before landing. The review's findings changed this record and the Dream entry: the runner's `git` version, a ruling cited from a branch that does not hold it yet, the scope of "every pull request", and AC1's command.
- Known limit, unchanged from Story 71.1's path: the step deepens `main` by at most 525 commits past its tip. A base that has not taken `main` in that many of `main`'s commits gets no merge base, and the step fails loudly on its last `git merge-base`.

## Criteria from v6 epics.md (Story 85.1)

As the operator who lands the BMAD v7 move's planning changes by pull request into `bmad-v7-execution-2026-12-11`,
I want `doctor-live-test` to find the merge base of `origin/main` and the pull request on that run,
So that a pull request into a base other than `main` is red only for a real failure.

**Type:** fix • **Effort:** S • **Deps:** 57.3, 71.1 • **FR/AD:** spec-pyforge-doctor DOCTOR-CAP-100 (realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix: CI wiring)
**Surface:** `.github/workflows/pyforge-station-tests.yml` (`doctor-live-test`'s step "Name the base tip as origin/main")
**Spec:** `planning-artifacts/specs/spec-85-1-the-live-writer-lock-proof-runs-on-a-pull-request-into-another-base.md`
**Given** Story 57.3's step names the base tip as `origin/main` on a pull request only when its base is `main`, so pull request #2541, into `bmad-v7-execution-2026-12-11`, failed `test_writer_lock_reports_this_checkout_is_the_writer` with "no merge base of origin/main and HEAD" (run 48759281336)
**When** the step runs on every pull request and, on one whose base is not `main` and whose checkout lacks the ref, fetches `main` and deepens both sides (25, then 100, then 400 commits) until `git merge-base` resolves, as Story 71.1's dispatched run does
**Then** the step, run as the workflow states it on a two-commit checkout of #2541's merge commit fetched from GitHub, resolves the merge base where the execution branch left `main`, and `writer_lock.gather` reads OK where CI read the failure's message; on simulated checkouts a pull request into `main` and a dispatched branch run still read OK
**And** this Story's own pull request, into the execution branch, passes `doctor-live-test`, and the paths for a pull request into `main`, a push and a dispatch are unchanged
**Status:** done
