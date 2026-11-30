---
title: '156.1: steward preflight prove-row proves a fixed row''s test fails without its fix'
type: 'feature'
created: '2026-11-29'
status: 'ready-for-dev'
story: 156-1-steward-preflight-prove-row-proves-a-fixed-row-s-test-fails-without-its-fix
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/prove_row.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/'
  - 'src/shared/packages/pyforge-steward/tests/meta/'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/contract.md'
  - 'docs/how-to/run-a-deferral-burn-down.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-156-1-steward-preflight-prove-row-proves-a-fixed-row-s-test-fails-without-its-fix.md'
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

**Problem:** The revert-test needs a station environment, so it cannot be a cheap CI detector (gap analysis section 3, item 2). It becomes a documented command that the how-to (Story 155.4) and the reviewer call per row (D14), sharing the hunk primitive of doctor's `hunk-survival` (Story 77.2).

**Approach:** A module `prove_row.py` under the existing `preflight` duty, reading the row from its station's tracked ledger, its resolution line's test node (the form Story 77.1 requires) and the resolving commit (plain git, the primitive Story 77.2 uses, through `pyforge.core.process`). Scratch: `git worktree add --detach` under the preflight scratch root (on disk, Story 155.2), removed in a `finally`. Order: revert and run (expect a non-zero pytest exit), restore and run (expect 0), then the node on `origin/main` in a second detached worktree when the file exists there (expect non-zero or not collected). Exit 0, 1 or 2 as the CAP says, one JSON report with `--json`. Fixture repositories first.

Ledger key: `156-1-steward-preflight-prove-row-proves-a-fixed-row-s-test-fails-without-its-fix`. Type / Effort / Deps: feature / L / doctor 77.2 (the hunk primitive; same PR). Flag: `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-186, minted 2026-11-29; no AD moves (a verb of the existing `preflight` duty).

## Boundaries & Constraints

**Always:**
- Work only in scratch worktrees; the session's checkout and index are never touched.
- Remove every scratch worktree and its admin entry on every exit, including a crash and an interrupt.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never write a ledger row.
- Never run a test outside its station's environment.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** about 40 tests of the burn-down of PR #2460 pass with their fix reverted, and its 708 shell calls hold no fail-first run
**When** `steward preflight prove-row <DW-id>` finds the commit that wrote the row's resolution line, reverts its hunks outside tests and planning files in a scratch worktree, runs the row's test node in its station environment, restores, and runs again, and also runs the node on `origin/main` when it exists there
**Then** it exits 0 only for fail-without and pass-with; 1, naming the row and the half that failed, for a test that passes without its fix or passes on `origin/main`; 2 for a row it cannot judge
**And** no exit leaves a worktree, a branch or a changed file behind; the verb is in `contract.md`; steward's duty count does not move; steward's suites pass

- **AC1 — The fixture repositories reach every exit.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit -q -k prove_row
  ```

- **AC2 — The verb is in the contract.** Expected: prints 1 or more.

  ```bash
  grep -c 'prove-row' _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/contract.md
  ```

- **AC3 — No scratch worktree is left.** Expected: exit 0 after the suite.

  ```bash
  python3 -c "import subprocess,sys; o=subprocess.run(['git','worktree','list','--porcelain'],capture_output=True,text=True,check=True).stdout; sys.exit(1 if 'pyforge-preflight-' in o else 0)"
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

- Capabilities: spec-pyforge-steward CAP-186 (minted 2026-11-29); FR registered with it; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-29 entry "the gates bind every machine and every PR, and the Cursor pilot runs under them".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 156, minted with this story.
- Ledger key: `156-1-steward-preflight-prove-row-proves-a-fixed-row-s-test-fails-without-its-fix`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
