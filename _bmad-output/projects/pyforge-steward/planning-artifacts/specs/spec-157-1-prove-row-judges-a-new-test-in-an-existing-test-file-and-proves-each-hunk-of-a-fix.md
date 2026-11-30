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

**Problem:** `prove-row` cannot judge a new test added to a test file that already exists on `origin/main`. Its origin-main half checks only that the node's file is there (`prove_row.py:350-353`), runs the node, and pytest exits 4 on a node it cannot find; `_verdict` reads exit 4 as "cannot be judged" (`prove_row.py:297-304`). The Cursor pilot hit it (warden `cursor-pilot-2026-11-30/run.jsonl`, `prove-row DW-6-8-5` exit 2) and moved every test to a new module to get around it (DW-steward-cursor-pilot-2026-11-30-1). The verb has more gaps the audit found or this epic needs.
- It reverts all of a commit's hunks at once (`prove_row.py:326-341`), so a sub-fix no test pins passes (the pilot's W1 and W2; DW-steward-cursor-pilot-2026-11-30-2, its second half).
- Its without-fix half counts any pytest exit 1 or 2 as `fails` (`prove_row.py:300`), so a test that only errors because the fix's new name is gone (an `AttributeError`, an import that cannot be collected) reads as proof (the same row, its third half).
- It reverts the fix in a worktree of `HEAD` (`prove_row.py:326-336`, `git apply -R`), so a later commit that rewrites the fix's context stops the revert, exit 2. Inside this PR, Stories 157.3 and 157.4 rewrite the same `AGENTS.md`, roster and `MATCHERS` context, which `_is_planning` (`prove_row.py:108-113`) does not cover, so DW-steward-cursor-pilot-2026-11-30-3's proof would fail and the blocking lane of Story 157.2 would red the PR (planning review of 2026-11-30, finding B2).
- It resolves a node only inside the station's package (`prove_row.py:242-255`) and runs it from there (`prove_row.py:283-285`), so a row whose test lives under the repository's `tests/scripts/` (the session hook's and the receipt check's tests, Stories 157.3 and 157.4) is exit 2.

**Approach:** Five changes to `prove_row.py`, tests first, each shown red on the unchanged code.
1. **The absent node.** The origin-main half runs only when the node exists on `origin/main`: its file is there, and that copy defines the node's test function (and its class, for a `Class::test_x` node), read by the same `def` pattern `_resolve_node` uses (`prove_row.py:260`). A node absent there is recorded `absent` in `halves["origin-main"]` and counts as not passing. A node whose function is defined there and that pytest still cannot run (exit 4, such as a parametrize id `origin/main` lacks) stays exit 2, as today.
2. **A test under the repository's `tests/`.** A node whose file is tracked at the fix commit relative to the repository root, outside `src/shared/packages/`, resolves there. It runs from the worktree's root in `pyforge-guild`. The report gains an `environment` field (additive). Its origin-main half follows rule 1.
3. **The fix commit's own tree (finding B2).** The scratch worktree checks out the row's fix commit (the commit `_fix_commit` finds, `prove_row.py:214-233`), never `HEAD`. The without-fix and with-fix halves, and every per-hunk run, revert that commit's own hunks there and run the node there, so a later commit that rewrites the fix's context never stops the revert. Whether the fix still stands at `HEAD` is doctor's `hunk-survival` (spec-pyforge-doctor:CAP-102), not this verb's.
4. **A failure is a failure of the node (finding B4).** The without-fix half and each per-hunk run read the node's result from pytest's `--junitxml` report, not its exit code. The run `fails` only when the node ran and failed: an assertion, or an exception the code under test raised. It is `unjudged` when the run errored at collection, or when the node failed only by an `AttributeError`, an `ImportError` (with `ModuleNotFoundError`) or a `NameError`: those say a name is gone, not that behaviour changed. An unjudged without-fix half makes the row exit 2 (cannot be judged); the message names the error and says to reach the code through an entry point that exists without the fix. The with-fix half still must pass, and the origin-main half still must not pass, by exit code as today.
5. **`--per-hunk`.** The whole-commit proof runs first and still decides its halves. Then each judged hunk of the fix commit is reverted alone in the scratch worktree, which is reset to the fix commit between hunks. A judged hunk is a hunk of a `.py` file outside tests and planning files whose reversal changes the module's AST, docstrings of the module, its classes and its functions removed. This narrows ruling D35's "a hunk no test pins"; the operator accepted it as a planner's deviation (ruling D41 of 2026-11-30). The nodes are every test node named in backticks by the `fixed` lines of the rows that commit resolves (the rows whose `fixed` value the commit's own ledger diff adds, in any station's ledger), each resolved by rule 2 or the existing rule. The nodes run in order until one fails (rule 4).
   - A hunk is `pinned` (naming that node) when a node fails by rule 4, or `unpinned` when every node passes. Only `unpinned` reds the lane (D35), so an ordinary hunk no test pins still blocks.
   - **A hunk that defines a new name.** A node reaches new code through an entry point that exists without the fix: the CLI, a subprocess, or a public function the fix changes. Reverting a hunk that defines a name the code reaches that way makes the node fail by an assertion (an exit code, an output), so the hunk is `pinned`. A hunk whose reversal makes every node fail only by a missing name (a collection error, an `AttributeError`, an `ImportError` or a `NameError`), and none by assertion, is `not-judged` (`why: "name-error"`). It is never `pinned` and never `unpinned`, so it neither proves the fix nor reds the lane.
   - A `.py` hunk whose reversal leaves the AST equal is `inert`.
   - A hunk of any other file is `not-judged` (`why: "not-python"`). Each `not-judged` hunk, of either kind, is listed by path in the report and on stderr, and counted (`not_judged`), so Story 157.2's lane and receipt carry the count (D41).
   - `inert` and `not-judged` hunks are never judged. A hunk that does not reverse-apply alone is exit 2.

   The JSON report adds `per_hunk`, `nodes`, `hunks` (`file`, `header`, `verdict`, `node`, `why`) and `not_judged`; no existing key changes. Exits under `--per-hunk`: 0 the row is proved and no hunk is unpinned; 1 a whole-commit half failed, or a hunk is unpinned (`failed_half: "hunk"`, the message naming the file and the `@@` header of the first one); 2 the row cannot be judged.

**Two commits (finding C5).** Commit A carries rules 1 and 2 with the closure of DW-steward-cursor-pilot-2026-11-30-1. Its resolution line names a test node for each judged hunk. The node of its proof is a new test function added to the existing `tests/unit/test_preflight_prove_row.py`, which this fix makes judgeable. Rules 3 to 5 are never committed alone. A commit that resolves no row lets `_fix_commit` take Story 157.2's commit as row -2's fix, and the per-hunk code would escape its own proof. So they land in Story 157.2's commit, the one that resolves DW-steward-cursor-pilot-2026-11-30-2, whose summary names all three halves (the lane, the whole-commit revert, the exit 1 or 2 count); that row's proof reverts them. This Story reads `done` when that commit lands. The module docstring, `contract.md` (the flag, `absent`, the `tests/` rule, the fix commit's tree, `unjudged`, `not-judged`) and the burn-down how-to follow. The how-to gains two lines: a new test may go in an existing test file, and a test must reach new code through an entry point that exists without the fix (the CLI, a subprocess, a public function the fix changes), so its without-fix run fails by an assertion rather than erroring on a missing name.

Ledger key: `157-1-prove-row-judges-a-new-test-in-an-existing-test-file-and-proves-each-hunk-of-a-fix`. Type / Effort / Deps: feature / L / — (Story 156.1, done). Flag: `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-186, amended 2026-11-30 (the absent node, the `tests/` node, `--per-hunk`; its run reads `--as-is`, as built), and amended again that day on the planning review (rulings D41 and D42: the fix commit's own tree, a failure of the node, the `not-judged` listing); works with spec-pyforge-doctor:CAP-102 (the plain-git rule for a fix commit, unchanged; `hunk-survival` judges the fix at `HEAD`); no AD moves.

## Boundaries & Constraints

**Always:**
- Work only in scratch worktrees; the session's checkout and index are never touched.
- Remove every scratch worktree and its admin entry on every exit, the per-hunk resets included.
- Keep the whole-commit proof and its exit codes unchanged when `--per-hunk` is not given.
- Write the tests first, in fixture repositories; record the red run in the Spec Change Log.
- Name each row's proof node as a new test function, never a new case of an existing parametrized list: a new parametrize id is a node `origin/main` lacks while its function is defined there, so rule 1 leaves it exit 2 (review finding C7).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Reconcile the spec surface: memlog lines on `spec-pyforge-steward` and its co-governor `spec-pyforge-core` (steward's `src/`), and on `spec-pyforge-doctor` for the how-to, then a scoped stamp per Spec (AGENTS.md pre-PR checklist item 5).
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never read pytest exit 4 on the origin-main half as `absent`; only the static rule of item 1 makes a node absent.
- Never count a collection error, an `AttributeError`, an `ImportError` or a `NameError` as the node failing without its fix.
- Never revert a fix at `HEAD`; a row is judged at its own fix commit.
- Never judge a hunk by its text alone: a hunk is judged by running the nodes.
- Never commit rules 3 to 5 apart from the commit that resolves DW-steward-cursor-pilot-2026-11-30-2 (finding C5).
- Never write a ledger row from the verb.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `prove-row` runs a node on `origin/main` whenever the node's file is there (`prove_row.py:350-353`), so a new test in an existing test file is exit 2 (pytest exit 4); it reverts all of a fix commit's hunks at once (`prove_row.py:326-341`), so a sub-fix no test pins passes; it counts any pytest exit 1 or 2 as a failure without the fix (`prove_row.py:300`); it reverts the fix at `HEAD` (`prove_row.py:326-336`), so a later commit that rewrites the fix's context stops the proof; and it resolves a node only inside the station's package (`prove_row.py:242-255`)
**When** the origin-main half runs only for a node whose function the `origin/main` copy defines, and records `absent` otherwise; a node under the repository's `tests/` runs from the worktree root in `pyforge-guild`; each row is judged in a worktree of its own fix commit; a run fails only when the node fails, read from its JUnit XML; and `--per-hunk` reverts each judged hunk alone and runs the nodes the commit's rows name
**Then** a fixture with a new test in an existing test file is proved (exit 0, origin-main `absent`); a fixture whose node exists on `origin/main` and passes there is still exit 1 (`origin-main`); a `tests/scripts` fixture node is judged in `pyforge-guild`; a fixture whose later commit rewrites the fix hunk's context still proves; a fixture whose node, without its fix, fails only by an `AttributeError` on the fix's new name is exit 2, not proved; a fixture fix of two hunks, one pinned and one not, is exit 1 under `--per-hunk`, naming the unpinned hunk; a hunk defining a new name that a node reaches through the CLI reads `pinned`, and one whose reversal leaves only an `ImportError` reads `not-judged` (`name-error`) and leaves the exit at 0; a comment-only hunk reads `inert`; a hunk of a non-`.py` file reads `not-judged` and is listed by path and counted; and a hunk that does not revert alone is exit 2
**And** DW-steward-cursor-pilot-2026-11-30-1 is resolved `fixed:` and proved by the verb itself, hunk by hunk; rules 3 to 5 land in the commit that resolves DW-steward-cursor-pilot-2026-11-30-2; `contract.md` and the how-to name the flag and the rules; no exit leaves a worktree behind; steward's suites pass

- **AC0 — Before AC1, record the scratch worktrees other sessions hold.** Expected: exit 0. AC4 compares against this list, since `git worktree list` sees every session's worktrees.

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp"
  python3 -c "import os,subprocess; o=subprocess.run(['git','worktree','list','--porcelain'],capture_output=True,text=True,check=True).stdout; open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/worktrees-before-157-1.txt'),'w').write('\n'.join(l for l in o.splitlines() if l.startswith('worktree ') and 'pyforge-preflight-' in l))"
  ```

- **AC1 — The fixture repositories reach every new case.** Expected: exit 0. Red first on the unchanged code: the new cases fail, and the Spec Change Log names each red test.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py -q -rs
  ```

- **AC2 — The row proves itself, with a new test in an existing test file.** Run once commit A is made and rules 3 to 5 are in the working tree. Expected: the first command exits 0; the second exits 0 (the report's `exit_code` is 0 and its origin-main half reads `absent`).

  ```bash
  pixi run -e pyforge-guild pyforge steward preflight prove-row DW-steward-cursor-pilot-2026-11-30-1 --station steward --json > "$HOME/.cache/pyforge-preflight-tmp/prove-157-1.json"
  python3 -c "import json,os,sys; r=json.load(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/prove-157-1.json'))); sys.exit(0 if r['exit_code']==0 and r['halves'].get('origin-main')=='absent' else 1)"
  ```

- **AC3 — Every judged hunk of that fix is pinned.** Expected: the first command exits 0; the second exits 0 (no hunk reads `unpinned`, at least one reads `pinned`, and every `not-judged` hunk is counted).

  ```bash
  pixi run -e pyforge-guild pyforge steward preflight prove-row DW-steward-cursor-pilot-2026-11-30-1 --station steward --per-hunk --json > "$HOME/.cache/pyforge-preflight-tmp/prove-157-1-hunks.json"
  python3 -c "import json,os,sys; r=json.load(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/prove-157-1-hunks.json'))); v=[h['verdict'] for h in r['hunks']]; sys.exit(0 if r['exit_code']==0 and 'unpinned' not in v and 'pinned' in v and r['not_judged']==v.count('not-judged') else 1)"
  ```

- **AC4 — No scratch worktree is left.** Expected: exit 0 after AC1 to AC3: no `pyforge-preflight-` worktree that AC0 did not record.

  ```bash
  python3 -c "import os,subprocess,sys; before=set(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/worktrees-before-157-1.txt')).read().split('\n')); o=subprocess.run(['git','worktree','list','--porcelain'],capture_output=True,text=True,check=True).stdout; now={l for l in o.splitlines() if l.startswith('worktree ') and 'pyforge-preflight-' in l}; sys.exit(1 if now-before else 0)"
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

- Capabilities: spec-pyforge-steward CAP-186 (amended 2026-11-30, and again that day on the planning review); FR-60 (← CAP-186) gains a dated clause; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry for Phase 3 of harness parity (the Cursor pilot's four steward gate gaps).
- Rows: closes DW-steward-cursor-pilot-2026-11-30-1; delivers the per-hunk and failure-reading halves of DW-steward-cursor-pilot-2026-11-30-2, which land in Story 157.2's commit that closes it.
- Audit: warden `spec-38-1-the-cursor-pilot-s-four-warden-fixes.md` § Audit, finding S1 and the W1 and W2 test gaps; the Phase 3 planning review of `5018d3cb6f`, findings B2, B4, C5 and C7.
- Rulings: D14 (the revert-test), D30 (one PR for Phase 3, as amended by D37), D31 (mint all), D41 (`--per-hunk` judges `.py` hunks with an AST change only, a planner's deviation from D35, each other hunk listed and counted), D42 (CAP-186's render).
- Epic: Epic 157, minted with this story.
- Ledger key: `157-1-prove-row-judges-a-new-test-in-an-existing-test-file-and-proves-each-hunk-of-a-fix`.
- Landing: the Phase 3 branch, one PR (D30, as amended by D37); one writer at a time. Commit A closes row -1; rules 3 to 5 ride Story 157.2's commit that closes row -2 (finding C5).
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entry of that date, the Cursor pilot audit (warden Story 38.1 § Audit) and the operator's rulings D30 and D31. Status `draft` until the Fable review passes it, then `ready-for-dev`; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. A row is judged at its own fix commit (B2); a run fails only when the node fails, by its JUnit XML, never on a name that is gone (B4); `--per-hunk` judges `.py` hunks with an AST change only, and lists and counts every other hunk (D41); rules 3 to 5 land with row -2's resolution (C5); each proof node is a new test function (C7); A hunk that defines a new name is `pinned` when a node reaching it through an entry point fails by assertion, and `not-judged` (listed, counted, never red) when every node fails only on the missing name; only an `unpinned` hunk reds the lane. AC1 names its module, AC0 and AC4 compare worktree lists, and the ACs create the scratch directory. The how-to gains the new-test and entry-point lines; it never said "a new module". Still `draft`.
