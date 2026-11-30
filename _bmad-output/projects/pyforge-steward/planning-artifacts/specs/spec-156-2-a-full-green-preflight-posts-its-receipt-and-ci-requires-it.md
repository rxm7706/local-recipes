---
title: '156.2: a full green preflight posts its receipt and CI requires it'
type: 'feature'
created: '2026-11-29'
status: 'draft'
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
  - 'docs/how-to/run-a-deferral-burn-down.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-156-2-a-full-green-preflight-posts-its-receipt-and-ci-requires-it.md'
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Ruling D3: a commit-status receipt, not a local `gh pr create` refusal (the skip log exists only where the hook runs; gap analysis section 3, item 5). Every machine then needs gh auth that can post a status: a `steward init` row.

**Approach:** After the verdict of a full run (scope `full`, exit 0, `git status --porcelain` empty, no skip), post `repos/<owner>/<repo>/statuses/<HEAD sha>` with `state=success`, `context=pyforge/preflight-full` and a description naming the lane count, through `pyforge.core.process`; a failed post is a warning, never a red verdict. The CI step's script reads `commits/<head sha>/statuses` with the workflow's token and the PR's changed paths, and exits 1 when a non-recipe PR has no success status from that context. The row `gh-status-write` is a `command` probe (`gh api repos/<repo> --jq .permissions.push` prints `true`). Tests with a faked `gh` first.

Ledger key: `156-2-a-full-green-preflight-posts-its-receipt-and-ci-requires-it`. Type / Effort / Deps: feature / M / 155.1, 155.2. Flag: `flag-exempt: detector-or-gate` (a CI job, a test task or a preflight report).

### Living CAP citations

- spec-pyforge-steward CAP-159 (the receipt and its CI step) and CAP-183 (the `gh-status-write` row), each amended 2026-11-29; no AD moves.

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
**When** a full `pr-preflight` that exits 0 on a clean tree posts the commit status `pyforge/preflight-full` (state `success`) on the `HEAD` it ran through `gh api`, a blocking step in `.github/workflows/detectors.yml` reds a PR that changes a path outside `recipes/` when its head has no such status, and `steward init` gains the `gh-status-write` row
**Then** a faked `gh` shows a green full run on a clean tree posting once on the exact `HEAD` and a touched run, a red run, a dirty tree and `PYFORGE_PREFLIGHT_SKIP=1` posting nothing; the step's script exits non-zero on a fixture head with no status, 0 with one, and 0 on a recipes-only diff
**And** `steward init` reports `gh-status-write` not ok for an account without push permission, and steward's suites pass

- **AC1 — The receipt posts only when it should.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit -q -k receipt
  ```

- **AC2 — The CI step's script judges both ways.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts -q -k preflight_receipt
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

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-159 and CAP-183 (each amended 2026-11-29); FR-32 (amended with CAP-159); no AD moves.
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
