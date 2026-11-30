---
title: '157.1: prove-row judges a new test in an existing test file and proves each hunk of a fix'
type: 'feature'
created: '2026-11-30'
status: 'draft'
story: 157-1-prove-row-judges-a-new-test-in-an-existing-test-file-and-proves-each-hunk-of-a-fix
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/prove_row.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/contract.md'
  - 'docs/how-to/run-a-deferral-burn-down.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-157-1-prove-row-judges-a-new-test-in-an-existing-test-file-and-proves-each-hunk-of-a-fix.md'
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `prove-row` cannot judge a new test added to a test file that already exists on `origin/main`. Its origin-main half checks only that the node's file is there (`prove_row.py:350-353`), runs the node, and pytest exits 4 on a node it cannot find; `_verdict` reads exit 4 as "cannot be judged" (`prove_row.py:297-304`). The Cursor pilot hit it (warden `cursor-pilot-2026-11-30/run.jsonl`, `prove-row DW-6-8-5` exit 2) and moved every test to a new module to get around it (DW-steward-cursor-pilot-2026-11-30-1). The verb has two more gaps the audit found or this epic needs. It reverts all of a commit's hunks at once (`prove_row.py:326-341`), so a sub-fix no test pins passes (the pilot's W1 and W2; DW-steward-cursor-pilot-2026-11-30-2, its second half). And it resolves a node only inside the station's package (`prove_row.py:242-255`) and runs it from there (`prove_row.py:283-285`), so a row whose test lives under the repository's `tests/scripts/` (the session hook's and the receipt check's tests, Stories 157.3 and 157.4) is exit 2.

**Approach:** Three changes to `prove_row.py`, tests first, each shown red on the unchanged code.
1. **The absent node.** The origin-main half runs only when the node exists on `origin/main`: its file is there, and that copy defines the node's test function (and its class, for a `Class::test_x` node), read by the same `def` pattern `_resolve_node` uses (`prove_row.py:260`). A node absent there is recorded `absent` in `halves["origin-main"]` and counts as not passing. A node whose function is defined there and that pytest still cannot run (exit 4, such as a parametrize id `origin/main` lacks) stays exit 2, as today.
2. **A test under the repository's `tests/`.** A node whose file is tracked at `HEAD` relative to the repository root, outside `src/shared/packages/`, resolves there. It runs from the worktree's root in `pyforge-guild`, the environment CI's `scripts-lib-test` runs `tests/scripts` in. The report gains an `environment` field (additive). Its origin-main half follows rule 1.
3. **`--per-hunk`.** The whole-commit proof runs first and still decides its halves. Then each judged hunk of the fix commit is reverted alone in the scratch worktree, which is reset to `HEAD` between hunks. A judged hunk is a hunk of a `.py` file outside tests and planning files whose reversal changes the module's AST, docstrings of the module, its classes and its functions removed. The nodes are every test node named in backticks by the `fixed` lines of the rows that commit resolves (the rows whose `fixed` value the commit's own ledger diff adds, in any station's ledger), each resolved by rule 2 or the existing rule. The nodes run in order until one fails. A hunk is `pinned` (naming that node) or `unpinned` (every node passes). A `.py` hunk whose reversal leaves the AST equal is `inert`; a hunk of any other file is `not-judged`. Both are listed and never judged. A hunk that does not reverse-apply alone is exit 2. The JSON report adds `per_hunk`, `nodes` and `hunks` (`file`, `header`, `verdict`, `node`); no existing key changes. Exits under `--per-hunk`: 0 the row is proved and no hunk is unpinned; 1 a whole-commit half failed, or a hunk is unpinned (`failed_half: "hunk"`, the message naming the file and the `@@` header of the first one); 2 the row cannot be judged.

Commit the absent-node rule and the `tests/` rule with the closure of DW-steward-cursor-pilot-2026-11-30-1, and the per-hunk mode in its own commit, so that row's own `--per-hunk` proof judges only that fix. Its resolution line names a test node for each judged hunk. The node of its proof is a new test added to the existing `tests/unit/test_preflight_prove_row.py`, which this fix makes judgeable. The module docstring, `contract.md` (the flag, `absent`, the `tests/` rule) and the burn-down how-to follow. The how-to drops the advice to put each new test in a new module.

Ledger key: `157-1-prove-row-judges-a-new-test-in-an-existing-test-file-and-proves-each-hunk-of-a-fix`. Type / Effort / Deps: feature / L / — (Story 156.1, done). Flag: `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-186, amended 2026-11-30 (the absent node, the `tests/` node, `--per-hunk`; its run reads `--as-is`, as built); works with spec-pyforge-doctor:CAP-102 (the plain-git rule for a fix commit, unchanged); no AD moves.

## Boundaries & Constraints

**Always:**
- Work only in scratch worktrees; the session's checkout and index are never touched.
- Remove every scratch worktree and its admin entry on every exit, the per-hunk resets included.
- Keep the whole-commit proof and its exit codes unchanged when `--per-hunk` is not given.
- Write the tests first, in fixture repositories; record the red run in the Spec Change Log.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Reconcile the spec surface: memlog lines on `spec-pyforge-steward` and its co-governor `spec-pyforge-core` (steward's `src/`), and on `spec-pyforge-doctor` for the how-to, then a scoped stamp per Spec (AGENTS.md pre-PR checklist item 5).
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never read pytest exit 4 on the origin-main half as `absent`; only the static rule of item 1 makes a node absent.
- Never judge a hunk by its text alone: a hunk is judged by running the nodes.
- Never write a ledger row from the verb.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `prove-row` runs a node on `origin/main` whenever the node's file is there (`prove_row.py:350-353`), so a new test in an existing test file is exit 2 (pytest exit 4); it reverts all of a fix commit's hunks at once (`prove_row.py:326-341`), so a sub-fix no test pins passes; and it resolves a node only inside the station's package (`prove_row.py:242-255`)
**When** the origin-main half runs only for a node whose function the `origin/main` copy defines, and records `absent` otherwise; a node under the repository's `tests/` runs from the worktree root in `pyforge-guild`; and `--per-hunk` reverts each judged hunk alone and runs the nodes the commit's rows name
**Then** a fixture with a new test in an existing test file is proved (exit 0, origin-main `absent`); a fixture whose node exists on `origin/main` and passes there is still exit 1 (`origin-main`); a `tests/scripts` fixture node is judged in `pyforge-guild`; a fixture fix of two hunks, one pinned and one not, is exit 1 under `--per-hunk`, naming the unpinned hunk; a comment-only hunk reads `inert`; and a hunk that does not revert alone is exit 2
**And** DW-steward-cursor-pilot-2026-11-30-1 is resolved `fixed:` and proved by the verb itself; `contract.md` and the how-to name the flag and the rules; no exit leaves a worktree behind; steward's suites pass

- **AC1 — The fixture repositories reach every new case.** Expected: exit 0. Red first on the unchanged code: the new cases fail.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit -q -k prove_row
  ```

- **AC2 — The row proves itself, with a new test in an existing test file.** Expected: the first command exits 0; the second exits 0 (the report's `exit_code` is 0 and its origin-main half reads `absent`).

  ```bash
  pixi run -e pyforge-guild pyforge steward preflight prove-row DW-steward-cursor-pilot-2026-11-30-1 --station steward --json > "$HOME/.cache/pyforge-preflight-tmp/prove-157-1.json"
  python3 -c "import json,os,sys; r=json.load(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/prove-157-1.json'))); sys.exit(0 if r['exit_code']==0 and r['halves'].get('origin-main')=='absent' else 1)"
  ```

- **AC3 — Every judged hunk of that fix is pinned.** Expected: the first command exits 0; the second exits 0 (no hunk reads `unpinned`, at least one reads `pinned`).

  ```bash
  pixi run -e pyforge-guild pyforge steward preflight prove-row DW-steward-cursor-pilot-2026-11-30-1 --station steward --per-hunk --json > "$HOME/.cache/pyforge-preflight-tmp/prove-157-1-hunks.json"
  python3 -c "import json,os,sys; r=json.load(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/prove-157-1-hunks.json'))); v=[h['verdict'] for h in r['hunks']]; sys.exit(0 if r['exit_code']==0 and 'unpinned' not in v and 'pinned' in v else 1)"
  ```

- **AC4 — No scratch worktree is left.** Expected: exit 0 after AC1 to AC3.

  ```bash
  python3 -c "import subprocess,sys; o=subprocess.run(['git','worktree','list','--porcelain'],capture_output=True,text=True,check=True).stdout; sys.exit(1 if 'pyforge-preflight-' in o else 0)"
  ```

- **AC5 — The contract and the how-to name the flag.** Expected: each prints 1 or more.

  ```bash
  grep -c -- '--per-hunk' _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/contract.md
  grep -c -- '--per-hunk' docs/how-to/run-a-deferral-burn-down.md
  ```

- **AC6 — The closure carries its evidence and its fix stands.** Expected: exit 0 each.

  ```bash
  pixi run -e pyforge-guild deferred-work-check
  pixi run -e pyforge-guild hunk-survival-check
  ```

- **AC7 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC8 — Steward's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

- **AC9 — Lint, types and the docs pass.** Expected: exit 0 each.

  ```bash
  pixi run -e pyforge-guild lint-types
  pixi run -e pyforge-guild docs-currency-check
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-186 (amended 2026-11-30); FR-60 (← CAP-186) gains a dated clause; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry for Phase 3 of harness parity (the Cursor pilot's four steward gate gaps).
- Rows: closes DW-steward-cursor-pilot-2026-11-30-1; delivers the per-hunk half of DW-steward-cursor-pilot-2026-11-30-2, which Story 157.2 closes.
- Audit: warden `spec-38-1-the-cursor-pilot-s-four-warden-fixes.md` § Audit, finding S1 and the W1 and W2 test gaps.
- Rulings: D14 (the revert-test), D30 (one PR for Phase 3), D31 (mint all).
- Epic: Epic 157, minted with this story.
- Ledger key: `157-1-prove-row-judges-a-new-test-in-an-existing-test-file-and-proves-each-hunk-of-a-fix`.
- Landing: the Phase 3 branch, one PR (D30); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entry of that date, the Cursor pilot audit (warden Story 38.1 § Audit) and the operator's rulings D30 and D31. Status `draft` until the Fable review passes it, then `ready-for-dev`; nothing is implemented.
