---
title: "4.5: A repeated --platform keeps every value"
type: bugfix
ticket: 5
created: '2026-11-01'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/archive-v6/epics.md
  - docs/dreams/pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/egm-audit-2026-11-01.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-bind-environments-into-lockfiles/tickets/story-mason-environment-lock-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-bind-environments-into-lockfiles/tickets/story-mason-environment-check-plan.md
  - src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py
  - src/shared/packages/pyforge-mason/src/pyforge/mason/environment.py
  - .claude/skills/mason-environment/SKILL.md
deferred: []
---

<intent-contract>

## Intent

**Problem:** MASON-CAP-4's success (`SPEC.md`, "platform targeting is repeatable"), FR-27 in the PRD and Story 19.3's AC
all call `--platform` repeatable. `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py` registers it on
`environment lock` (`:890-896`) and `environment check` (`:935-943`) as a plain store. A second `--platform`
overwrites the first with no warning, and `environment.lock` / `environment.check`
(`src/shared/packages/pyforge-mason/src/pyforge/mason/environment.py:129-130`, `:179-180`) split the one value that
survives. So `--platform linux-64 --platform osx-arm64` locks `osx-arm64` alone. Story 4.3's spec chose a single
comma-separated value on purpose (`spec-4-3-mason-environment-lock.md:39-41`, Design Notes `:241-244`), to match
`ship --to`; the contract text was never brought in line, and nothing refuses the repeated form.

The same file has the twin defect on an outward verb: `package ship --to` (`cli.py:507-513`) is also a plain store, so
a repeated `--to` silently drops every target but the last.

Found by the EGM fleet audit of 2026-11-01 (marshal Story 113.7): **MAS-D-R4** (the contract says repeatable, the CLI
takes one comma-separated value) and **MAS-D-C3** (a repeated flag silently keeps only the last value), cluster
`mason-c07-platform-repeat`. Residue:
`_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/egm-audit-2026-11-01.md`.

**Approach:** honour the contract as written. `--platform` accepts both forms, a repeated flag and comma-split values,
so MASON-CAP-4, FR-27 and Story 19.3 hold without a re-derive and the PRD is not edited (the cluster's decision; its memlog
event is the landing PR's, never this story's).

- `environment lock` and `environment check` register `--platform` with `action="append"`. `cli.py` flattens every
  value's comma-split tokens, in the order given, before it calls `environment.lock` / `environment.check`. The
  flattening may live in `environment.py` instead, if the implementer keeps one parser for both verbs.
- `package ship --to`, and the `package --ship` alias that shares `_add_ship_flags` (`cli.py:437`, `:837`, `:848`),
  refuse a second occurrence with a usage error (exit 2, `EXIT_USAGE`). A repeated flag never widens or narrows an
  outward ship.

Ledger key: `4-5-a-repeated-platform-keeps-every-value`.
Ledger status at mint: `backlog`.
Type / Effort / Deps: fix / S / —.
Mode: in the EGM landing PR (marshal Story 113.7).

### Living CAP citations

- `spec-pyforge-mason` MASON-CAP-4 (`mason environment`, dependency binding): "platform targeting is repeatable and the
  engine's default is reported when none is given". This story makes the CLI meet it.
- FR-27 (the epic's FR range FR-25 to FR-29). No FR moves.
- No new CAP. `spec-feature-flag-governance` FTFLAG-CAP-1, Q1: a `fix` carries no flag.
- AD-6: the solve stays conda-lock's; Mason only passes the platform list through.

## Acceptance Criteria

1. **The repeated form keeps every value.** Given `pyforge mason environment lock <manifest> --output <path>
   --platform linux-64 --platform osx-arm64`, When it runs, Then the engine receives `linux-64` and `osx-arm64`, in that
   order, and the rendered output and JSON envelope name both.
2. **The comma form is unchanged.** Given `--platform linux-64,osx-arm64`, When it runs, Then the engine receives the same
   two platforms as AC 1. A mix (`--platform linux-64,osx-arm64 --platform win-64`) gives all three, in order.
3. **`check` matches `lock`.** ACs 1 and 2 hold for `pyforge mason environment check <manifest> --lockfile <path>`, through
   one flattening rule.
4. **Defaults hold.** Given no `--platform`, When either verb runs, Then Mason passes no platform list and conda-lock's
   own default applies and is reported, as today. Empty tokens (`--platform linux-64,,`) are still dropped.
5. **A repeated `--to` is refused.** Given `pyforge mason package ship --to pypi-test --to pypi` (or a repeated targets
   flag on the `package --ship` alias), When it runs, Then it exits 2 with a usage error naming the flag, and nothing is
   built, checked or shipped. A single `--to pypi-test,pypi` still targets both.
6. **Red first.** The tests for ACs 1, 2, 3 and 5 in
   `src/shared/packages/pyforge-mason/tests/unit/test_cli.py` fail against `main`'s `cli.py` and pass with the fix.
   Existing tests that pinned the single-store shape
   (`test_environment_lock_passes_platform_flag_through_unparsed`,
   `test_environment_check_passes_platform_flag_through_unparsed`) are updated to the flattened contract, never
   skipped.
7. **Docs follow behaviour.** Both `--platform` help strings name the two forms.
   `.claude/skills/mason-environment/SKILL.md` (`:41-52`) changes only if its wording no longer matches; the station
   skill under `.claude/skills/pyforge-mason/` changes only through `skf-update-skill`, never by hand. Story 4.3's
   spec gets one dated Change Log line; its body is not rewritten.
8. **Green.** `pixi run --frozen -e pyforge-mason pyforge-mason-test` passes, and
   `pixi run --frozen -e pyforge-mason pyforge-mason-coverage-gate` holds the touched-module floor.

## Boundaries & Constraints

**Always:**

- Read every verdict from the exit code, never through a pipe.
- Keep the solve in conda-lock (AD-6): Mason adds no platform vocabulary and validates no platform name.
- After `git add`, stamp `spec-pyforge-mason` and `spec-pyforge-core` (co-governor of every station's `src/`), one
  `--spec` each, after a memlog entry on each names the paths.

**Never:**

- Edit the PRD, re-derive MASON-CAP-4, or hand-edit any `SPEC.md` or `sprint-status-ledger.yaml`.
- Append a repeated `--to`: an outward ship takes its targets from one flag only.
- Change `--output`'s required shape or any other verb's flags.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| repeated flag | `--platform linux-64 --platform osx-arm64` | both platforms, in order | — |
| comma form | `--platform linux-64,osx-arm64` | both platforms, in order | — |
| mixed | `--platform linux-64,osx-arm64 --platform win-64` | three platforms, in order | — |
| empty tokens | `--platform linux-64,,` | `linux-64` only | dropped, as today |
| no flag | (none) | conda-lock's default, reported | as today |
| repeated `--to` | `--to pypi-test --to pypi` | exit 2, usage error naming `--to` | nothing built or shipped |
| single `--to`, two targets | `--to pypi-test,pypi` | both targets | as today |

</intent-contract>

## Binding

- Parent capability: `spec-pyforge-mason` MASON-CAP-4 (`mason environment`: dependency binding), FR-27. A fix, no new CAP.

Parent: MASON-CAP-4

- Dream: `docs/dreams/pyforge-mason.md` § Realization log, the 2026-11-01 entry (the EGM fleet audit).
- Audit findings carried: MAS-D-R4, MAS-D-C3 (cluster `mason-c07-platform-repeat`); residue
  `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/egm-audit-2026-11-01.md`.
- Epic: Epic 4 (Bind environments into lockfiles), done; a new not-done story reopens it (doctor Story 41.5).
- Ledger key: `4-5-a-repeated-platform-keeps-every-value`.
- Deps: —.
- Surface: `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py`,
  `src/shared/packages/pyforge-mason/src/pyforge/mason/environment.py` (only if the flattening lives there),
  `src/shared/packages/pyforge-mason/tests/unit/test_cli.py`,
  `src/shared/packages/pyforge-mason/tests/unit/test_environment.py` (only with `environment.py`),
  `.claude/skills/mason-environment/SKILL.md` (only if its wording changes), `.claude/skills/pyforge-mason/**` (only
  through `skf-update-skill`), `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-bind-environments-into-lockfiles/tickets/story-mason-environment-lock-plan.md`
  (one Change Log line).
- Flag: none (a fix; `spec-feature-flag-governance` FTFLAG-CAP-1, Q1).
- Minted 2026-11-01 by marshal Story 113.7's landing PR, on the operator's acceptance of the audit's recommendations.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-mason pyforge-mason-test` — expected: pass (the station's `verify_commands`).
- `pixi run --frozen -e pyforge-mason pytest src/shared/packages/pyforge-mason/tests/unit/test_cli.py -q` — expected:
  pass, with the new repeated-`--platform` and repeated-`--to` tests among them.
- `pixi run --frozen -e pyforge-mason pytest src/shared/packages/pyforge-mason/tests/unit/test_environment.py -q` —
  expected: pass.
- `pixi run --frozen -e pyforge-mason pyforge-mason-coverage-gate` — expected: exit 0.

**Manual checks:**

- The red-first run (AC 6): the new tests against `git show origin/main:src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py`
  fail, and pass on the branch.
- `pixi run -e pyforge-guild spec-surface-check` — expected: exit 0 after the scoped stamps.

## Auto Run Result

Status: done

Summary: implemented 2026-11-01 in the EGM landing worktree (branch `egm-audit-2026-11`), uncommitted; the session
owner commits, stamps and lands it.

### Dev notes

What changed:

- `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py`:
  - `environment lock` and `environment check` register `--platform` with `action="append"`.
  - New `_join_platform_flags()` joins the values, in the order given, into the one comma-separated string
    `environment.lock()` / `environment.check()` already split, strip and empty-drop. One flattening rule serves
    both verbs, and `environment.py` is unchanged. No flag stays `None`, so the engine gets `platforms=()` and
    conda-lock's default applies.
  - New `_StoreOnceAction` backs `package ship --to` and the `package --ship` alias. A second occurrence raises
    `argparse.ArgumentError` ("argument --to: may be given only once -- ..."), which is exit 2 (`EXIT_USAGE`) at parse
    time, before any build, check or ship. A single `--to pypi-test,pypi` still targets both.
  - Help strings: both `--platform` argument helps name the repeated and comma forms, and the two verb help constants
    say "repeatable and/or comma-separated". The `--to` / `--ship` helps say "give the flag once".
  - The registration comments that recorded the single-store choice now describe the new behaviour.
- `src/shared/packages/pyforge-mason/tests/unit/test_cli.py`:
  - `test_environment_lock_passes_platform_flag_through_unparsed` and
    `test_environment_check_passes_platform_flag_through_unparsed` keep their names. Each is now parametrized over the
    comma, repeated and mixed forms and asserts the joined string (AC 6: updated, not skipped).
  - `test_environment_engine_receives_every_platform_in_order` is new. It covers lock and check × repeated, comma,
    mixed, order-kept, empty-tokens and no-flag. Only the conda-lock adapter is mocked, at
    `pyforge.mason.environment.condalock.*`, and the test asserts both the engine's `platforms` tuple and the JSON
    envelope (ACs 1-4).
  - `test_environment_text_output_names_every_repeated_platform` is new and covers lock and check text output (AC 1).
  - `test_package_ship_repeated_targets_flag_is_a_usage_error` is new. It covers `--to`, `--to` with `--yes`,
    `--to=`, the `--ship` alias, and the `--ship` alias with `--yes`. Each case expects exit 2, `argument <flag>:` on
    stderr, and no call to ship or build (AC 5).
  - `test_package_ship_single_targets_flag_still_names_every_target` is new and covers `--to` and `--ship` (AC 5).
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-bind-environments-into-lockfiles/tickets/story-mason-environment-lock-plan.md`: one dated Spec
  Change Log line. The body is untouched (AC 7).
- `.claude/skills/mason-environment/SKILL.md` is unchanged. Its `--platform` wording ("comma-separated platforms")
  still holds, because the comma form is unchanged. `.claude/skills/pyforge-mason/**` is unchanged: its grammar text
  `[--platform PLATFORMS]` / `--to TARGETS` still holds. Its `[SRC:cli.py:Lnnn]` anchors after line 435 have shifted
  by about 30 lines. That is a refresh for `skf-update-skill`, never a hand edit. The range-only meta-test
  (`test_skf_mason_skill.py`) stays green.
- Memlog: one surface-reconcile event appended to `../../../.memlog.md` naming `cli.py` and `test_cli.py`.
  MASON-CAP-4's success line is unchanged, so no second event was added. The `spec-pyforge-core` memlog entry and both
  scoped stamps are left to the session owner, per the run's rules.

Commands (each verdict read from `$?`):

- Red first (AC 6): `pixi run --frozen -e pyforge-mason pytest src/shared/packages/pyforge-mason/tests/unit/test_cli.py
  -q -k "platform or repeated_targets or single_targets"` was run against the unchanged `cli.py`. It exited 1 with
  17 failed and 12 passed. The 17 failures are the repeated, mixed and order-kept platform cases and every repeated
  targets-flag case. The comma, empty-token and no-flag cases passed as regression guards. The worktree `cli.py`
  equalled `origin/main`'s (`git diff --quiet origin/main HEAD -- cli.py` exit 0).
- `pixi run --frozen -e pyforge-mason pytest src/shared/packages/pyforge-mason/tests/unit/test_cli.py -q` exited 0
  (315 passed).
- `pixi run --frozen -e pyforge-mason pytest src/shared/packages/pyforge-mason/tests/unit/test_environment.py -q`
  exited 0 (23 passed).
- `pixi run --frozen -e pyforge-mason pyforge-mason-test` exited 0 (1645 + 2 + 12 passed).
- `pixi run --frozen -e pyforge-mason pyforge-mason-coverage-gate` exited 0. Nothing is committed yet, so it saw no
  touched module. The same gate over the touched paths, `python scripts/coverage_gates_ci.py --paths-file <cli.py,
  test_cli.py> --suites unit --report .steward/coverage/mason-unit.json` with `COVERAGE_GATES_STATIONS=mason`,
  exited 0 with `pyforge.mason.cli` ≥ 80%.
- ruff check, run from the package dir with the pyforge-guild `ruff` binary on `cli.py` and `test_cli.py`, exited 0.
  ruff format --check on the same files exited 0. The `ruff` pixi task is the `lint_types.py` wrapper and takes no
  file arguments, and pyforge-mason has no ruff.
- mypy, as `lint_types.py`'s slice (`mypy --cache-dir .mypy_cache/pyforge-guild -p pyforge.mason` from the
  package dir, pyforge-guild binary), exited 0 with no issues in 23 files.
- `pixi run --frozen -e pyforge-guild spec-surface-check` exited 0. It is read-only, and no stamp was taken.

## Spec Change Log

- 2026-11-01: minted from the EGM fleet audit (marshal Story 113.7), findings MAS-D-R4 and MAS-D-C3, cluster
  `mason-c07-platform-repeat`; fix under `spec-pyforge-mason` MASON-CAP-4, no new CAP, no flag.

## Review Triage Log

### 2026-11-01 — Review pass (reviewer: independent session)

- Verdict: **pass**. Every AC holds, with evidence observed in this review. Failures: none.
- What was checked (every verdict read from the exit code):
  - ACs 1-4: `git diff HEAD` of `cli.py`. Both `environment lock` and `environment check` register `--platform`
    with `action="append"`. `_join_platform_flags` joins the values, in order, into the one comma string that
    `environment.py` already splits. A missing flag stays `None`. `test_environment_engine_receives_every_platform_in_order`
    covers lock and check across the repeated, comma, mixed, order-kept, empty-token and no-flag forms. It mocks
    only the conda-lock adapter and asserts both the engine's `platforms` tuple and the JSON envelope.
    `test_environment_text_output_names_every_repeated_platform` covers the rendered text.
  - AC 5: `_StoreOnceAction` backs `--to` and the `--ship` alias. Run by hand,
    `pyforge mason package ship --to pypi-test --to pypi` and `pyforge mason package --ship pypi-test --ship pypi`
    each exited 2 with `argument --to:` or `argument --ship:` respectively. The tests assert that nothing is built or
    shipped, and that a single `--to pypi-test,pypi` still names both targets.
  - AC 6 (red first): `head_cli.py` (HEAD's `cli.py`, which equals origin/main: `git diff --quiet` exit 0) was loaded
    in place of the worktree module through a scratch pytest plugin. `test_cli.py -k "platform or repeated_targets or
    single_targets"` exited 1, with 17 failed and 12 passed. Every repeated, mixed and order-kept platform case and
    every repeated-targets case failed. The comma, empty-token and no-flag cases passed and act as regression guards.
    The two tests that pinned the single-store shape were parametrized to the new contract, not skipped.
  - AC 7: `environment lock --help` was read. Both `--platform` helps and both verb help constants name the repeated
    form and the comma form. Story 4.3's spec gained one dated Change Log line, and its body is untouched.
    `.claude/skills/mason-environment/SKILL.md` still says "comma-separated", which is still true, and it is
    unchanged. `.claude/skills/pyforge-mason/**` is untouched.
  - AC 8: `pyforge-mason-test` exit 0 (1656 + 2 + 12 passed). `test_cli.py` exit 0 (315 passed).
    `test_environment.py` exit 0 (23 passed). `pyforge-mason-coverage-gate` exited 0 but saw no touched module,
    because nothing is committed. The same gate was then run over `cli.py` and `test_cli.py`
    (`COVERAGE_GATES_STATIONS=mason … --paths-file`) and exited 0, with `pyforge.mason.cli` at 99%.
  - Lint and types: `ruff check` and `ruff format --check` on `cli.py` and `test_cli.py` (package config) exit 0.
    `mypy -p pyforge.mason` exit 0. `spec-surface-check` (read-only) exit 0.
  - Regressions: no caller outside `cli.py` passes `--platform`, `--to` or `--ship` (grep of `src/shared/packages`,
    `django-mason` and `src/platform`). No doc captures the old help text.
- Left to the session owner. These are landing steps, not failures of this story:
  - the `spec-pyforge-core` memlog entry;
  - the scoped stamps of `spec-pyforge-mason` and `spec-pyforge-core`, after `git add`;
  - the ledger promotion through the Tier-3 feed and `sprint-ledger-sync`.
- Follow-up: the station skill's `[SRC:cli.py:Lnnn]` anchors past line 435 (`L530`, `L583`, `L1106`, `L1119`,
  `L1510`) now sit about 30-57 lines early. Refresh them through `skf-update-skill` when the skill is next
  regenerated. They must never be hand-edited (AC 7).

## Criteria from v6 epics.md (Story 4.5)

As a user locking or checking an environment for several platforms,
I want `--platform` to keep every value I pass, repeated or comma-separated, and a repeated `package ship --to` refused,
So that a lock never silently covers fewer platforms than I named, and an outward ship never targets fewer than I meant.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason MASON-CAP-4 (FR-27); a fix, no new CAP; AD-6
**Flag:** none (a fix carries no flag, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py` (the `environment lock` and `environment check`
`--platform` registrations, and the ship targets flag in `_add_ship_flags`);
`src/shared/packages/pyforge-mason/src/pyforge/mason/environment.py` (only if the token flattening lives there);
`src/shared/packages/pyforge-mason/tests/unit/test_cli.py`; `src/shared/packages/pyforge-mason/tests/unit/test_environment.py`
(only with `environment.py`); `.claude/skills/mason-environment/SKILL.md` (only if its wording changes) and
`.claude/skills/pyforge-mason/**` (only through `skf-update-skill`); one dated Change Log line on
`_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-bind-environments-into-lockfiles/tickets/story-mason-environment-lock-plan.md`.
**Spec:** `planning-artifacts/specs/spec-4-5-a-repeated-platform-keeps-every-value.md`
**Given** MASON-CAP-4's success, FR-27 and Story 19.3 call `--platform` repeatable, while `cli.py` registers it on
`environment lock` and `environment check` as a plain store, so `--platform linux-64 --platform osx-arm64` locks
`osx-arm64` alone, with no warning (EGM audit MAS-D-R4, MAS-D-C3)
**When** both verbs collect every `--platform` value (`action="append"`) and flatten each value's comma-split tokens, in
the order given, before calling `environment.lock` and `environment.check`
**Then** `--platform linux-64 --platform osx-arm64`, `--platform linux-64,osx-arm64` and a mix of both lock and check
every platform named, in order; empty tokens are still dropped, and no `--platform` still leaves conda-lock's own
default and reports it
**And** a second `--to` on `package ship`, or a second targets flag on the `package --ship` alias, exits 2 with a usage
error naming the flag and builds or ships nothing, while a single `--to pypi-test,pypi` still targets both; the new
tests in `src/shared/packages/pyforge-mason/tests/unit/test_cli.py` fail against `main`'s `cli.py` first; MASON-CAP-4 is not
re-derived and the PRD is not edited; `pixi run --frozen -e pyforge-mason pyforge-mason-test` green and
`pyforge-mason-coverage-gate` holds the touched-module floor
**Status:** done

---

## Covers (v7 ids)

Added 2026-12-18 by mason Story 52.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MASON-REQ-27` (FR-27).
