---
title: '157.2: a full preflight proves every fixed row the branch resolves and its receipt says so'
type: 'feature'
created: '2026-11-30'
status: 'draft'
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
1. **One verb for the branch.** `steward preflight prove-rows [--per-hunk] [--json]`, beside `prove-row` in `prove_row.py` and on the `preflight` parser (`cli.py:1457-1471`), so the duty count does not move. Its range is `git merge-base refs/remotes/origin/main HEAD` to `HEAD`, the range doctor's `hunk-survival` reads. Its rows are those of every tracked `deferred-work-ledger.md` the range changes whose set of `fixed` values at `HEAD` is not a subset of the set at the base: a row the branch resolved `fixed`, or whose `fixed` line it rewrote. A merge of `origin/main` into the branch brings no row, since the base holds it already. Each row is judged by `prove_row` with its ledger's station named, one at a time, with `--per-hunk` when given, each at its own fix commit (Story 157.1, rule 3). Exits: 0 every row is proved, or the branch resolves none; 1 a row is not proved and every row could be judged; 2 a row cannot be judged, `refs/remotes/origin/main` is absent, or the range cannot be read. The JSON report is `{"base", "head", "rows": [...each row's prove-row report...], "not_judged", "exit_code"}`, where `not_judged` sums the rows' counts.
2. **A lane of the full preflight.** A task `preflight-prove-rows` in `[feature.guild-tasks.tasks]` runs `pyforge steward preflight prove-rows --per-hunk`, and `pr-preflight-lanes` depends on it (`pixi.toml:1822`), with its legend added to that task's description. It has no CI counterpart, so the full scope always selects it (`preflight_ci.py:1464-1466`). A touched run defers it as it defers every lane it does not keep, and a touched run posts no receipt (`preflight_receipt.py:88-89`).
   - **The station environments install first (finding C6).** `prove_row`'s `env_ready` reads `.pixi/envs/<station>/conda-meta/pixi`, and the install phase installs only lane environments (`preflight.py:1916-1941`), so a station environment another lane materializes while this one runs would race it. When the lane is selected, the install phase also installs each `pyforge-<station>` environment the range's rows run in, read by the same function as the verb, as it already adds a registered twin's environments (`preflight_ci.twin_environments`, `preflight.py:1917-1921`). The lane itself never installs.
   - A station environment a row needs that is still not materialized makes the row exit 2 and the lane red, naming the `pixi install --frozen -e pyforge-<station>` that fixes it: the gate fails closed.
   - **The per-hunk result blocks (operator ruling D35 of 2026-11-30, "Block"):** a fixed row whose fix commit has a hunk no test pins makes `prove-rows --per-hunk` exit 1, which reds the lane, and so the full preflight and its receipt. The lane is never advisory, and it has no warn-only mode.
   - **Every hunk it does not judge is said (ruling D41).** The lane's output lists each `not-judged` hunk by path, row by row, with its `why` (`not-python`, or `name-error` for a hunk whose reversal leaves every node failing only on a missing name), and its total. A `not-judged` hunk never reds the lane; an `unpinned` one always does (D35). A hunk that defines a new name is `pinned` when a node reaching it through an entry point (the CLI, a subprocess) fails by assertion (Story 157.1, rule 5), so the doctor rows of Epic 78 name entry-point or subprocess nodes.
3. **The receipt carries it.** `after_run` (`preflight_receipt.py:194-213`) posts only when the journal's last record shows the lane `preflight-prove-rows` in `pyforge-guild` with `status` `ok` (a run's `lanes`) or names it in `lanes_covered` (a reuse record, `preflight.py:1814-1829`). The receipt record (`preflight_receipt.py:101-106`) gains `proved`, the number of rows the range holds, and `unjudged`, the number of `not-judged` hunks the lane listed (D41), both read by the same function as the verb. Story 157.3 puts both in the status description.
4. **One commit closes row -2 (finding C5).** Story 157.1's rules 3 to 5 (the fix commit's own tree, a failure of the node, `--per-hunk`) land in this Story's commit, with the verb, the lane and the receipt rule. That commit resolves DW-steward-cursor-pilot-2026-11-30-2, whose summary names all three halves: no lane runs `prove-row`, it judges a fix only as a whole, and it counts any exit 1 or 2 as a failure. Its resolution line names a test node for each judged hunk of the commit, since the lane runs `--per-hunk`. A node reaches the new verb through the CLI (`main(["preflight", "prove-rows", ...])`), so its without-fix run fails rather than errors on a name that is gone (Story 157.1, rule 4).

`contract.md` lists the verb, its flags and its exit codes; its exit-code rows for `prove_row.EXIT_*` name both verbs. The burn-down how-to names the lane, the `not-judged` listing and the rule that every fixed row names a node for each judged hunk. A `pixi.toml` change fires every station suite in CI, so `pyforge-station-tests` runs before the push.

**Cost (measured 2026-11-30, read-only).** The Cursor pilot's transcript (warden `cursor-pilot-2026-11-30/run.jsonl`, tool-call timestamps) shows `prove-row` taking 7.0 to 8.5 s per proved warden row with no origin-main half, and 11.1 to 15.6 s on the first runs. Story 156.1's log records 12 s for `DW-FU-3-2-9` with its origin-main half. `--per-hunk` adds about one node run per judged hunk (about 3 s each, estimated, not measured). A branch that resolves no fixed row costs a `git diff` and a few `git show` reads. Full green runs on 2026-11-29 and 2026-11-30 took 179 to 483 s (the journals of the `harness-parity-gates` and `herald-currency` worktrees), and the lane runs beside the others, so a branch of one to ten rows adds about 0.5 to 4 minutes of lane time, mostly hidden behind the slowest lane.

Ledger key: `157-2-a-full-preflight-proves-every-fixed-row-the-branch-resolves-and-its-receipt-says-so`. Type / Effort / Deps: feature / M / 157.1. Flag: `flag-exempt: detector-or-gate` (a preflight lane and the receipt it gates).

### Living CAP citations

- spec-pyforge-steward CAP-186 (the branch verb and its blocking lane) and CAP-159 (the lane in the full run blocks it; the receipt requires it), each amended 2026-11-30 (ruling D35); CAP-186 amended again that day on the planning review (rulings D41 and D42: the fix commit's own tree, a failure of the node, the `not-judged` listing and count, the station environments installed first); no AD moves.

## Boundaries & Constraints

**Always:**
- Fail closed: a row the lane cannot judge reds it; a branch with no fixed row passes it.
- Block, never advise (ruling D35): a row with an unpinned hunk reds the lane, the full preflight and so the receipt.
- Every row this branch resolves `fixed` names a test node for each judged hunk of its fix commit, the doctor rows of Epic 78 included, since the lane judges every fixed row in the range `--per-hunk` (review finding B3).
- Keep the lane's verdict its exit code; the receipt stays out of the verdict (`preflight_receipt.py:16`).
- Write the tests first; record the red run in the Spec Change Log.
- Run `pyforge-station-tests` (a `pixi.toml` change) and both of steward's suites before the push; read every verdict from its exit code, never through a pipe.
- Reconcile the spec surface: memlog lines on `spec-pyforge-steward`, `spec-pyforge-core` (steward's `src/` and `pixi.toml`), `spec-pyforge-marshal` and `spec-pyforge-unifying-strategy` (`pixi.toml`), and `spec-pyforge-doctor` (the how-to), then a scoped stamp per Spec.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never install an environment from the lane; `--as-is` stays, and the install phase installs before any lane starts.
- Never commit this Story's verb, lane or receipt rule apart from Story 157.1's rules 3 to 5 (finding C5).
- Never add a CI job for the lane: it needs the station environments, and the receipt is CI's proof that it ran (ruling D3).
- Never `pixi add` or `pixi update`; never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** no lane runs `prove-row` (`pixi.toml:1822`), a tautological fixed row passes `deferred-work` and `hunk-survival`, the receipt is posted after any green full run (`preflight_receipt.py:194-213`), and the preflight's install phase installs only lane environments (`preflight.py:1916-1941`)
**When** `steward preflight prove-rows --per-hunk` judges every fixed row resolved in `merge-base(origin/main, HEAD)..HEAD`, each at its own fix commit; a full preflight installs the station environments those rows run in, then runs the verb as the blocking lane `preflight-prove-rows` (ruling D35), listing every `not-judged` hunk (ruling D41); and the receipt is posted only when the journal shows that lane green, recording the proved rows and the `not-judged` count
**Then** fixture repositories show `prove-rows` exit 0 on a branch with no fixed row and on one whose rows are proved, 1 when one row is not proved (a fix with a hunk no test pins among them), and 2 with no `origin/main` or a row it cannot judge; a row merged in from `origin/main` is not judged; a row whose fix has an unpinned hunk reds the lane, and so the full preflight and its receipt; a range whose row runs in a station environment no lane needs installs that environment before any lane starts; and a faked journal whose last green full record lacks the lane posts no receipt, while one with it records `proved` and `unjudged`
**And** on this branch `prove-rows --per-hunk --json` exits 0 listing DW-steward-cursor-pilot-2026-11-30-1 and -2, and on the PR's final `HEAD` it exits 0 naming all eight Cursor-pilot gate rows; the full preflight journals the lane `ok`; DW-steward-cursor-pilot-2026-11-30-2 is resolved by the commit that also lands Story 157.1's rules 3 to 5; steward's suites pass

- **AC1 — The verb, the install rule and the receipt rule reach every case.** Expected: exit 0. Red first on the unchanged code, and the Spec Change Log names each red test.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_prove_row.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py src/shared/packages/pyforge-steward/tests/unit/test_preflight.py -q -rs
  ```

- **AC2 — The branch's own fixed rows are proved.** Expected: the first command exits 0; the second exits 0 (the report's `exit_code` is 0 and it lists both rows).

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp"
  pixi run -e pyforge-guild pyforge steward preflight prove-rows --per-hunk --json > "$HOME/.cache/pyforge-preflight-tmp/prove-rows-157-2.json"
  python3 -c "import json,os,sys; r=json.load(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/prove-rows-157-2.json'))); ids={x['row'] for x in r['rows']}; sys.exit(0 if r['exit_code']==0 and {'DW-steward-cursor-pilot-2026-11-30-1','DW-steward-cursor-pilot-2026-11-30-2'}<=ids else 1)"
  ```

- **AC2b — The closing proof, on the PR's final `HEAD` (review findings B2 and B3).** Run again after the last Story of the Phase 3 PR lands, before the push; the PR bar repeats it. Expected: the first command exits 0; the second exits 0 (the report's `exit_code` is 0 and it lists the eight rows).

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp"
  pixi run -e pyforge-guild pyforge steward preflight prove-rows --per-hunk --json > "$HOME/.cache/pyforge-preflight-tmp/prove-rows-phase3-final.json"
  python3 -c "import json,os,sys; r=json.load(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/prove-rows-phase3-final.json'))); ids={x['row'] for x in r['rows']}; want={f'DW-{s}-cursor-pilot-2026-11-30-{n}' for s in ('doctor','steward') for n in (1,2,3,4)}; sys.exit(0 if r['exit_code']==0 and want<=ids else 1)"
  ```

- **AC3 — The lane is in the preflight and resolves under pixi.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_pr_preflight_lanes_resolve_under_pixi.py -q
  ```

- **AC4 — A full run journals the lane green.** Expected: the first command exits 0; the second exits 0 (the journal's last record is green and full and holds the lane with `status` `ok`).

  ```bash
  TMPDIR=$HOME/.cache/pyforge-preflight-tmp PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
  python3 -c "import json,sys; r=json.loads(open('.steward/preflight-runs.jsonl').read().splitlines()[-1]); ok=any(l.get('task')=='preflight-prove-rows' and l.get('environment')=='pyforge-guild' and l.get('status')=='ok' for l in r.get('lanes',[])) or 'preflight-prove-rows@pyforge-guild' in r.get('lanes_covered',[]); sys.exit(0 if r.get('verdict')=='ok' and r.get('mode')=='full' and ok else 1)"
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
- Rows: closes DW-steward-cursor-pilot-2026-11-30-2, in the commit that also lands Story 157.1's rules 3 to 5.
- Audit: warden `spec-38-1-the-cursor-pilot-s-four-warden-fixes.md` § Audit, finding S2; the Phase 3 planning review of `5018d3cb6f`, findings B2, B3, C5 and C6.
- Rulings: D3 (the receipt), D14 (the revert-test), D30 (as amended by D37), D31, D35 (the per-hunk result blocks the full preflight and so the receipt), D41 (every hunk the lane does not judge is listed by path and counted in the receipt), D42 (CAP-186's render).
- Epic: Epic 157.
- Ledger key: `157-2-a-full-preflight-proves-every-fixed-row-the-branch-resolves-and-its-receipt-says-so`.
- Landing: the Phase 3 branch, one PR (D30, as amended by D37: the blocked Stories land later in their own PRs, so the eight gate rows do not wait on them); one writer at a time. AC2b runs again on the PR's final `HEAD`.
- The receipt's `unjudged` count: CAP-159's rendered shape names `proved` but not this count (D41 came after its render, and D42 does not cover CAP-159). Story 157.3 carries it in the shape; CAP-159's text follows at its next render.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entry of that date, the Cursor pilot audit (warden Story 38.1 § Audit) and the operator's rulings D30 and D31. Status `draft` until the Fable review passes it, then `ready-for-dev`; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. The install phase installs the station environments the range's rows run in (C6); every fixed row names a node per judged hunk (B3); AC2b proves the eight gate rows on the PR's final `HEAD` (B2); this Story's commit also lands Story 157.1's rules 3 to 5 and closes row -2 (C5); the lane lists, and the receipt counts, every `not-judged` hunk (D41); AC1 names its modules. Still `draft`.
