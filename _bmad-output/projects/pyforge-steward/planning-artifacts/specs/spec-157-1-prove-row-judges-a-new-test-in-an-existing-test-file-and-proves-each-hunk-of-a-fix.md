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
3. **The fix commit's own tree (finding B2; re-review M12).** The scratch worktree checks out the row's fix commit (the commit `_fix_commit` finds, `prove_row.py:214-233`), never `HEAD`. The without-fix and with-fix halves, and every per-hunk run, revert that commit's own hunks there and run the node there, so a later commit that rewrites the fix's context never stops the revert. The node is resolved in that tree (rule 2, or the existing in-package rule, read at the fix commit). It must also exist at `HEAD`: its file is tracked there and defines its test function (and its class), read by the same `def` pattern as rule 1. A node `HEAD` no longer has makes the row exit 2, naming it, since a proof whose test is gone proves nothing that stands. Whether the fix itself still stands at `HEAD` is doctor's `hunk-survival` (spec-pyforge-doctor:CAP-102), not this verb's.
4. **A failure is a failure of the node (finding B4; re-review M8).** The without-fix half and each per-hunk run read the node's result from pytest's `--junitxml` report, not its exit code.
   - **The parse.** The node's `<testcase>` with no `<failure>` or `<error>` child passed. A `<failure>` child, or an `<error>` child (setup or teardown), is a failure. A collection error is pytest's `<testcase>` for the module carrying an `<error>` with no `<testcase>` for the node. Each element yields one **exception line**:
     - for a `<failure>` or a setup or teardown `<error>`, the first line of its `message` attribute (a JUnit `<failure>` carries a message, not a type);
     - for a collection error, the last line of the element's text that begins with `E   `, that prefix stripped, and never the `message`: pytest always writes `message="collection failure"` for one (`_pytest/junitxml.py:207-210`), so a message-first rule would never read the import that failed (third look at `61b3b08a40`, finding T1).
   - **The one unjudged case.** A failure or a collection error is `unjudged` only when its exception line is a missing name that the reverted hunks remove. The line must **begin** with the exception class, `NameError: ` (`name 'X' is not defined`), `AttributeError: ` (`has no attribute 'X'`), `ImportError: ` (`cannot import name 'X'`) or `ModuleNotFoundError: ` (`No module named 'M'`), or carry one of them straight after a node's crash prefix, `AssertionError: crash: ` (below). A class named later in the line never counts, so an assertion whose text quotes a `NameError` from stderr still fails (T1). Its `X` must be a top-level definition, method or assigned name the reversal deletes (a name the fixed module's AST defines and the reverted one does not), or its `M` a module the reversal deletes. A file's module name is its path below its package's `src/` directory (`src/shared/packages/pyforge-steward/src/pyforge/steward/prove_row.py` is `pyforge.steward.prove_row`), or below the repository root for a file outside the packages (`scripts/preflight_receipt_check.py` is `scripts.preflight_receipt_check`), with `/` read as `.`, `.py` dropped and `__init__.py` naming its package; `M` matches that name or a package the reversal deletes whole (third look, Lows). For the whole-commit half, the reverted hunks are the commit's judged files; for a per-hunk run, that one hunk.
   - **A crash goes through the same rule (operator ruling D49 of 2026-11-30).** A node that crashes through its entry point is never read as failing by itself: steward's `main` prints the traceback and returns 70 (`cli.py:2088-2092`), and a subprocess child (doctor's sources, the session hook, `scripts/preflight_receipt_check.py`) exits with a traceback on stderr, or, for a doctor source, reports a `degrade_on_exception` WARN. So each node first asserts that its entry point did not crash, with the fixed message `crash: <the traceback's last line>` (`crash: ImportError: cannot import name 'prove_rows' ...`), and only then asserts the behaviour. Rule 4 reads that message's exception line like any other: a crash on a missing name the reversal removes is `unjudged`, and D45 then decides the hunk (rule 5); a crash on anything else fails the run, so a fix whose bug is itself a crash is still proved.
   - **Everything else fails.** Every other failure or error `fails` the run, an assertion or any exception the code under test raised, an `AttributeError` that is the bug's own symptom included (a name the reversal puts back or never touched). Judging by exception class alone would make a real fix whose bug shows as an `AttributeError` unjudgeable (M8).
   - An unjudged without-fix half makes the row exit 2 (cannot be judged); the message names the missing name and says to reach the code through an entry point that exists without the fix. The with-fix half still must pass, and the origin-main half still must not pass, by exit code as today.
5. **`--per-hunk`.** The whole-commit proof runs first and still decides its halves. Then each judged hunk of the fix commit is reverted alone in the scratch worktree, which is reset to the fix commit between hunks. A judged hunk is a hunk of a `.py` file outside tests and planning files whose reversal changes the module's AST, docstrings of the module, its classes and its functions removed. This narrows ruling D35's "a hunk no test pins"; the operator accepted it as a planner's deviation (ruling D41 of 2026-11-30). The nodes are the test nodes the row's own `fixed` line names in backticks, each resolved at the fix commit by rule 2 or the existing rule (re-review M13: a node another row names, even one resolved in the same commit, never pins this row's hunk). Every node runs against every judged hunk, and each run reads `fails`, `passes` or `unjudged` by rule 4, the missing name read against that hunk alone.
   - **`pinned`.** A hunk is `pinned` (naming the first node that fails) when any node fails.
   - **`not-judged` (`name-error`), and only then (operator ruling D45 of 2026-11-30).** A hunk is `not-judged` (`why: "name-error"`) only when its AST change purely adds top-level definitions and every node is unjudged on a missing name that is one of them. A **top-level definition** is a module-level `def`, `async def` or `class` statement, or a module-level assignment (plain or annotated) whose every target is a plain name the reverted module does not bind; an import is not one (third look, Lows). So the reversal of a pure-add hunk removes whole such statements and changes nothing else, and a hunk that adds a constant reads like one that adds a function. It is never `pinned` and never `unpinned`, so it neither proves the fix nor reds the lane.
   - **`used_by`, and a covered `name-error` hunk (the third look's Medium on D45's ACs, with D49).** Since a crash on a missing name is unjudged (rule 4), a definition that another hunk or another file uses reads `name-error` whenever it is reverted alone: the use is what a node can pin. So a `name-error` hunk's report entry names `used_by`, the other judged hunks of the fix commit (`file` and `header`) whose added lines, read in the fixed tree's AST, reference one of the names it adds (a `Name`, an attribute name or an imported name). It is **covered** when a hunk of its `used_by` is `pinned`, or is itself a covered `name-error` hunk. A `name-error` hunk no hunk uses, one whose name only a test imports, is never covered.
   - **`unpinned`, every other case.** Every other hunk is `unpinned`, and an `unpinned` hunk reds the lane (D35): every node passes; or one node passes while another is unjudged (the mixed case); or a node is unjudged on a hunk that does more than add top-level definitions, such as a hunk that adds a name and also changes existing behaviour, which a test module importing that name at load, or an entry point crashing on it, would otherwise hide (re-review R2; T2, ruling D49).
   - **So a node reaches new code through an entry point that exists without the fix, asserts first that it did not crash, and fails by an assertion when the hunk is reverted.** For steward, that is `main([...])` (a crash is its exit 70 with the traceback on stderr, rule 4), or a subprocess. Doctor's row nodes run as subprocesses (`python -m pyforge.doctor.sources …`, D45) and assert first that the child did not crash (D49): a child that exits 1 with a traceback, or reports a `degrade_on_exception` WARN, is a crash, with the message `crash: <exception line>`, so rule 4 reads its missing name like any other.
   - **A new name sits in the hunk that uses it, wherever its file allows (the third look's Medium).** A definition placed beside the code that first calls it, in the same hunk, is reverted with its use, so no name goes missing and the node fails by assertion: the hunk reads `pinned`. A name another file uses (`prove_rows`, which `cli.py` calls) or a table names (a matcher `MATCHERS` lists) cannot share its use's hunk; it reads `name-error`, and its `used_by` names the hunk that must read `pinned`.
   - **Or the new names land first, in a preparatory commit (one example of the D45/D49 path).** Doctor's Epic 78 Stories add their new names in a commit of their own before each fix commit, a commit that adds names only and resolves no row, so each fix commit's hunks only use them, read `pinned`, and need no covered `name-error` hunk. A preparatory commit that changes behaviour would be judged by no row, so it adds definitions and nothing else. Steward's Epic 157 does not take this path for rules 3 to 5, which never leave row -2's commit (finding C5); its Stories rely on `used_by`.
   - A `.py` hunk whose reversal leaves the AST equal is `inert`.
   - A hunk of any other file is `not-judged` (`why: "not-python"`).
   - **Listed and counted (D41).** Each `inert` and `not-judged` hunk is listed by path, with its `why`, in the report and on stderr, as CAP-186 says of both. `not-judged` hunks are counted (`not_judged`), so Story 157.2's lane and receipt carry the count.
   - `inert` and `not-judged` hunks are never judged. A hunk that does not reverse-apply alone is exit 2.

   The JSON report adds `per_hunk`, `nodes`, `hunks` (`file`, `header`, `verdict`, `node`, `why`, `used_by` (a list of `{file, header}`, empty unless `name-error`), and `results`, a list of `{node, result, missing}`: each node's `fails`, `passes` or `unjudged`, `missing` the missing name when `unjudged`, else null) and `not_judged`; no existing key changes. Exits under `--per-hunk`: 0 the row is proved and no hunk is unpinned; 1 a whole-commit half failed, or a hunk is unpinned (`failed_half: "hunk"`, the message naming the file and the `@@` header of the first one); 2 the row cannot be judged.

**Two commits (finding C5).** Commit A carries rules 1 and 2 with the closure of DW-steward-cursor-pilot-2026-11-30-1. Its resolution line names a test node for each judged hunk. The node of its proof is a new test function added to the existing `tests/unit/test_preflight_prove_row.py`, which this fix makes judgeable; it reaches the change through `main(["preflight", "prove-row", ...])`, asserting first that `main` did not crash (D49), so every judged hunk of commit A reads `pinned`, or `name-error` and covered (D45). Rules 3 to 5 are never committed alone. A commit that resolves no row lets `_fix_commit` take Story 157.2's commit as row -2's fix, and the per-hunk code would escape its own proof. So they land in Story 157.2's commit, the one that resolves DW-steward-cursor-pilot-2026-11-30-2, whose summary names all three halves (the lane, the whole-commit revert, the exit 1 or 2 count); that row's proof reverts them. This Story reads `done` when that commit lands. The module docstring, `contract.md` (the flag, `absent`, the `tests/` rule, the fix commit's tree and the node at `HEAD`, `unjudged` and its missing-name rule with the exception line it reads, the crash prefix, `pinned`, `unpinned`, `inert`, `not-judged`, `name-error`, `used_by` and covered) and the burn-down how-to follow. The how-to gains these lines:
- a new test may go in an existing test file;
- a test reaches new code through an entry point that exists without the fix (steward's `main([...])`, or a subprocess), so its without-fix run fails by an assertion rather than erroring on a missing name;
- each node first asserts that its entry point did not crash, with the message `crash: <the traceback's last line>` (D49): a crash on a name the reversal removes is unjudged, never proof;
- a new name goes in the hunk that uses it wherever its file allows; a name another file or a table uses reads `name-error`, and its `used_by` hunk must read `pinned`;
- the new-module consequence (R2): a fix that adds a module, or a name the entry point imports at load, is reached by a subprocess node. An in-process node then only errors on the missing name, which never proves the fix: the hunk reads `name-error` only when it does nothing but add top-level definitions, and `unpinned`, which blocks, otherwise;
- a node proves only its own row's hunks (M13), so a commit that resolves two rows names, in each row, a node for each judged hunk; one row per fix commit is simplest;
- a source-reading meta-test (one that reads a file's text instead of running its code) pins any hunk of the file it reads, so it never serves as a row's proof node (M13).

Ledger key: `157-1-prove-row-judges-a-new-test-in-an-existing-test-file-and-proves-each-hunk-of-a-fix`. Type / Effort / Deps: feature / L / — at Story level (Story 156.1, done). Commit order, not a Story dependency (third look, Lows: `Deps: —` hid a cycle): doctor 78.1's fix commit, then this Story's commit A, then Story 157.2's commit; doctor Story 78.1 reads `done` only after 157.2's commit, since its AC9 runs `prove-row --per-hunk` (re-review M18). The two Stories interleave by commit and never wait on each other as a whole. Flag: `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-186, amended 2026-11-30 (the absent node, the `tests/` node, `--per-hunk`; its run reads `--as-is`, as built), amended again that day on the planning review (rulings D41 and D42: the fix commit's own tree, a failure of the node, the `not-judged` listing), and again on the re-review of `ee376d331d` (rulings D45 to D47: `name-error` only for a hunk that purely adds top-level definitions, the mixed case `unpinned`; unjudged only on a missing name the reversal removes; the node resolved at the fix commit and required at `HEAD`; a row's own nodes only; `inert` hunks listed; each clause of 2026-11-30 marked unbuilt until its Story lands, D46), and again on the third look at `61b3b08a40` (rulings D49 and D53: a collection error's exception line read from its last `E   ` line and anchored on the class; a crash goes through rule 4; a top-level definition includes a new module-level name's assignment; a file's module name; `used_by` and a covered `name-error` hunk; the receipt-count clause tagged 157.3 and doctor's subprocess nodes tagged); works with spec-pyforge-doctor:CAP-102 (the plain-git rule for a fix commit, unchanged; `hunk-survival` judges the fix at `HEAD`); no AD moves.

## Boundaries & Constraints

**Always:**
- Work only in scratch worktrees; the session's checkout and index are never touched.
- Remove every scratch worktree and its admin entry on every exit, the per-hunk resets included.
- Keep the whole-commit proof and its exit codes unchanged when `--per-hunk` is not given.
- Write the tests first, in fixture repositories; record the red run in the Spec Change Log.
- Name each row's proof node as a new test function, never a new case of an existing parametrized list: a new parametrize id is a node `origin/main` lacks while its function is defined there, so rule 1 leaves it exit 2 (review finding C7).
- Reach the change from each proof node through `main([...])` or a subprocess, asserting first that the entry point did not crash (`crash: <the traceback's last line>`, D49), and put each new name in the hunk that uses it wherever its file allows, so every judged hunk of this Story's own fixes reads `pinned`, or `name-error` and covered (ruling D45).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe, and every skip from the JUnit report, never by eye (review finding B13).
- Reconcile the spec surface: memlog lines on `spec-pyforge-steward` and its co-governor `spec-pyforge-core` (steward's `src/`), and on `spec-pyforge-doctor` for the how-to, then a scoped stamp per Spec (AGENTS.md pre-PR checklist item 5).
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never read pytest exit 4 on the origin-main half as `absent`; only the static rule of item 1 makes a node absent.
- Never count a missing name the reversal removes as the node failing without its fix, and never count any other failure as unjudged: an exception class alone decides nothing (re-review M8).
- Never read a collection error's exception from its `message`, which pytest always writes as `collection failure`, and never match an exception class that is not at the start of the line or straight after the crash prefix (T1).
- Never read a crash as the node failing by itself: its exception line goes through rule 4 (D49).
- Never read a hunk as `not-judged` (`name-error`) unless its reversal removes only whole top-level definitions and every node is unjudged on one of their names (D45); every other such hunk is `unpinned`.
- Never let a node another row names pin a hunk (M13), and never name a source-reading meta-test as a row's proof node.
- Never revert a fix at `HEAD`; a row is judged at its own fix commit, and its node must also exist at `HEAD`.
- Never judge a hunk by its text alone: a hunk is judged by running the nodes.
- Never commit rules 3 to 5 apart from the commit that resolves DW-steward-cursor-pilot-2026-11-30-2 (finding C5).
- Never write a ledger row from the verb.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `prove-row` runs a node on `origin/main` whenever the node's file is there (`prove_row.py:350-353`), so a new test in an existing test file is exit 2 (pytest exit 4); it reverts all of a fix commit's hunks at once (`prove_row.py:326-341`), so a sub-fix no test pins passes; it counts any pytest exit 1 or 2 as a failure without the fix (`prove_row.py:300`); it reverts the fix at `HEAD` (`prove_row.py:326-336`), so a later commit that rewrites the fix's context stops the proof; and it resolves a node only inside the station's package (`prove_row.py:242-255`)
**When** the origin-main half runs only for a node whose function the `origin/main` copy defines, and records `absent` otherwise; a node under the repository's `tests/` runs from the worktree root in `pyforge-guild`; each row is judged in a worktree of its own fix commit, its node resolved there and required at `HEAD`; a run fails when the node fails, read from its JUnit XML, and is unjudged only on a missing name the reversal removes, read from an exception line anchored on its class (a collection error's from its last `E   ` line), a crash read through the same rule (D49); and `--per-hunk` reverts each judged hunk alone, runs the nodes the row's own `fixed` line names, and names each `name-error` hunk's `used_by`
**Then** a fixture with a new test in an existing test file is proved (exit 0, origin-main `absent`); a fixture whose node exists on `origin/main` and passes there is still exit 1 (`origin-main`); a `tests/scripts` fixture node is judged in `pyforge-guild`; a fixture whose later commit rewrites the fix hunk's context still proves; a fixture whose node `HEAD` no longer has is exit 2; a fixture whose node, without its fix, fails only by an `AttributeError` on a name the reversal removes is exit 2, not proved, while one whose `AttributeError` names a name the reversal does not remove is proved; a fixture whose test module imports, at load, a name the reversal removes (a collection error, pytest exit 2) is exit 2, its missing name read from the last `E   ` line (T1); a fixture whose assertion message quotes `NameError: name 'X' is not defined` after other text, `X` a name the reversal removes, is proved (T1); a fixture whose node crashes through `main([...])` on a missing name the reversal removes is exit 2, while one that crashes on a `TypeError` is proved (D49); a fixture fix of two hunks, one pinned and one not, is exit 1 under `--per-hunk`, naming the unpinned hunk; a hunk that purely adds a function another hunk calls, every node crashing through the CLI on its name, reads `name-error` with the calling hunk in its `used_by`, and the calling hunk reads `pinned` (D49); a hunk that purely adds a top-level function, every node erroring on its name, reads `not-judged` (`name-error`) and leaves the exit at 0, and so does a hunk that purely adds a module-level constant; a hunk that adds a name and changes another line, its nodes erroring or crashing only on the name, reads `unpinned`, exit 1, and so does a pure-add hunk with one node passing and another erroring on its name (the mixed case); a node of another row resolved in the same commit never pins a hunk of this row; a comment-only hunk reads `inert` and is listed by path; a hunk of a non-`.py` file reads `not-judged` and is listed by path and counted; and a hunk that does not revert alone is exit 2
**And** DW-steward-cursor-pilot-2026-11-30-1 is resolved `fixed:` and proved by the verb itself, hunk by hunk, with a hunk `pinned`, none `unpinned`, and every `name-error` hunk on its source files covered (its `used_by` reaching a `pinned` hunk); rules 3 to 5 land in the commit that resolves DW-steward-cursor-pilot-2026-11-30-2; `contract.md` and the how-to name the flag and the rules; no exit leaves a worktree behind; steward's suites pass

- **AC0 — Before AC1, record the scratch worktrees other sessions hold.** Expected: exit 0. AC4 compares against this list, since `git worktree list` sees every session's worktrees.

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp"
  python3 -c "import os,subprocess; o=subprocess.run(['git','worktree','list','--porcelain'],capture_output=True,text=True,check=True).stdout; open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/worktrees-before-157-1.txt'),'w').write('\n'.join(l for l in o.splitlines() if l.startswith('worktree ') and 'pyforge-preflight-' in l))"
  ```

- **AC1 — The fixture repositories reach every new case, and none is skipped.** Expected: exit 0 from each command; the second reads the JUnit report and exits 1 on any skipped test (review finding B13). Red first on the unchanged code: the new cases fail, and the Spec Change Log names each red test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-157-1-ac1.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC2 — The row proves itself, with a new test in an existing test file.** Run once commit A is made and rules 3 to 5 are in the working tree. Expected: the first command exits 0; the second exits 0 (the report's `exit_code` is 0 and its origin-main half reads `absent`).

  ```bash
  pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-steward-cursor-pilot-2026-11-30-1 --station steward --json > "$HOME/.cache/pyforge-preflight-tmp/prove-157-1.json"
  python3 -c "import json,os,sys; r=json.load(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/prove-157-1.json'))); sys.exit(0 if r['exit_code']==0 and r['halves'].get('origin-main')=='absent' else 1)"
  ```

- **AC3 — Every judged hunk of that fix is pinned, and none of its source hunks hides as `name-error` (ruling D45 as amended by D55).** Expected: the first command exits 0; the second exits 0: `pinned` is present, `unpinned` is absent, every `name-error` hunk of `prove_row.py` or `cli.py` is covered (a hunk of its `used_by` reads `pinned`, or is itself a covered `name-error` hunk), and every `not-judged` hunk is counted.

  ```bash
  pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-steward-cursor-pilot-2026-11-30-1 --station steward --per-hunk --json > "$HOME/.cache/pyforge-preflight-tmp/prove-157-1-hunks.json"
  python3 -c "import json,os,sys; r=json.load(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/prove-157-1-hunks.json'))); h=r['hunks']; v=[x['verdict'] for x in h]; key=lambda x:(x['file'],x['header']); by={key(x):x for x in h}; cov=lambda x,seen=(): any(by.get(key(u),{}).get('verdict')=='pinned' or (by.get(key(u),{}).get('why')=='name-error' and key(u) not in seen and cov(by[key(u)],seen+(key(x),))) for u in x.get('used_by',[])); src=('src/pyforge/steward/prove_row.py','src/pyforge/steward/cli.py'); ne=[x['file'] for x in h if x.get('why')=='name-error' and x['file'].endswith(src) and not cov(x)]; print('uncovered name-error:',ne); sys.exit(0 if r['exit_code']==0 and 'pinned' in v and 'unpinned' not in v and not ne and r['not_judged']==v.count('not-judged') else 1)"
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

- Capabilities: spec-pyforge-steward CAP-186 (amended 2026-11-30, and again that day on the planning review, its re-review and its third look); FR-60 (← CAP-186) gains a dated clause; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry for Phase 3 of harness parity (the Cursor pilot's four steward gate gaps).
- Rows: closes DW-steward-cursor-pilot-2026-11-30-1; delivers the per-hunk and failure-reading halves of DW-steward-cursor-pilot-2026-11-30-2, which land in Story 157.2's commit that closes it.
- Audit: warden `spec-38-1-the-cursor-pilot-s-four-warden-fixes.md` § Audit, finding S1 and the W1 and W2 test gaps; the Phase 3 planning review of `5018d3cb6f`, findings B2, B4, C5 and C7; its re-review of `ee376d331d`, findings R2, M8, M12 and M13 and the 157.x Lows (`inert` hunks listed, skips read from the JUnit report); its third look at `61b3b08a40`, findings T1 and T2, the Medium on D45's ACs for helpers, and the 157.x Lows (constants as top-level definitions, the module-name mapping, the 78.1 cycle, the CAP-186 tags).
- Rulings: D14 (the revert-test), D30 (one PR for Phase 3, as amended by D37), D31 (mint all), D41 (`--per-hunk` judges `.py` hunks with an AST change only, a planner's deviation from D35, each other hunk listed and counted), D42 (CAP-186's render), D45 (`name-error` only for a hunk that purely adds top-level definitions; every other case `unpinned`; doctor's row nodes run as subprocesses; each `--per-hunk` AC asserts the JSON), D46 (CAP-186's clauses of 2026-11-30 read unbuilt until their Stories land), D47 (the re-review's fixes and their render), D49 (a crash through the entry point is read through rule 4: each node first asserts no crash, `crash: <exception line>`, and D45 decides), D53 (the third look's render), D54 (D49's "unjudged" read through rule 4: a crash on a missing name the reversal removes is unjudged, any other crash fails), D55 (amends D45: a `name-error` hunk on a Story's named source files is allowed when it is covered through its `used_by`).
- Epic: Epic 157, minted with this story.
- Ledger key: `157-1-prove-row-judges-a-new-test-in-an-existing-test-file-and-proves-each-hunk-of-a-fix`.
- Landing: the Phase 3 branch, one PR (D30, as amended by D37); one writer at a time. Commit A closes row -1; rules 3 to 5 ride Story 157.2's commit that closes row -2 (finding C5). Doctor Story 78.1's fix commit, the PR's first commit that closes a pilot row, lands before commit A, this PR's first steward pilot closure, so the resolution-citation check 78.1 adds judges every steward pilot closure, none grandfathered by its cutoff (re-review M18). The order is by commit: 78.1's fix commit, commit A, Story 157.2's commit, then 78.1's AC9 and its `done` (third look, Lows).
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entry of that date, the Cursor pilot audit (warden Story 38.1 § Audit) and the operator's rulings D30 and D31. Status `draft` until the Fable review passes it, then `ready-for-dev`; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. A row is judged at its own fix commit (B2); a run fails only when the node fails, by its JUnit XML, never on a name that is gone (B4); `--per-hunk` judges `.py` hunks with an AST change only, and lists and counts every other hunk (D41); rules 3 to 5 land with row -2's resolution (C5); each proof node is a new test function (C7); A hunk that defines a new name is `pinned` when a node reaching it through an entry point fails by assertion, and `not-judged` (listed, counted, never red) when every node fails only on the missing name; only an `unpinned` hunk reds the lane. AC1 names its module, AC0 and AC4 compare worktree lists, and the ACs create the scratch directory. The how-to gains the new-test and entry-point lines; it never said "a new module". Still `draft`.
- 2026-11-30, re-review of `ee376d331d` and the operator's rulings D45 to D47. `name-error` now applies only to a hunk whose AST change purely adds top-level definitions, every node unjudged on one of their names; every other case, the mixed case included, is `unpinned` and blocks (R2, D45). A run is unjudged only on a missing name the reversal removes, read from the `<failure>` or `<error>` message, so an `AttributeError` that is the bug's symptom still fails (M8). The node resolves at the fix commit and must exist at `HEAD` (M12). A row's hunks are judged against its own nodes only, and the how-to rules out a source-reading meta-test as a proof node (M13). `inert` hunks are listed, as CAP-186 says (Low). Proof nodes reach the change through `main([...])` or a subprocess, and doctor's run as subprocesses (D45); the how-to states the new-module consequence. AC3 asserts the JSON (`pinned` present, `unpinned` absent, no `name-error` on `prove_row.py` or `cli.py`, D45), AC1 reads skips from its JUnit report (B13), and the pytest ACs run `--frozen`. The Landing says doctor Story 78.1's fix commit lands before commit A, so 78.1's citation check judges every steward pilot closure (M18). Still `draft`.
- 2026-11-30, third look at `61b3b08a40` and the operator's rulings D49 and D53. A collection error's exception line is the last `E   ` line of its text, never its message, which pytest always writes as `collection failure`; a missing name counts only when the line begins with its class (or carries it straight after the crash prefix), so a quoted `NameError` never matches, and a fixture whose import at load fails (exit 2) is added (T1). A crash through the entry point goes through rule 4: each node first asserts no crash with `crash: <the traceback's last line>`, a crash on a missing name the reversal removes is unjudged and D45 decides, and any other crash fails, so a crash-fix stays provable (T2, D49; operator ruling D54 of 2026-11-30 accepts this reading of D49's "unjudged" through rule 4). The fixture "a hunk defining a new name a node reaches through the CLI reads `pinned`" goes: under D49 that hunk reads `name-error` with the calling hunk in its `used_by`. A top-level definition includes a module-level assignment to a name the reverted module does not bind, and a file's module name is read from its path (Lows). Since D49 makes a helper reverted apart from its use read `name-error`, a `name-error` hunk names its `used_by`, and AC3 asserts every one on `prove_row.py` or `cli.py` is covered, reading D45's no-`name-error` clause under D49 (the third look's Medium on D45's ACs; operator ruling D55 of 2026-11-30, which amends D45 to allow the covered rule); a new name goes in the hunk that uses it wherever its file allows, or lands first in a preparatory commit that adds names only, as doctor's Epic 78 does. Rule 5's doctor sentence now says a doctor child that exits 1 with a traceback, or reports a `degrade_on_exception` WARN, is a crash read through rule 4 (D49). Deps state the commit order with doctor 78.1, which reads `done` only after Story 157.2 (Lows). Still `draft`.
