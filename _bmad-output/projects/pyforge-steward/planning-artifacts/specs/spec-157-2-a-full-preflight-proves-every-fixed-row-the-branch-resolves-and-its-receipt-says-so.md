---
title: '157.2: a full preflight proves every fixed row the branch resolves and its receipt says so'
type: 'feature'
created: '2026-11-30'
status: 'done'
story: 157-2-a-full-preflight-proves-every-fixed-row-the-branch-resolves-and-its-receipt-says-so
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/prove_row.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_verify.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/'
  - 'src/shared/packages/pyforge-steward/tests/meta/'
  - 'pixi.toml'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/contract.md'
  - 'docs/how-to/run-a-deferral-burn-down.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-157-2-a-full-preflight-proves-every-fixed-row-the-branch-resolves-and-its-receipt-says-so.md'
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

**Problem:** Nothing runs `prove-row` but a person. Its module calls it "a command, not a CI detector" (`prove_row.py:5-6`), and no lane of `pr-preflight-lanes` runs it (`pixi.toml:1822`). The audit's probe on a scratch worktree of `39eade43aa`: a tautological test with a one-line production change, resolved `fixed:`, gives `prove-row` exit 1 while `deferred-work` and `hunk-survival` exit 0 (DW-steward-cursor-pilot-2026-11-30-2). The receipt is posted after any green full run on a clean tree (`preflight_receipt.py:194-213`), so it says nothing about the fixed rows.

**Approach:** Tests first, each shown red on the unchanged code.
1. **One verb for the branch.** `steward preflight prove-rows [--per-hunk] [--json]`, beside `prove-row` in `prove_row.py`, on the `preflight` parser (`cli.py:1457-1471`) and in the verb dispatch of `preflight_verify.py` (`:255-258`, beside `_prove_row` at `:271-284`, the call site the fourth look's Medium named), so the duty count does not move. Its range is `git merge-base refs/remotes/origin/main HEAD` to `HEAD`, the range doctor's `hunk-survival` reads. Its rows are those of every tracked `deferred-work-ledger.md` the range changes whose set of `fixed` values at `HEAD` is not a subset of the set at the base: a row the branch resolved `fixed`, or whose `fixed` line it rewrote. A merge of `origin/main` into the branch brings no row, since the base holds it already. Each row is judged by `prove_row` with its ledger's station named, one at a time, with `--per-hunk` when given, each at its own fix commit (Story 157.1, rule 3). Exits: 0 every row is proved, or the branch resolves none; 1 a row is not proved and every row could be judged; 2 a row cannot be judged, `refs/remotes/origin/main` is absent, or the range cannot be read. The JSON report is `{"base", "head", "rows": [...each row's prove-row report...], "not_judged", "exit_code"}`, where `not_judged` sums the rows' counts.
2. **A lane of the full preflight.** A task `preflight-prove-rows` in `[feature.guild-tasks.tasks]` runs `pyforge steward preflight prove-rows --per-hunk`, and `pr-preflight-lanes` depends on it (`pixi.toml:1822`), with its legend added to that task's description. It has no CI counterpart, so the full scope always selects it (`preflight_ci.py:1464-1466`). A touched run defers it as it defers every lane it does not keep, and a touched run posts no receipt (`preflight_receipt.py:88-89`).
   - **The station environments install first (finding C6).** `prove_row`'s `env_ready` reads `.pixi/envs/<station>/conda-meta/pixi`, and the install phase installs only lane environments (`preflight.py:1916-1941`), so a station environment another lane materializes while this one runs would race it. When the lane is selected, the install phase also installs each `pyforge-<station>` environment the range's rows run in, read by the same function as the verb, as it already adds a registered twin's environments (`preflight_ci.twin_environments`, `preflight.py:1917-1921`). The lane itself never installs.
   - A station environment a row needs that is still not materialized makes the row exit 2 and the lane red, naming the `pixi install --frozen -e pyforge-<station>` that fixes it: the gate fails closed.
   - **The per-hunk result blocks (operator ruling D35 of 2026-11-30, "Block"):** a fixed row whose fix commit has a hunk no test pins makes `prove-rows --per-hunk` exit 1, which reds the lane, and so the full preflight and its receipt. The lane is never advisory, and it has no warn-only mode.
   - **Every hunk it does not judge is said (ruling D41).** The lane's output lists each `inert` and `not-judged` hunk by path, row by row, with its `why` (`not-python`; `name-error` for a pure-add hunk, top-level definitions, class-body members or import bindings that bind only unbound names and run nothing at load (the sixth look's N2 and N3), while at least one node is unjudged on one of its names and every other passes, ruling D45 as amended by D63, its set widened by D62; or `prepares <station>:<DW-id>` for a preparatory hunk another row's fix uses, that row's last fix commit descending from it), and the `not-judged` total. A `not-judged` hunk never reds the lane; an `unpinned` one always does (D35), the mixed case of a hunk that is not a pure add included (D45, as D63 keeps it). A crash through an entry point (steward's exit 70, a subprocess child's traceback) is read through Story 157.1's rule 4 (ruling D49): each node first asserts no crash, with `crash: <the exception line>`, so a hunk that purely adds a name another hunk uses reads `name-error`, its `used_by` naming that hunk, and the lane lists both. An uncovered `name-error` hunk, one no `pinned` hunk uses through the name's binding, reads `unpinned` and reds the lane (the fourth look, F3). Each row's preparatory commits are judged too, from the merge-base, merges included, by `location:`, by the fix commit's judged `.py` files and by the names its hunks use, each `.py` hunk a pure add a `pinned` fix-commit hunk uses, else `unpinned` (Story 157.1, rule 6; operator ruling D58, as the fifth look scopes it; G4). Every row's fix-writing commits are judged as one fix, at the last one's tree, and never as preparation (operator ruling D64; Story 157.1, rule 3), so a review follow-up that re-cites a row leaves its first fix commit inside the fix. Doctor's row nodes run as subprocesses (ruling D45), so the doctor rows of Epic 78 are judged like any other.
   - **The lane's report outlives the scratch (re-review M9).** A green run removes its scratch root (`preflight.py:2283-2284`) before `after_run` reads anything, and a reuse record (`preflight.py:1814-1829`) runs no lane. So the preflight hands each lane its run id in `PYFORGE_PREFLIGHT_RUN_ID`, and `prove-rows`, when that variable is set, also writes its JSON report to `.steward/preflight/prove-rows/<run_id>.json`, outside the scratch root (`.steward/preflight/` is ignored, `.gitignore:1006`). The report is the one source of the receipt's counts.
3. **The receipt carries it.** `after_run` (`preflight_receipt.py:194-213`) posts only when the journal's last record shows the lane `preflight-prove-rows` in `pyforge-guild` with `status` `ok` (a run's `lanes`) or names it in `lanes_covered` (a reuse record, `preflight.py:1814-1829`). The receipt record (`preflight_receipt.py:101-106`) gains `proved`, the number of rows the range holds, and `unjudged`, the number of `not-judged` hunks the lane listed (D41). Both are read from the lane's report for the record's `run_id`, or, for a reuse record, for its `reused_run_id`. A green full record whose report is missing or unreadable posts no receipt and says why (fail closed). Story 157.3 puts both counts in the status description.
4. **One commit closes row -2 (finding C5).** Story 157.1's rules 3 to 6 (the fix commit's own tree, a failure of the node, `--per-hunk`, the preparatory commits) land in this Story's commit, with the verb, the lane, the lane's report and the receipt rule. That commit resolves DW-steward-cursor-pilot-2026-11-30-2, whose summary names all three halves: no lane runs `prove-row`, it judges a fix only as a whole, and it counts any exit 1 or 2 as a failure. Its resolution line names a test node for each judged hunk of the commit, since the lane runs `--per-hunk`. Every judged hunk of this Story's source files reads `pinned`, or `name-error` and covered (a `pinned` hunk in its `used_by`; D45 as amended by D55), and the row has no preparatory commit to judge (D58, as the fifth look scopes it): its window, `merge-base(origin/main, this commit)..this commit^`, holds no commit but other rows' fix commits (Story 157.1's commit A, doctor 78.1's), which are excluded, and, should a review send this fix back, row -2's own earlier fix-writing commits, which D64 judges with the follow-up as one fix, that touches row -2's `location:` files or this commit's judged `.py` files or adds a name its hunks use. So no commit but a fix commit, or a follow-up that re-cites its row, touches `prove_row.py`, `preflight_verify.py`, `cli.py`, `preflight.py` or `preflight_receipt.py` before this one (Story 157.1, rule 6's hand order). **The review order (operator ruling D66 of 2026-11-30; the seventh look's J1).** Story 157.1's commit A's independent review, and its follow-ups, land before this Story's first commit, since this commit rewrites the `prove_row.py` lines commit A writes and a later follow-up on commit A would revert it across this commit (exit 2). This Story's own independent review, which also covers Story 157.1's rules 3 to 6 landed here, and its follow-ups land before Story 157.3's first commit, which touches `preflight_receipt.py`; a late follow-up that cannot keep that order re-cites the latest row whose fix touched those lines (Story 157.1, rule 3). **The node shape, file by file (the third look's Medium on D45's ACs):**
   - `prove_row.py`, `preflight_verify.py`, `cli.py` and `preflight_receipt.py`: through steward's `main([...])` (`main(["preflight", "prove-rows", ...])`, `main(["preflight", "receipt", ...])`), each node asserting first that `main` did not return 70, with `crash: <the exception line of the traceback it printed>` (Story 157.1, rule 4).
   - `preflight.py`: through its own `main` (`preflight.py:2316`), in-process with the fakes its tests already inject, inside one shared guard that turns any exception the call raises into `AssertionError("crash: <its exception line>")` (the first line of `traceback.format_exception_only`), so the node fails on its crash assertion and its result's `crash` field carries the line (the fifth look's Low: an in-process exception raised with no prefix left `crash` null). Story 157.1's rule 4 reads that line as it reads any crash.
   - **Its two catch-alls (the fourth look's Medium: the claim that `preflight.py` has no catch-all was false).** `_settle` (`preflight.py:2036-2037`) reads a lane future's exception as a red lane, and `preflight_receipt.after_run` (`preflight_receipt.py:214-216`, reached from `preflight.py:2344`) prints the exception's text without its class, so a crash in either read as a plain red lane or an unposted receipt and pinned the hunk. This Story makes each print its exception line, the first line of `traceback.format_exception_only(exc)`, on stderr (`preflight: lane <task>@<environment> crashed: <line>`; `preflight: warning: the pyforge/preflight-full receipt was not handled: <line>`), the lane still red and the run's verdict unchanged. Every node through either asserts first that no such line was printed, with `crash: <that line>`.
   - Every new name goes in the hunk that uses it wherever its file allows (a helper of `preflight.py` beside the code that first calls it). A name another file uses, `prove_rows` (which `preflight_verify.py` calls) among them, reads `name-error`, and its `used_by` names the `preflight_verify.py` hunk that must read `pinned`; a new constant reads like a new function (Story 157.1, rule 5). `prove_rows` is reached only by the nodes that run `prove-rows`, through the function-local `from . import prove_row` at `preflight_verify.py:274`; the row's other nodes pass with its hunk reverted. That mixed case read `unpinned` under D45 and would have redded this Story's own proof (the sixth look's Q); under D63 a pure add's mixed case reads `name-error`, and the pinned `preflight_verify.py` hunk covers it. Each such helper binds a new name and runs nothing at load (no decorator, no computed value, no class keyword; Story 157.1, rule 5, N2 and N3), or it reads `unpinned`.

`contract.md` lists the verb, its flags, its exit codes and the report path; its exit-code rows for `prove_row.EXIT_*` name both verbs. The burn-down how-to names the lane, the `inert` and `not-judged` listing, the report under the run's id, and the rule that every fixed row names a node of its own for each judged hunk. A `pixi.toml` change fires every station suite in CI, so `pyforge-station-tests` runs before the push.

**Cost (measured 2026-11-30, read-only).** The Cursor pilot's transcript (warden `cursor-pilot-2026-11-30/run.jsonl`, tool-call timestamps) shows `prove-row` taking 7.0 to 8.5 s per proved warden row with no origin-main half, and 11.1 to 15.6 s on the first runs. Story 156.1's log records 12 s for `DW-FU-3-2-9` with its origin-main half. `--per-hunk` adds about one node run per judged hunk (about 3 s each, estimated, not measured). A branch that resolves no fixed row costs a `git diff` and a few `git show` reads. Full green runs on 2026-11-29 and 2026-11-30 took 179 to 483 s (the journals of the `harness-parity-gates` and `herald-currency` worktrees), and the lane runs beside the others, so a branch of one to ten rows adds about 0.5 to 4 minutes of lane time, mostly hidden behind the slowest lane. **Measured 2026-12-02 (the independent review, M4):** row -2 alone took 13 min 37 s under `--per-hunk` (22 judged hunks, 18 nodes each, one pool slot), about 37 s a hunk, so the 3 s estimate was an order of magnitude low and the lane is the full preflight's long pole; before any node ran, reading the branch's fixed rows took about 30 s a call, nearly all of it rescanning each ledger's text once per row id, three calls a full preflight and one of them serial before any lane starts (the re-review's M5, which corrects the first review's attribution); the second follow-up indexes each ledger text once and reads the branch's rows once a run, and also reads a fix's ledger history off `origin/main` only.

Ledger key: `157-2-a-full-preflight-proves-every-fixed-row-the-branch-resolves-and-its-receipt-says-so`. Type / Effort / Deps: feature / M / 157.1. Commit order (third look, Lows): doctor 78.1's fix commit, Story 157.1's commit A, commit A's independent review and its follow-ups (D66), then this Story's commit; doctor Story 78.1 reads `done` only after this commit, since its AC9 runs `prove-row --per-hunk`, so the two interleave by commit and form no Story-level cycle. Flag: `flag-exempt: detector-or-gate` (a preflight lane and the receipt it gates).

### Living CAP citations

- spec-pyforge-steward CAP-186 (the branch verb and its blocking lane) and CAP-159 (the lane in the full run blocks it; the receipt requires it), each amended 2026-11-30 (ruling D35); CAP-186 amended again that day on the planning review (rulings D41 and D42: the fix commit's own tree, a failure of the node, the `not-judged` listing and count, the station environments installed first); CAP-159 re-rendered that day under ruling D43 (the receipt counts the `not-judged` hunks); both amended again on the re-review of `ee376d331d` (rulings D45 to D47: `name-error` narrowed, the lane's report under the run's id outside the scratch, each clause of 2026-11-30 marked unbuilt until its Story lands, D46); CAP-186 again on the third look at `61b3b08a40` (rulings D49 and D53: a crash goes through the missing-name rule; a `name-error` hunk names its `used_by` and is covered by a `pinned` one; the receipt-count clause tagged Story 157.3); CAP-186 again on the fourth look at `af667ccc03` (rulings D58 and D59: an uncovered `name-error` hunk reds the lane, `used_by` is bound to the name's binding, the preparatory commits are judged), and again on the fifth look at `5719903647` (ruling D62: `name-error`'s set becomes D58's pure-add set, G3; the preparatory window from the merge-base, merges, the fix commit's judged `.py` files and another row's preparation read `prepares`, G4 and the Mediums), and again on the sixth look at `8c4eb8103d` (rulings D63 to D65: a pure add's mixed case reads `name-error`, D55 deciding; a row's fix-writing commits are one fix; with the fixes N2 and N3: a pure add binds only unbound names and runs nothing at load, and `prepares` names the station and is claimed only by a later fix commit), and again on the seventh look at `a68f8a10f1` (ruling D67's render, with D66: the pure-add set read through the builtins and the class's MRO, with no decorated-class or outside-base member (M-a); a test-only follow-up joins the fix-writing commits (M-b); a failing node pins whatever the others read (M-c)); no AD moves.

## Boundaries & Constraints

**Always:**
- Fail closed: a row the lane cannot judge reds it; a branch with no fixed row passes it.
- Block, never advise (ruling D35): a row with an unpinned hunk reds the lane, the full preflight and so the receipt.
- Every row this branch resolves `fixed` names a test node of its own for each judged hunk of its fix commit, the doctor rows of Epic 78 included, since the lane judges every fixed row in the range `--per-hunk` (review finding B3); doctor's row nodes run as subprocesses (D45), and every node asserts first that its entry point did not crash (D49).
- Keep the lane's verdict its exit code; the receipt stays out of the verdict (`preflight_receipt.py:16`).
- Keep the lane's report outside the scratch root, keyed by the run id; post no receipt without it.
- Write the tests first; record the red run in the Spec Change Log; read every skip from the JUnit report, never by eye (review finding B13).
- Run `pyforge-station-tests` (a `pixi.toml` change) and both of steward's suites before the push; read every verdict from its exit code, never through a pipe.
- Reconcile the spec surface: memlog lines on `spec-pyforge-steward`, `spec-pyforge-core` (steward's `src/` and `pixi.toml`), `spec-pyforge-marshal` and `spec-pyforge-unifying-strategy` (`pixi.toml`), and `spec-pyforge-doctor` (the how-to), then a scoped stamp per Spec.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never install an environment from the lane; `--as-is` stays, and the install phase installs before any lane starts.
- Never commit this Story's verb, lane or receipt rule apart from Story 157.1's rules 3 to 6 (finding C5).
- Never let a catch-all swallow a crash without printing its exception line (the fourth look's Medium).
- Never add a CI job for the lane: it needs the station environments, and the receipt is CI's proof that it ran (ruling D3).
- Never `pixi add` or `pixi update`; never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** no lane runs `prove-row` (`pixi.toml:1822`), a tautological fixed row passes `deferred-work` and `hunk-survival`, the receipt is posted after any green full run (`preflight_receipt.py:194-213`), and the preflight's install phase installs only lane environments (`preflight.py:1916-1941`)
**When** `steward preflight prove-rows --per-hunk` judges every fixed row resolved in `merge-base(origin/main, HEAD)..HEAD`, each at its own fix commit against its own nodes; a full preflight installs the station environments those rows run in, then runs the verb as the blocking lane `preflight-prove-rows` (ruling D35), listing every `inert` and `not-judged` hunk (ruling D41) and writing its report under the run's id outside the scratch; and the receipt is posted only when the journal shows that lane green, recording the proved rows and the `not-judged` count read from that report; an uncovered `name-error` hunk or a preparatory hunk that is not a covered pure add reds the lane (F3, D58); and the two catch-alls print their exception line; a `name-error` hunk is any pure add, imports and class-body members included (G3, D62), and a row's preparatory window starts at the merge-base, merges, the fix commit's judged `.py` files and the names it uses included, other rows' fix commits excluded and their preparation read `prepares <station>:<DW-id>` (G4; the fifth look); and every in-process `preflight.py` node fails a crash through its `crash: ` assertion; a pure add's mixed case reads `name-error` (D63), a row's fix-writing commits are one fix (D64), and a preparatory pure add is claimed only by a later fix commit (N2); and, since the seventh look, a test-only follow-up that re-cites a row joins its fix (M-b), and an unpinned preparatory hunk names its `why` (Low)
**Then** fixture repositories show `prove-rows` exit 0 on a branch with no fixed row and on one whose rows are proved, 1 when one row is not proved (a fix with a hunk no test pins among them, or a hunk that adds a name and changes behaviour whose nodes only error on the name, D45), and 2 with no `origin/main` or a row it cannot judge; a row merged in from `origin/main` is not judged; a row whose fix has an unpinned hunk reds the lane, and so the full preflight and its receipt; a range whose row runs in a station environment no lane needs installs that environment before any lane starts; a faked journal whose last green full record lacks the lane posts no receipt, while one with it records `proved` and `unjudged` from the lane's report; a green full run whose report is missing posts no receipt; a reuse record reads the report of its `reused_run_id`; a branch whose row's fix leaves a `name-error` hunk no pinned hunk uses, or whose preparatory commit adds a `REGISTRY` row, exits 1; and a lane future that raises a `NameError`, and an `after_run` that does, each print `crashed: NameError: …` or `not handled: NameError: …` with the class; a branch whose fix commit's hunk only adds an import its pinned hunk uses passes (G3); a branch whose wiring sits in a commit outside `location:` that touches the fix commit's judged `.py` file reds the lane (G4); a branch where an earlier row's preparatory commit sits in a later row's window passes, that commit read `prepares <station>:<DW-id>`; and a `preflight.py` node that raises a `NameError` in-process reports it in its result's `crash` field. Since the sixth look: a branch whose row's pure-add helper some nodes crash on and the rest pass is proved when a pinned hunk uses it, and reds the lane when none does (D63); a branch whose row is fixed in two commits, the second re-citing it, passes (D64); and a branch whose preparatory pure add only an older fix commit of another row uses reds the lane through this row alone: that other row's report reads `exit_code` 0, and this row's entry for the hunk reads `unpinned` with `why` `preparatory, uncovered`, never `not-judged` with `why` `prepares <station>:<DW-id>`, so the fixture fails when the descent check is missing (N2; the seventh look's Low: the lane's exit 1 alone passed without it). Since the seventh look: a branch whose row's test-only follow-up re-cites it with a new node passes (M-b)
**And** on this branch `prove-rows --per-hunk --json` exits 0 listing DW-steward-cursor-pilot-2026-11-30-1 and -2, and on the PR's final `HEAD` it exits 0 naming all eight Cursor-pilot gate rows, each with a hunk `pinned`, none `unpinned`, every `name-error` hunk and every `prepared` hunk covered by a `pinned` hunk through its `used_by` (D45 as amended by D55; D58); the full preflight journals the lane `ok`; DW-steward-cursor-pilot-2026-11-30-2 is resolved by the commit that also lands Story 157.1's rules 3 to 6; steward's suites pass

- **AC1 — The verb, the install rule, the report and the receipt rule reach every case, and none is skipped.** Expected: exit 0 from each command; the second reads the JUnit report and exits 1 on any skipped test (review finding B13). Red first on the unchanged code, and the Spec Change Log names each red test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-157-2-ac1.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py src/shared/packages/pyforge-steward/tests/unit/test_preflight.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC2 — The branch's own fixed rows are proved, and no source hunk hides as `name-error` (ruling D45 as amended by D55).** Expected: the first command exits 0; the second exits 0: the report's `exit_code` is 0, it lists both rows, each has a hunk `pinned` and none `unpinned`, and every `name-error` hunk of `prove_row.py`, `preflight_verify.py`, `preflight_receipt.py`, `preflight.py` or `cli.py`, and every `prepared` hunk, is covered (a hunk of its `used_by` reads `pinned`; never through another `name-error` hunk, D55; D58).

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp"
  pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk --json > "$HOME/.cache/pyforge-preflight-tmp/prove-rows-157-2.json"
  python3 -c "import json,os,sys; r=json.load(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/prove-rows-157-2.json'))); want={'DW-steward-cursor-pilot-2026-11-30-1','DW-steward-cursor-pilot-2026-11-30-2'}; rows={x['row']:x for x in r['rows']}; key=lambda x:(x['commit'],x['file'],x['header']); src=tuple('src/pyforge/steward/'+f for f in ('prove_row.py','preflight_verify.py','preflight_receipt.py','preflight.py','cli.py')); cov=lambda by,x: any(by.get(key(u),{}).get('verdict')=='pinned' for u in x.get('used_by',[])); good=lambda w: (lambda h,by: 'pinned' in [x['verdict'] for x in h] and 'unpinned' not in [x['verdict'] for x in h] and not [x for x in h if (x.get('why')=='name-error' and x['file'].endswith(src) or x['verdict']=='prepared') and not cov(by,x)])(rows[w]['hunks'],{key(x):x for x in rows[w]['hunks']}); ok=all(w in rows and good(w) for w in want); sys.exit(0 if r['exit_code']==0 and ok else 1)"
  ```

- **AC2b — The closing proof, on the PR's final `HEAD` (review findings B2 and B3; ruling D45 as amended by D55).** Run again after the last Story of the Phase 3 PR lands, before the push; the PR bar repeats it. Expected: the first command exits 0; the second exits 0: the report's `exit_code` is 0, it lists the eight rows, each has a hunk `pinned` and none `unpinned`, and every `name-error` hunk and every `prepared` hunk of any of them is covered by a `pinned` hunk (every judged hunk of the eight fixes is a source hunk of a Story that names it; D55, D58).

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp"
  pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk --json > "$HOME/.cache/pyforge-preflight-tmp/prove-rows-phase3-final.json"
  python3 -c "import json,os,sys; r=json.load(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/prove-rows-phase3-final.json'))); rows={x['row']:x for x in r['rows']}; want={f'DW-{s}-cursor-pilot-2026-11-30-{n}' for s in ('doctor','steward') for n in (1,2,3,4)}; key=lambda x:(x['commit'],x['file'],x['header']); cov=lambda by,x: any(by.get(key(u),{}).get('verdict')=='pinned' for u in x.get('used_by',[])); good=lambda w: (lambda h,by: 'pinned' in [x['verdict'] for x in h] and 'unpinned' not in [x['verdict'] for x in h] and not [x for x in h if (x.get('why')=='name-error' or x['verdict']=='prepared') and not cov(by,x)])(rows[w]['hunks'],{key(x):x for x in rows[w]['hunks']}); ok=all(w in rows and good(w) for w in want); sys.exit(0 if r['exit_code']==0 and ok else 1)"
  ```

- **AC3 — The lane is in the preflight and resolves under pixi.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_pr_preflight_lanes_resolve_under_pixi.py -q
  ```

- **AC4 — A full run journals the lane green, and its report survives the run (re-review M9).** Expected: the first command exits 0; the second exits 0 (the journal's last record is green and full and holds the lane with `status` `ok`, and the lane's report for that run id, or for the reused run's, exists outside the scratch).

  ```bash
  TMPDIR=$HOME/.cache/pyforge-preflight-tmp PYFORGE_PREFLIGHT_SCOPE=full pixi run --frozen -e pyforge-guild pr-preflight
  python3 -c "import json,os,sys; r=json.loads(open('.steward/preflight-runs.jsonl').read().splitlines()[-1]); ok=any(l.get('task')=='preflight-prove-rows' and l.get('environment')=='pyforge-guild' and l.get('status')=='ok' for l in r.get('lanes',[])) or 'preflight-prove-rows@pyforge-guild' in r.get('lanes_covered',[]); rid=r.get('reused_run_id') or r.get('run_id'); rep=os.path.isfile(f'.steward/preflight/prove-rows/{rid}.json'); sys.exit(0 if r.get('verdict')=='ok' and r.get('mode')=='full' and ok and rep else 1)"
  ```

- **AC5 — The contract names the verb.** Expected: prints 1 or more.

  ```bash
  grep -c 'prove-rows' _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/contract.md
  ```

- **AC6 — The closure carries its evidence and its fix stands.** Expected: exit 0 each.

  ```bash
  pixi run -e pyforge-guild deferred-work-check
  pixi run -e pyforge-guild hunk-survival-check
  ```

- **AC7 — Every station suite passes (a `pixi.toml` change).** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild pyforge-station-tests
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

- Capabilities: spec-pyforge-steward CAP-186 and CAP-159 (each amended 2026-11-30; CAP-186 again on the planning review); FR-60 (← CAP-186) and FR-32 (← CAP-159) gain dated clauses; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry for Phase 3 of harness parity (the Cursor pilot's four steward gate gaps).
- Rows: closes DW-steward-cursor-pilot-2026-11-30-2, in the commit that also lands Story 157.1's rules 3 to 6.
- Audit: warden `spec-38-1-the-cursor-pilot-s-four-warden-fixes.md` § Audit, finding S2; the Phase 3 planning review of `5018d3cb6f`, findings B2, B3, C5 and C6; its re-review of `ee376d331d`, findings R2 and M9 and the 157.x Lows; its third look at `61b3b08a40`, finding T2, the Medium on D45's ACs for `preflight.py` helpers, and the Low on the 78.1 cycle; its fourth look at `af667ccc03`, findings F3 and F4, the 157.x Medium (the catch-alls, the call site in `preflight_verify.py`) and the Low on coverage through another `name-error` hunk; its fifth look at `5719903647`, findings G3 and G4, the Mediums on rule 6's bound and on merges, and the 157.x Lows (the `crash` field of an in-process `preflight.py` node, "rules 3 to 5"); its sixth look at `8c4eb8103d`, the fixer's question Q (row -2's `prove_rows`, reached by some nodes only), finding H2 and the Mediums N2 and N3; its seventh look at `a68f8a10f1`, finding J1 (row -1's follow-ups after this commit), the Medium M-b and the 157.x Low on the N2 lane fixture.
- Rulings: D3 (the receipt), D14 (the revert-test), D30 (as amended by D37), D31, D35 (the per-hunk result blocks the full preflight and so the receipt), D41 (every hunk the lane does not judge is listed by path and counted in the receipt), D42 (CAP-186's render), D43 (CAP-159's render: the receipt's `unjudged` count), D45 (`name-error` narrowed; doctor's row nodes run as subprocesses; the `--per-hunk` ACs assert the JSON), D46 (the clauses of 2026-11-30 read unbuilt until their Stories land), D47 (the re-review's fixes and their render), D49 (a crash through the entry point is read through Story 157.1's rule 4, each node asserting no crash first), D53 (the third look's render), D54 (D49's "unjudged" read through the missing-name rule), D55 (amends D45: a covered `name-error` hunk is allowed on a Story's named source files), D58 (the preparatory commits are judged; registrations and wiring go in the fix commit), D59 (the render of CAP-186's text these fixes move), D62 (the render of the fifth look's CAP-186 text: `name-error`'s set becomes D58's pure-add set, G3), D63 (amends D45: a pure add's mixed case reads `name-error` and D55's coverage decides; a hunk that is not a pure add keeps D45), D64 (a row's earlier fix-writing commits leave rule 6's window and are judged with its last fix commit as one fix), D65 (the render of CAP-186's text the sixth look's fixes move), D66 (each row-fixing Story's independent review, and its follow-ups, land before any dependent Story's first commit), D67 (the render of CAP-186's text the seventh look's fixes move).
- Epic: Epic 157.
- Ledger key: `157-2-a-full-preflight-proves-every-fixed-row-the-branch-resolves-and-its-receipt-says-so`.
- Landing: the Phase 3 branch, one PR (D30, as amended by D37: the blocked Stories land later in their own PRs, so the eight gate rows do not wait on them); one writer at a time. AC2b runs again on the PR's final `HEAD`. Doctor Story 78.1's fix commit, the PR's first commit that closes a pilot row, lands before Story 157.1's commit A, so the resolution-citation check 78.1 adds judges this Story's closure of row -2, as every steward pilot closure (re-review M18). Doctor Story 78.1 reads `done` only after this Story's commit, when its AC9 can run (third look, Lows). Under operator ruling D66 (the seventh look's J1), Story 157.1's commit A's independent review and its follow-ups land before this Story's first commit, and this Story's review, which covers 157.1's rules 3 to 6, and its follow-ups before Story 157.3's first commit.
- The receipt's `unjudged` count: CAP-159's rendered shape has named it since its render of 2026-11-30 under ruling D43; Story 157.3 writes it into the status description, read from this Story's lane report.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entry of that date, the Cursor pilot audit (warden Story 38.1 § Audit) and the operator's rulings D30 and D31. Status `draft` until the Fable review passes it, then `ready-for-dev`; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. The install phase installs the station environments the range's rows run in (C6); every fixed row names a node per judged hunk (B3); AC2b proves the eight gate rows on the PR's final `HEAD` (B2); this Story's commit also lands Story 157.1's rules 3 to 5 and closes row -2 (C5); the lane lists, and the receipt counts, every `not-judged` hunk (D41); AC1 names its modules. Still `draft`.
- 2026-11-30, re-review of `ee376d331d` and the operator's rulings D45 to D47. The lane writes its report to `.steward/preflight/prove-rows/<run_id>.json`, outside the scratch a green run removes, and the receipt reads its counts from it, a reuse record from its `reused_run_id`'s (M9). The lane lists `inert` hunks too, and `name-error` is only a hunk that purely adds top-level definitions; doctor's row nodes run as subprocesses (D45). AC2 and AC2b assert the JSON per row (`pinned` present, `unpinned` absent, no `name-error` on the named source files, D45), AC1 reads skips from its JUnit report (B13), AC4 checks the report survives, and the pytest ACs run `--frozen`. The Binding no longer says CAP-159 was not re-rendered: D43 rendered its `unjudged` count (Low). The Landing says doctor Story 78.1's fix commit lands before Story 157.1's commit A, so 78.1's citation check judges every steward pilot closure (M18). Still `draft`.
- 2026-11-30, third look at `61b3b08a40` and the operator's rulings D49 and D53. A crash through an entry point is read through Story 157.1's rule 4, each node asserting first that it did not crash (T2, D49), so the sentence "a hunk that defines a new name is `pinned` when a node reaching it through an entry point fails" goes. Under D49 a helper reverted apart from its use reads `name-error`, so the Intent names the node shape file by file (`preflight.py` through its own `main`, the rest through steward's `main`), puts each new name in the hunk that uses it wherever the file allows, and AC2 and AC2b assert that every `name-error` hunk is covered through its `used_by` by a `pinned` one, reading D45's no-`name-error` clause under D49 (the third look's Medium on D45's ACs; operator ruling D55 of 2026-11-30, which amends D45 to allow the covered rule). Deps state the commit order with doctor 78.1, which reads `done` only after this commit (Lows). Still `draft`.
- 2026-11-30, fourth look at `af667ccc03` and the operator's rulings D58 and D59. The lane now reds an uncovered `name-error` hunk, since Story 157.1's verb exits 1 on one (F3), and a preparatory hunk that is not a pure add a `pinned` fix-commit hunk uses (F4, D58); rules 3 to 6 land in this commit. `preflight.py` has two catch-alls, `_settle`'s lane future and `preflight_receipt.after_run`, that turned a crash into a red lane or an unposted receipt; each now prints its exception line with the class, and every node through either asserts first that none was printed (the 157.x Medium; the old claim of "no catch-all" goes). The verbs' call site is `preflight_verify.py`, which joins the surface, the node-shape list and AC2's filter (the Medium). AC2 and AC2b key hunks by commit, count coverage only through a `pinned` hunk (the Low on D55), and hold `prepared` hunks to the same rule. CAP-186's text moves under D59. Still `draft`.
- 2026-11-30, fifth look at `5719903647` and the operator's ruling D62. The lane follows Story 157.1's amended rules: a `name-error` hunk is any pure add, an import or a class-body member included (G3), and a row's preparatory window starts at the merge-base, takes in merges by their `--remerge-diff`, the fix commit's judged `.py` files and the names its hunks use (G4), excludes other rows' fix commits, and reads another row's preparation `prepares <DW-id>`, so an earlier row's preparatory commit never reds a later row (the Mediums; doctor's 78.x proofs rely on it). Row -2's window holds only other rows' fix commits, and no other commit touches its steward files before this one. An in-process `preflight.py` node now runs `main` inside a guard that raises `AssertionError("crash: <exception line>")`, so its result's `crash` is not null (Low). "Rules 3 to 5" reads "rules 3 to 6" (Low). CAP-186's text moves under D62. Still `draft`.
- 2026-11-30, sixth look at `8c4eb8103d` and the operator's rulings D63 to D65. Row -2's `prove_rows` is reached only by the nodes that run `prove-rows`, through `preflight_verify.py:274`'s function-local import, so its hunk was mixed by construction and read `unpinned` under D45, which redded this Story's own proof (the fixer's question Q); under D63 a pure add's mixed case reads `name-error` and the pinned `preflight_verify.py` hunk covers it, while a hunk that is not a pure add keeps D45. The lane follows Story 157.1's other sixth-look rules: a row's fix-writing commits are one fix, judged at the last one's tree (H2, D64); a pure add binds only unbound names and runs nothing at load, in the fix commit too (N2, N3); and `prepares <station>:<DW-id>` is claimed only by a fix commit that descends from the preparatory commit (N2; Low). The listing's `why` and the Then's fixtures follow. CAP-186's text moves under D65. Still `draft`.
- 2026-11-30, seventh look at `a68f8a10f1` and the operator's rulings D66 and D67. J1: this commit rewrites the `prove_row.py` lines Story 157.1's commit A writes, so a follow-up on commit A after it would revert commit A across this commit (exit 2); under D66 commit A's independent review and its follow-ups land before this Story's first commit, and this Story's review, which covers 157.1's rules 3 to 6, and its follow-ups before Story 157.3's first commit (`preflight_receipt.py`). The Low: the N2 lane fixture passed with the descent check missing, since the other row could red the lane on its own; the other row now proves alone, and the fixture asserts this row's hunk reads `unpinned` with `why` `preparatory, uncovered`, never `prepares <station>:<DW-id>`. M-b: a test-only follow-up that re-cites a row joins its fix, and a fixture holds it. Story 157.1's M-a and M-c rules are the lane's as they stand. CAP-186's text moves under D67. Still `draft`.
- 2026-12-02: implemented on branch `harness-parity-phase3` after Story 157.1's commit A and its review's follow-up
  (`71ce268eed`). Red first: on the code before this commit, `test_preflight_prove_row.py`, `test_preflight_receipt.py`
  and `test_preflight.py` failed every new case (55 failed of 112 at the first count, the rest already green; each new
  case was confirmed red by name), and the updated `after_run` cases failed for want of the lane and its report. The
  commit lands Story 157.1's rules 3 to 6 with `prove-rows`, the `preflight-prove-rows` lane (with its legend in
  `pr-preflight-lanes`), the station environments installed first, the run's id on every lane, the report under
  `.steward/preflight/prove-rows/<run_id>.json`, the receipt rule (`proved`, `unjudged`) and the two catch-alls' class
  lines, and closes DW-steward-cursor-pilot-2026-11-30-2 with a line naming eighteen nodes. A local per-hunk simulation
  of this commit (each hunk of the five `.py` files reverted alone, the eighteen nodes run with the reverted source
  first on `PYTHONPATH`) read every judged hunk failing a node, except the new helper block of `prove_row.py` and
  `_prove_rows` of `preflight_verify.py`, pure adds unjudged on their names and used by pinned hunks; two module and
  class docstring hunks are inert. Two refactor-only edits that no node could pin were dropped instead (the origin-main
  half keeps its exit-code read). Status `in-review`.
- 2026-12-02, the independent review of `35d9068c25` (Opus, fresh context; report `review-157-2.md` in the Phase 3
  side-session notes) rejected the Story: the real tool exited 2 on row -2 and on doctor 78.1's row, and three scratch
  probes showed fail-open paths. Its follow-up commit re-cites row -2 (D64) with thirty-one nodes and lands, red first
  (each new case failed by name on the code before it): H1, a node naming a parametrized function without an id reads
  every case of it; H3, under `--per-hunk` the with-fix half runs every node and a node that does not pass is exit 1
  (`with-fix`), named, which narrows what passes (CAP-186 memlog line); H4, a window commit whose names the fix uses is
  judged whether its hunk is a pure add or not; M1, a covered `name-error` hunk's file counts among the fix's judged
  files; M3, a row's nodes run one pytest per environment, each from its own directory, and every environment must be
  ready (the steward lane's finding on row -3 too); M4, the branch rows' fixes are found once a `prove-rows` run and a
  ledger's history is read off `origin/main` only, and the cost paragraph above carries the measured 13 min 37 s; and
  H2 under the operator's ruling D74 (2026-12-02): `docs/map.yaml` and the pages it marks `kind: generated` are
  planning files for prove-row, never reverted or judged. The review's Lows L1 to L8 are steward ledger rows
  DW-steward-157-2-review-2026-12-02-1 to -8 (D72). M2: thirty-one fixture tests (forty-three items) for the
  Then-list cases no test reached, written by a fresh-context subagent against the specs, land with it; five failed on
  `35d9068c25` for three defects this commit also fixes: a module's own import binding never counted as a use, so a
  G3 import hunk and a preparatory import read uncovered (bug A); the D66 exit 2 named no file (bug B); and a window
  commit that touched a file under its earlier name was never judged (bug C). Its two spec-silent observations, and the
  review's suggestion to run a hunk's nodes in parallel, are rows -9 to -11. Its note N1 (a large pure-add block is covered by one pinned use) is a CAP-186 question for the operator, not a
  finding. Status stays `in-review` until the real tool proves row -2 and the follow-up's own review passes.
- 2026-12-02, the re-review of the follow-up `bfee242ad5` (same reviewer; `rereview-157-2.md`) approved it with
  follow-ups: every High and Medium it claimed is fixed, row -1 exits 0 under the real tool (1 min 56 s) and row -2
  exits 0 at `bfee242ad5` (14 min; 21 pinned, 2 covered `name-error`, none unpinned). Its new Medium M5 lands in a
  second follow-up that re-cites row -2: `_branch_rows` rescanned each ledger's whole text once per row id (3,128
  scans, about 30 s a call, three calls a full preflight); each ledger text is now indexed once and `prove-rows`
  reads the branch's rows once a run. The cost paragraph above is corrected. Its Lows L-a, L-b and L-c are rows
  DW-steward-157-2-review-2026-12-02-13 to -15 (D72); its note on dirty generated stamps is the integration branch's,
  handled at the PR's close.
- 2026-12-02, the lane run of `prove-rows --per-hunk` over every row of the integration branch (eight rows, seven
  proved) read row -2 exit 2: its union, now spanning the doctor and marshal lane merges, stopped on `pixi.toml`,
  where doctor 78.2 had reworded a context line of this Story's hunk, not the hunk's lines. CAP-186 says such a row is
  exit 2 only when the later commit rewrote the earlier one's lines, so a third follow-up reverts each fix-writing
  commit three-way when the plain revert fails (`git apply -R --index`, then `--3way`, as `git revert` merges); a
  change on the very next line still conflicts. It re-cites row -2 with the fixture that pins it.
- 2026-12-02, the lane run over all nine branch rows at `31e680a778`: seven proved; doctor row -3 exit 2 because the
  `--index` revert removes a file its fix commit added from the index too, so the union's `git add -A -- <paths>`
  rejected that pathspec; and row -2 exit 1, its `_row_spans` hunk a pure add used only by the rules 3-6 block, itself
  a `name-error` hunk (uncovered, D55). A fourth follow-up stages only the paths a revert leaves, moves `_row_spans`
  beside `_branch_rows`, its one user, and re-cites row -2 with the fixture that pins the staging.
