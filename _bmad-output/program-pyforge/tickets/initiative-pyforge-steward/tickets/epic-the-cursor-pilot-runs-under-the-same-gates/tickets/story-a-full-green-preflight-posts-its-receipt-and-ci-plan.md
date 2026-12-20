---
title: '156.2: a full green preflight posts its receipt and CI requires it'
type: feature
ticket: 2
created: '2026-11-29'
status: done
story: 156-2-a-full-green-preflight-posts-its-receipt-and-ci-requires-it
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py'
  - 'scripts/preflight_receipt_check.py'
  - '.github/workflows/detectors.yml'
  - 'docs/governance/machine-readiness.yaml'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/machine.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/'
  - 'src/shared/packages/pyforge-steward/tests/meta/'
  - 'tests/scripts/'
  - 'AGENTS.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/contract.md'
  - 'docs/how-to/run-a-deferral-burn-down.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-156-2-a-full-green-preflight-posts-its-receipt-and-ci-requires-it.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Ruling D3: a commit-status receipt, not a local `gh pr create` refusal (the skip log exists only where the hook runs; gap analysis section 3, item 5). Every machine then needs gh auth that can post a status: a `steward init` row.

**Approach:** After the verdict of a full run (scope `full`, exit 0, `git status --porcelain` empty, no skip), the run records its receipt for the exact `HEAD` (`~/.cache/pyforge-preflight-tmp/receipts/<sha>.json`, on disk and outside the checkout) and posts `repos/<owner>/<repo>/statuses/<HEAD sha>` with `state=success`, `context=pyforge/preflight-full` and a description naming the lane count, through `pyforge.core.process`. The order matters, because GitHub refuses a status on a commit it does not have (HTTP 422): the full run in the `pre-push` hook runs before the push, so when `HEAD` is not yet on `origin` the run hands the post to a detached waiter, `pyforge steward preflight receipt post --sha <sha> --wait <seconds>` (a verb of the existing `preflight` duty, so the duty count does not move), which polls `repos/<repo>/commits/<sha>` until the push lands, posts once, and writes a timeout beside its receipt; the same verb, run by hand after a push, posts a recorded receipt and refuses with exit 2 when no green full run recorded that exact SHA. A failed post is a warning, never a red verdict. The CI step's script runs last in its Detectors job and waits for the receipt: it polls `commits/<pull_request.head.sha>/statuses` (the PR head, never the merge ref `GITHUB_SHA`) with the workflow's token (`statuses: read`) for a bounded time (`PREFLIGHT_RECEIPT_WAIT`, default 600 s), passes as soon as a success status from that context appears, passes at once on a recipes-only diff, and exits 1 at the bound. A receipt posted after the bound needs a re-run of that job (`gh run rerun <run-id> --failed --repo rxm7706/local-recipes`), which the how-to and `contract.md` name. The row `gh-status-write` is a `command` probe (`gh api repos/<repo> --jq .permissions.push` prints `true`). Tests with a faked `gh` and a fake clock first.

Ledger key: `156-2-a-full-green-preflight-posts-its-receipt-and-ci-requires-it`. Type / Effort / Deps: feature / M / 155.1, 155.2. Flag: `flag-exempt: detector-or-gate` (a CI job, a test task or a preflight report).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-159 (the receipt and its CI step) and STEWRD-CAP-183 (the `gh-status-write` row), each amended 2026-11-29; no AD moves.

## Boundaries & Constraints

**Always:**
- Post only the exact `HEAD` the run judged.
- Keep the receipt out of the verdict: a failed post never turns a green run red.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never post a receipt from a touched-scope run, a skip or a dirty tree.
- Never post to a repository other than `rxm7706/local-recipes`.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the skip journal `.steward/preflight-skips.log` is gitignored and per checkout, so nothing on a PR says whether a full preflight passed, and PR #2460 merged with 60 skipped pushes
**When** a full `pr-preflight` that exits 0 on a clean tree posts the commit status `pyforge/preflight-full` (state `success`) on the `HEAD` it ran through `gh api`, at once when that commit is on `origin` and through a detached waiter that posts once the push lands when it is not (the `pre-push` case), a blocking step in `.github/workflows/detectors.yml` waits a bounded time for that status on the PR's head and reds a PR that changes a path outside `recipes/` when none arrives, and `steward init` gains the `gh-status-write` row
**Then** a faked `gh` shows a green full run on a clean tree posting once on the exact `HEAD`, a run whose `HEAD` is not yet on `origin` (the faked `gh` answering 422) posting once after the faked push lands, `receipt post` refusing a SHA no green full run recorded, and a touched run, a red run, a dirty tree and `PYFORGE_PREFLIGHT_SKIP=1` posting nothing; with a fake clock the step's script exits 0 when the status appears inside the bound, non-zero when none appears by it, and 0 at once on a recipes-only diff
**And** `steward init` reports `gh-status-write` not ok for an account without push permission, and steward's suites pass

- **AC1 — The receipt posts only when it should.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit -q -k receipt
  ```

- **AC2 — The CI step's script judges both ways, and waits.** Expected: exit 0, and no `SKIPPED` line (keep the script stdlib-only, or run it where CI runs it).

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts -q -rs -k preflight_receipt
  ```

- **AC3 — The row is listed.** Expected: exit 0, listing gh-status-write.

  ```bash
  pixi run -e pyforge-guild pyforge steward init --list
  ```

- **AC4 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC5 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

- **AC6 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

- **AC7 — The post-after-push verb is in the contract.** Expected: prints 1 or more.

  ```bash
  grep -c 'receipt post' _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-159 and STEWRD-CAP-183 (each amended 2026-11-29); FR-32 (amended with STEWRD-CAP-159); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-29 entry "the gates bind every machine and every PR, and the Cursor pilot runs under them".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 156, minted with this story.
- Ledger key: `156-2-a-full-green-preflight-posts-its-receipt-and-ci-requires-it`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): the receipt's order is specified: GitHub refuses a status on a commit it does not have, and the full run in the `pre-push` hook runs before the push, so a detached `receipt post` waiter posts once the push lands and the CI step waits a bounded time for the status on the PR head; without this every non-recipe PR, this one included, would red. STEWRD-CAP-159's text holds as rendered.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3). Red first: AC1 exit 2 (`preflight_receipt` did not exist; collection failed); AC2 exit 1 (6 failed: `scripts/preflight_receipt_check.py` did not exist); the receipt-step meta-test (`tests/meta/test_detectors_receipt_step.py`) exit 1 against `HEAD`'s `detectors.yml` (2 failed); the `gh-status-write` row test exit 1 (no such row). Green: AC1 exit 0 (14 passed), AC2 exit 0 (6 passed), AC3 exit 0 (lists `gh-status-write`), AC4 `pyforge-steward-test` exit 0, AC6 `lint-types` exit 0, AC7 prints 4. Status `in-review` until the independent code review (Step 4).
  - **AC2's SKIPPED lines.** The 41 `SKIPPED` lines are other `tests/scripts` files' module-level `importorskip` in the stdlib `pyforge-ci` env, collected before `-k` deselects them; none is a `preflight_receipt` test, and the script is stdlib-only.
  - **Which run posts.** `preflight.main` calls `preflight_receipt.after_run` after the verdict. It posts only when the scope is `full`, the exit is 0, `git status --porcelain` is empty, `PYFORGE_PREFLIGHT_SKIP` is not `1`, and the journal's last record for a run (one with `head_sha`) is green, full, on `HEAD`, with its tree unchanged while it ran. A reused green run of the same tree counts: it journals the same facts.
  - **The waiter.** `python -m pyforge.steward preflight receipt post --sha <sha> --wait 1800`, started in its own session with no inherited stdio (its output appends to `~/.cache/pyforge-preflight-tmp/receipts/waiter.log`), polls `repos/rxm7706/local-recipes/commits/<sha>` every 10 s. A smoke run with an unrecorded SHA exits 2.
  - **The CI step.** The Detectors job's last step runs only on `pull_request`, with `GH_TOKEN` and `PREFLIGHT_RECEIPT_WAIT=600`; the job gains `permissions: {contents: read, statuses: read}` and a 25-minute timeout (12 minutes of detectors plus the wait). The changed paths come from `git diff --name-only base...head` (the job checks out with `fetch-depth: 0`); a diff it cannot read is not recipes-only, so the receipt is required.
  - AC5 `pyforge-steward-live-test` exit 1, on the two causes this PR closes later: the ledger keys not yet `done` (`test_capability_ledger_live`), and the steward skill's moved citations (`test_skf_steward_skill`).
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.
- 2026-11-30: the first full `pr-preflight` found core's `test_station_exclusions_only_shrink` red on `preflight_receipt.py`'s direct `subprocess` calls: the git reads now go through `PosixProcess().run` and the detached waiter through `PosixProcess().spawn_detached`, both `pyforge.core.process`; `pyforge-core-live-test` exit 0.
- 2026-11-30: the third full `pr-preflight` found steward's touched-module coverage floor red on `preflight_receipt.py` (77.5% < 80%): tests now drive `after_run` against a real temporary repository and journal (a green full run on HEAD posts; a red, touched, tree-moved or other-head record, a dirty tree or no journal posts nothing; an exploding `gh` is a warning), and the default `gh` and spawn adapters through a fake `pyforge.core.process`. Module coverage 98% (22 passed).

## Criteria from v6 epics.md (Story 156.2)

As an operator reviewing a non-recipe PR,
I want proof on the PR that a full preflight passed on its head,
So that a branch pushed with every preflight skipped cannot merge.

**Type:** feature • **Effort:** M • **Deps:** 155.1, 155.2 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-159 and STEWRD-CAP-183 (each amended 2026-11-29); FR-32 (amended with STEWRD-CAP-159); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a CI job, a test task or a preflight report)
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py`, `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py`, `scripts/preflight_receipt_check.py`, `.github/workflows/detectors.yml`, `docs/governance/machine-readiness.yaml`, `src/shared/packages/pyforge-steward/src/pyforge/steward/machine.py`, `src/shared/packages/pyforge-steward/tests/unit/`, `src/shared/packages/pyforge-steward/tests/meta/`, `tests/scripts/`, `AGENTS.md`, `docs/how-to/run-a-deferral-burn-down.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md`
**Spec:** `planning-artifacts/specs/spec-156-2-a-full-green-preflight-posts-its-receipt-and-ci-requires-it.md`
**Given** the skip journal `.steward/preflight-skips.log` is gitignored and per checkout, so nothing on a PR says whether a full preflight passed, and PR #2460 merged with 60 skipped pushes
**When** a full `pr-preflight` that exits 0 on a clean tree posts the commit status `pyforge/preflight-full` (state `success`) on the `HEAD` it ran through `gh api`, at once when that commit is on `origin` and through a detached waiter that posts once the push lands when it is not (the `pre-push` case), a blocking step in `.github/workflows/detectors.yml` waits a bounded time for that status on the PR's head and reds a PR that changes a path outside `recipes/` when none arrives, and `steward init` gains the `gh-status-write` row
**Then** a faked `gh` shows a green full run on a clean tree posting once on the exact `HEAD`, a run whose `HEAD` is not yet on `origin` (the faked `gh` answering 422) posting once after the faked push lands, `receipt post` refusing a SHA no green full run recorded, and a touched run, a red run, a dirty tree and `PYFORGE_PREFLIGHT_SKIP=1` posting nothing; with a fake clock the step's script exits 0 when the status appears inside the bound, non-zero when none appears by it, and 0 at once on a recipes-only diff
**And** `steward init` reports `gh-status-write` not ok for an account without push permission, and steward's suites pass
**Status:** done
