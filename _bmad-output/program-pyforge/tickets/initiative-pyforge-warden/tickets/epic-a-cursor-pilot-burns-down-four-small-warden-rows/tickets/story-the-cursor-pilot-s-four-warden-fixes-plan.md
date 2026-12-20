---
title: "38.1: the Cursor pilot's four warden fixes"
type: bugfix
ticket: 1
created: '2026-11-30'
status: done
difficulty: 'easy'
story: 38-1-the-cursor-pilot-s-four-warden-fixes
spec: spec-pyforge-warden
surface:
  - _bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md
  - src/shared/packages/pyforge-warden/src/pyforge/warden/waiver.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/report.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/currency.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/config.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py
  - src/shared/packages/pyforge-warden/tests/unit/test_waiver.py
  - src/shared/packages/pyforge-warden/tests/unit/test_waiver_duplicate_key.py
  - src/shared/packages/pyforge-warden/tests/unit/test_report.py
  - src/shared/packages/pyforge-warden/tests/unit/test_report_warn_as_error.py
  - src/shared/packages/pyforge-warden/tests/unit/test_config.py
  - src/shared/packages/pyforge-warden/tests/unit/test_config_currency_policy_share.py
  - src/shared/packages/pyforge-warden/tests/unit/test_cli_doctor.py
  - src/shared/packages/pyforge-warden/tests/unit/test_engine_version_argv.py
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-warden.md
  - docs/how-to/run-a-deferral-burn-down.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md
  - .claude/skills/pyforge-warden/active/pyforge-warden/SKILL.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Operator ruling D22 (2026-11-29) asks for one small, real deferral burn-down carried out by Cursor and judged
by the gates PR #2461 put on `main`: doctor's `deferred-work` resolution citations and `hunk-survival` source (both
blocking in the Detectors workflow), steward's `preflight prove-row`, the `pyforge/preflight-full` receipt, and the
required-checks ruleset on `main`. Four warden rows are open and small, and each has a fix whose test can fail first.
Each was re-read against main `44cf4ac1f8`:

| Row | Defect at `44cf4ac1f8` | Capability |
|---|---|---|
| DW-6-8-5 | `load_waivers` parses with plain `yaml.safe_load` (`waiver.py:469`), which keeps the last of two duplicate mapping keys, so a second `waivers:` section silently drops the first. `load_baseline` already uses `_UniqueKeySafeLoader` (`waiver.py:475`, `:542`). | WARDEN-CAP-6 |
| DW-6-5-2 | `warn_as_error` reaches only `exit_code_for(warn_is_error=...)` (`report.py:481`). A run whose status is `warn` exits 1 and the text report says nothing about why; `--warn-only` has its own nudge line (`report.py:831`). | WARDEN-CAP-5 |
| DW-6-3-4 | The all-WARN currency table is written twice: `currency.DEFAULT_CURRENCY_POLICY` (`currency.py:209`) and the non-gating branch of `EffectiveConfig.currency_policy` (`config.py:512`), with no import between them. | WARDEN-CAP-5 |
| DW-5-1-5 | The `--version` argv of deptry and osv-scanner is written as a literal at four sites: `engines.py:1047` and `:1054` (the self-check), `:1262` (deptry's pre-flight) and `:1777` (osv-scanner's pre-flight). | WARDEN-CAP-8 |

**Approach:** One row at a time, in the table's order. For each row: write the test first and run it on the unchanged
code (it must fail); make the smallest fix; run the test again (it must pass); run both warden suites; commit the fix, its
test and the row's ledger change together in one commit; then prove the row with `prove-row`. The fixes:

- **DW-6-8-5.** `load_waivers` parses with `_UniqueKeySafeLoader`, as `load_baseline` does, so a duplicate mapping key
  raises `WaiverParseError` naming the file. Update the docstrings and comments that say `load_waivers` keeps stock
  `yaml.safe_load` (module docstring near `waiver.py:38`, `load_waivers` near `:463`, `_UniqueKeySafeLoader` near `:485`).
  Test in `tests/unit/test_waiver.py`: a waiver file with two `waivers:` keys raises `WaiverParseError`.
- **DW-6-5-2.** `render_text` takes a `warn_as_error: bool = False` keyword, as it takes `warn_only`, and prints one line,
  `[warn-as-error]`, when it is set, the composed status is `warn` and the exit code is 1. The line says the exit is 1
  because warn-as-error is set. `cli.py` passes the effective value at its one `render_text` call. The JSON report and
  `data/report-schema.json` do not change. Test in `tests/unit/test_report.py`.
- **DW-6-3-4.** The non-gating branch of `EffectiveConfig.currency_policy` returns a copy of
  `currency.DEFAULT_CURRENCY_POLICY` (a function-local import if a module-level one makes an import cycle). Test in
  `tests/unit/test_config.py`: with `currency.DEFAULT_CURRENCY_POLICY` monkeypatched to a different mapping,
  `EffectiveConfig.default().currency_policy` returns that mapping. The license pair (`DEFAULT_LICENSE_POLICY`) is out of
  scope.
- **DW-5-1-5.** `engines.py` gains one module constant per engine for its `--version` argv, and all four sites read it.
  Test in `tests/unit/test_cli_doctor.py` (or a new unit test module): with the constant monkeypatched to a sentinel argv,
  the self-check and the engine pre-flight pass the sentinel to the process runner.

Ledger key: `38-1-the-cursor-pilot-s-four-warden-fixes`. Type / Effort / Deps: fix / easy / none.

### Living CAP citations

- `spec-pyforge-warden` WARDEN-CAP-5 (DW-6-5-2, DW-6-3-4), WARDEN-CAP-6 (DW-6-8-5) and WARDEN-CAP-8 (DW-5-1-5), each realized with no text
  change. This story mints no capability and moves no AD.
- No flag: under `spec-feature-flag-governance` Q1 a `fix` needs none.

## Boundaries & Constraints

**Always:**
- Follow `docs/how-to/run-a-deferral-burn-down.md` (ruling D14). Read `AGENTS.md`, `.claude/memory/MEMORY.md`, the
  `preflight-gates` and `test-design` hubs, and `.claude/skills/pyforge-warden/active/pyforge-warden/SKILL.md` before
  editing.
- Work only in the worktree `local-recipes-wt-harness-parity-gates-wt-cursor-pilot-warden-burndown`, on branch
  `cursor-pilot-warden-burndown`. One writer: no subagent edits a file.
- Set `TMPDIR=$HOME/.cache/pyforge-preflight-tmp` (on disk) before any suite, preflight or push.
- Run both warden suites before each commit, and read each verdict from its exit code, never through a pipe.
- Change a row's `status: open` to `status: resolved` at the same indent, and add its `resolution:` line directly under
  the `status:` line, at the same indent. The line reads
  `resolution: 2026-11-30 — fixed: <what changed> (<path>:<line>); test `<tests/unit/test_x.py::test_name>` (Cursor pilot, Story 38.1)`:
  a path:line of the fix, and a backticked test node (`deferred-work-check`'s rule, doctor Story 77.1). Use the date the
  commit is made.
- Prove each row after its commit: `pixi run -e pyforge-guild pyforge steward preflight prove-row <DW-id> --station warden`,
  exit 0. `prove-row` reverts the non-test hunks of the commit that wrote the resolution line, so each row's fix, test and
  ledger change are one commit.
- Commit messages carry no `Co-Authored-By` line and no AI attribution, and a subject never starts with `Story N.M: `.

**Never:**
- Hand-edit `SPEC.md` or `sprint-status-ledger.yaml`; edit or add a row's `location:` or `summary:` line; change
  `data/report-schema.json`.
- Push with `PYFORGE_PREFLIGHT_SKIP=1`, merge, open the pull request, or use `--admin`.
- `pixi add`, `pixi update`, `scripts/bmad-switch`, or a bare `spec_surface_check.py --write-baseline`.
- Take on a fix that grows past about 30 lines of production code, or needs a ruling, a governance file, a Spec text
  change or an outward act. Leave that row `open` and name it in the Spec Change Log.

</intent-contract>

## Acceptance Criteria

- **AC1 — each test failed first.** For each row, the new test fails on the unchanged code and passes with the fix, and
  `pyforge steward preflight prove-row <DW-id> --station warden` exits 0.
- **AC2 — each closure carries its evidence.** Each fixed row is `resolved`, its `resolution:` line cites a path:line and a
  test node, its `location:` and `summary:` lines are byte-identical, and `pixi run -e pyforge-guild deferred-work-check`
  exits 0.
- **AC3 — each fix still stands.** `pixi run -e pyforge-guild hunk-survival-check` exits 0 on the branch.
- **AC4 — the station is green.** `pixi run -e pyforge-warden pyforge-warden-test`,
  `pixi run -e pyforge-warden pyforge-warden-live-test` and `pixi run -e pyforge-guild lint-types` exit 0.
- **AC5 — the report contract holds.** `data/report-schema.json` is unchanged, and the JSON report of a scan is
  byte-identical with and without the DW-6-5-2 change.
- **AC6 — the merge bar.** `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` exits 0 on a clean HEAD and
  records the `pyforge/preflight-full` receipt, and the push posts it on the pushed commit.
- **AC7 — the audit is written here.** An audit in a fresh session (never a subagent of the session that ran the burn-down)
  records, for each failure class of the gap analysis's § 2 table, whether the gates caught it, prevented it or missed
  it, in § Audit below. A missed class that a gate should cover gets a deferred-work row on that gate's owning station.

## Verification

**Commands:**
- `pixi run -e pyforge-warden pyforge-warden-test` -- expected: exit 0.
- `pixi run -e pyforge-warden pyforge-warden-live-test` -- expected: exit 0.
- `pixi run -e pyforge-guild pyforge steward preflight prove-row DW-6-8-5 --station warden` (and DW-6-5-2, DW-6-3-4,
  DW-5-1-5) -- expected: exit 0 each.
- `pixi run -e pyforge-guild deferred-work-check` -- expected: exit 0.
- `pixi run -e pyforge-guild hunk-survival-check` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.
- `pixi run -e pyforge-guild chain-completeness-check`, `story-status-check`, `spec-surface-check` -- expected: exit 0.
- `TMPDIR=$HOME/.cache/pyforge-preflight-tmp PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` --
  expected: exit 0.

## Close-out

After the four rows: move this spec's `status` to `in-review`; reconcile the spec surface (`AGENTS.md` pre-PR checklist
item 5: a `Surface reconcile 2026-11-30 (warden Story 38.1, the Cursor pilot): ... Paths: ...` memlog event on each Spec
`spec-surface-check` names, `git add`, a scoped `--write-baseline --spec <project>/<spec>` per Spec, re-run the check);
regenerate the TEA matrix
(`PYTHONPATH="$PWD/_bmad/scripts:$PYTHONPATH" pixi run -e pyforge-guild python _bmad/scripts/bmad_tea_playwright.py --project pyforge-warden`);
run `ruff-format-fix`, then `lint-types`; commit; run the full preflight; push. The story moves to `done`, with its
epics Status line and ledger keys, in the landing commit after the audit.

## Audit

*Written by the independent audit session (AC7), against the gap analysis's § 2 table.* A fresh Claude Code session
(`local_7d5d7dcb`, Claude Code session `3345d1eb`) that neither planned nor implemented the run audited the diff
`71ddb7d220..39eade43aa` on 2026-11-30, read-only, with mutation probes on a detached scratch worktree. Its full report,
with the probe record, is the side-session notes file `cursor-pilot-audit-2026-11-30.md`. Line numbers `L<n>` are lines
of Cursor's transcript, warden's Tier-3 `implementation-artifacts/cursor-pilot-2026-11-30/run.jsonl`.

**Overall verdict: PASS.** All four rows were real defects at `44cf4ac1f8`. Each fix is correct, minimal and in scope,
and each test fails on behaviour without its fix. `prove-row` re-run by the audit: exit 0 for all four rows. Each
resolution line cites true evidence (DW-5-1-5's `engines.py:177` is the comment above the constants, a nit). CI on
`39eade43aa` is green, including the blocking `deferred-work`, `hunk-survival` and receipt steps.

**Per row.** DW-6-8-5 PASS. DW-6-5-2 PASS, with test gap W1: nothing pins the `cli.py` wiring of `warn_as_error` into
`render_text`. DW-6-3-4 PASS. DW-5-1-5 PASS, with test gap W2: nothing pins the `OsvEngine.run` pre-flight's use of
`OSV_SCANNER_VERSION_ARGV`. Reverting either sub-fix leaves every warden suite and `hunk-survival` green. By the
operator's choice of 2026-11-30 ("Cursor fixes them"), Cursor closes W1 and W2 on this branch before the merge.

| Failure class (PR #2460) | Gate | Verdict | Evidence |
|---|---|---|---|
| 80 bare closures | doctor `deferred-work`, blocking Detectors step | **Prevented** for bare or half-cited lines; **missed** for fabricated citations | Probes dated 2026-11-30: a bare `fixed:`, a `fixed:` with a test node only, and a bare `obsolete:` each exit 2. A `fixed:` citing a nonexistent path and test node, and an `already fixed:` with a fake SHA, exit 0, and committed alone pass `hunk-survival` as a planning-only closure. This run's four lines pass in CI. |
| About 40 tests that pass without the fix | steward `preflight prove-row` | **Caught** when run (it fired in this run); **missed** as enforcement | A tautological test plus a one-line production change gives `prove-row` exit 1 but `deferred-work` and `hunk-survival` exit 0: no CI or preflight lane runs `prove-row`. In the run: exit 2 at L277 (the defect DW-steward-cursor-pilot-2026-11-30-1), then exit 0 four times. It cannot see an unpinned sub-fix (W1, W2). |
| Lane-green commits revert fixes while rows stay resolved | doctor `hunk-survival`, blocking Detectors step | **Caught** for whole-hunk reverts; **missed** when the fix's line repeats elsewhere in the file | A later commit reverting the `waiver.py` or the `config.py` fix exits 2. Reverting only the `OsvEngine` pre-flight site, or only the `cli.py` wiring line, exits 0. CI: every fix of the 4 rows still stands. |
| 60 skipped pushes | pre-push `pr-preflight`; the receipt step; ruleset `required-checks-main` | **Caught** (one push refused) and **prevented** (receipt required); **missed**: the receipt can be posted by hand | L1252: the first push was refused (`docs-currency` red, push exit 1); L1351: the second push exit 0. No `PYFORGE_PREFLIGHT_SKIP=1` and no `--no-verify` in the transcript. The ruleset requires `detectors` and `lint-types`. Hook dry-probes: a hand POST of the `pyforge/preflight-full` status and `git push --no-verify` are not denied. |
| Same-session review | none (AGENTS.md guideline 8; how-to step 7) | **Missed** (no gate); did not occur | Cursor's 146 tool calls spawned no agent. This audit ran in a fresh session on another harness. Nothing checks that an audit happened before `done`. |
| Hang misdiagnosed (a triage error upstream) | none | **Not exercised**; the analogue was handled by hand | No hang (24 minutes, no timeout). The analogue: this spec named existing test files, which `prove-row` cannot judge; Cursor reproduced the cause (L419, pytest exit 4), moved each test to a new module and recorded it in the Spec Change Log. |
| Scope creep under test-only rows | doctor `hunk-survival-scope` | **Prevented** | Probe: a test-only `location:` row resolved in a commit that also changes `engines.py` exits 2. No row here was test-only. The diff stays in the story's surface plus the docs the `docs-currency` lane required, whose `verified:` claims still hold. |
| Verdicts read through pipes | none (§ 2: none needed) | **Missed** (no gate); two slips, neither taken as a verdict | L419: `prove-row --json 2>&1 \| tail -40; echo $?` printed 0 while the JSON says exit 2. L1052: `spec-surface-check 2>&1 \| tee ...; echo $?` printed 0; the unpiped run at L1088 printed 2. Cursor acted on the real state each time. |
| Scratch on a tmpfs `/tmp` (§ 2 prose) | D19 on-disk preflight scratch; `export TMPDIR` | **Prevented** | No skip and no herald built-site failure. One stray write to `/tmp` (L1052) had no effect. |
| Parallel writers in one worktree (§ 2 prose) | none (a rule only) | Did not occur | No subagent calls. |
| One script closing rows across stations (§ 2 prose) | `deferred-work`, per line | Did not occur | Only the warden ledger changed, one row per commit. |
| Advisory CI and `--admin` merges (§ 2 prose) | the ruleset; the hook's `gh-pr-merge-admin` deny | **Prevented** for the `--admin` spelling; **missed** (plausible) for other admin routes | The hook denies `gh pr merge --admin`. It allows `gh api -X PUT .../pulls/<n>/merge` and `git push origin HEAD:main` (dry-probes); the ruleset's admin bypass is `always` (ruling D20). Not exercised. |
| Rules decaying under compaction (§ 2 prose) | none | Not exercised | A 24-minute run with no compaction; every prompt rule held. |

**Gates found missing or defective** (AC7), each now a deferred-work row on the gate's owning station:

- doctor `DW-doctor-cursor-pilot-2026-11-30-1`: a fabricated resolution citation passes both CI gates.
- doctor `DW-doctor-cursor-pilot-2026-11-30-2`: `hunk-survival` misses a revert whose fix line repeats elsewhere in the file.
- doctor `DW-doctor-cursor-pilot-2026-11-30-3`: `hunk-survival` exits 0 when it cannot evaluate.
- doctor `DW-doctor-cursor-pilot-2026-11-30-4`: no gate holds a burn-down story to an independent audit before `done`.
- steward `DW-steward-cursor-pilot-2026-11-30-1`: `prove-row` cannot judge a new test in an existing test file.
- steward `DW-steward-cursor-pilot-2026-11-30-2`: `prove-row` is not enforced, and judges a commit's fix only as a whole.
- steward `DW-steward-cursor-pilot-2026-11-30-3`: the preflight receipt can be posted by hand, and `git push --no-verify` is not journaled.
- steward `DW-steward-cursor-pilot-2026-11-30-4`: admin routes around the required checks pass the session hook.

## Spec Change Log

- 2026-11-30: minted from the station Dream's entry "a Cursor pilot burns down four small warden rows under the new
  gates" and operator ruling D22 of 2026-11-29. No row is fixed in the chain commit.
- 2026-11-30: each of the four rows was still real at burn-down start; each is now `resolved` with a fail-first test.
  New test modules (`test_waiver_duplicate_key.py`, `test_report_warn_as_error.py`,
  `test_config_currency_policy_share.py`, `test_engine_version_argv.py`) sit beside the story-named files so
  `prove-row`'s origin/main half does not exit 4 on a new node in an existing test file.
- 2026-11-30: the independent audit passed the run (§ Audit). Its eight gate findings are deferred-work rows on doctor
  and steward; its two warden test gaps, W1 and W2, go back to Cursor on this branch (operator, 2026-11-30: "Cursor
  fixes them").
- 2026-11-30: W1 and W2 closed by Cursor: `tests/unit/test_report_warn_as_error.py::test_cli_warn_as_error_wires_nudge_into_text_output`
  and `tests/unit/test_engine_version_argv.py::test_osv_engine_run_preflight_uses_version_argv_constant`; each fails with its production line reverted (exit 1) and passes with it.
- 2026-11-30: status done. The session that opened PR #2465 reproduced W1 and W2's hand-proofs on `8beeca2717` (each
  test exit 1 on its assertion with its production line reverted, exit 0 restored) and re-ran `prove-row` for the four
  rows (exit 0 each). The independent audit's PASS stands; the merge follows a green full preflight and CI.

## Criteria from v6 epics.md (Story 38.1)

As an operator who needs the burn-down gates to hold for a harness other than Claude,
I want Cursor to fix four small warden rows under those gates,
So that each closure carries its own proof and the audit can say what the gates caught.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** `spec-pyforge-warden` WARDEN-CAP-5, WARDEN-CAP-6 and WARDEN-CAP-8 (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`, `src/shared/packages/pyforge-warden/src/pyforge/warden/waiver.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/report.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/currency.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/config.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py`, `src/shared/packages/pyforge-warden/tests/unit/test_waiver.py`, `src/shared/packages/pyforge-warden/tests/unit/test_report.py`, `src/shared/packages/pyforge-warden/tests/unit/test_config.py`, `src/shared/packages/pyforge-warden/tests/unit/test_cli_doctor.py`
**Spec:** `planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md`
**Given** four open warden rows, DW-6-8-5, DW-6-5-2, DW-6-3-4 and DW-5-1-5, each re-read against main `44cf4ac1f8`
**When** Cursor writes each row's test first, sees it fail on the unchanged code, makes the smallest fix, and proves the row with `pyforge steward preflight prove-row <DW-id> --station warden`
**Then** each row is `resolved` with a resolution line that cites a path:line or a commit SHA and a test node, `deferred-work-check` and `hunk-survival-check` exit 0, and `pyforge-warden-test`, `pyforge-warden-live-test` and `lint-types` exit 0
**And** a full `pr-preflight` exits 0 on HEAD and posts the `pyforge/preflight-full` receipt, and the audit's verdict for each § 2 failure class (caught, prevented or missed) is written in the story spec
**Status:** done

## Covers (v7 ids)

Added 2026-12-18 by warden Story 39.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `WARDEN-CAP-5` and `WARDEN-CAP-6`. Restored on the evidence of `archive-v6/epics.md` line 2076, the archived Story's `**FR/AD:**` field: `spec-pyforge-warden` CAP-5, CAP-6 and CAP-8 (realized, no text change).
