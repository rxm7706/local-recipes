---
title: '77.2: a resolved row''s fix survives the branch and a test-only row touches only tests'
type: feature
ticket: 2
created: '2026-11-29'
status: done
story: 77-2-a-resolved-row-s-fix-survives-the-branch-and-a-test-only-row-touches-only-tests
spec: spec-pyforge-doctor
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json'
  - 'scripts/detectors.py'
  - 'pixi.toml'
  - 'docs/reference/detectors.md'
  - 'docs/how-to/pixi-tasks.md'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/contract.md'
  - 'src/shared/packages/pyforge-doctor/tests/unit/'
  - 'src/shared/packages/pyforge-doctor/tests/meta/'
  - 'tests/scripts/test_detectors_doctor_sources.py'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-77-2-a-resolved-row-s-fix-survives-the-branch-and-a-test-only-row-touches-only-tests.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - docs/dreams/pyforge-doctor.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Nothing ties a later commit to a resolved row whose hunk it reverts, and nothing compares a row's named paths with its resolving diff (gap analysis section 2). Five late lane commits of PR #2460 (`54de38fab4`, `0e0e367c38`, `8b74f44194`, `c174bcd950`, `870b8c6437`) reverted fixes; a subject regex finds two of the five. The proven alternative is hunk survival (gap analysis section 3, item 3; demonstrated in section 8: `core_sources.py`'s fix PRESENT at `b7a9d747ab`, GONE at `870b8c6437`).

**Approach:** A new module `sources/hunk_survival.py`, registered like `writer-lock` (the `Source` member, the `REGISTRY` row with scope `repo`, the `DISPATCH` entry, the report-schema enum, the `_DOCTOR_SOURCE_TASKS` pair in `scripts/detectors.py`, a `hunk-survival-check` task, the generated `docs/reference/detectors.md` and `docs/how-to/pixi-tasks.md`, the contract table and the source meta-tests). Range: the merge-base of `origin/main` and `HEAD` (first parent on a push to `main`), `--base` and `--head` overriding, as `ledger.py` does. For each row that becomes `resolved` or `closed` in the range, `git log -S` (or the ledger diff walk) finds the commit that wrote its resolution line; its diff outside `**/deferred-work-ledger.md` and `_bmad-output/**/planning-artifacts/**` is checked per file with `git apply --check -R` against `HEAD`'s blobs in a temporary index or directory, never the working tree. A test-only row (every `location:` path under a `tests/` directory or named `test_*.py`) whose resolving commit touches any other non-planning path FAILs. A later resolution line on the same row naming a later commit re-cites it; `status: open` at `HEAD` reopens it. Build the fixture repository first; replay the two real ranges last and record each finding.

Ledger key: `77-2-a-resolved-row-s-fix-survives-the-branch-and-a-test-only-row-touches-only-tests`. Type / Effort / Deps: feature / L / —. Flag: `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-doctor DOCTOR-CAP-102, minted 2026-11-29 (hunk survival and row scope); DOCTOR-CAP-78 (the merge-base range), realized with no text change; no AD moves. The blocking step that runs this source in CI is steward Story 155.1's.

## Boundaries & Constraints

**Always:**
- Plain git only: no station environment, no import of a station package, no write to the working tree or the index of the checkout.
- Judge per file, so a later unrelated edit of another file does not hide or fake a revert.
- Write the fixture cases first and run them on a source that does not yet exist or returns OK: each must fail.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never judge a row whose resolution line was written before the range.
- Never fail a planning-only closure for having no hunk.
- Never gate on a subject regex.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the burn-down of PR #2460 reverted the fixes of `DW-atlas-egm-2026-11-1`, `DW-FU-53-3` and `DW-2-9-1` in later "clear the red lanes" commits while the rows stayed `resolved`, and the test-only row `DW-marshal-87-14` shipped a production change to `worktree_sweep.py`
**When** a new Doctor source `hunk-survival` reads `origin/main..HEAD` as `ledger-regression` reads it, finds the commit that wrote each resolved row's resolution line, checks that its diff outside the ledgers and planning files still reverse-applies at `HEAD`, and checks that a row whose `location:` names test paths only was resolved by a commit that touches test paths only
**Then** `python -m pyforge.doctor.sources hunk-survival --base 29ed526669 --head 870b8c6437` FAILs naming the three reverted fixes and the scope of `DW-marshal-87-14`, and a tiny-git-repo fixture takes a surviving hunk, a reverted hunk, an out-of-scope test-only row, a re-cited row, a reopened row and a planning-only closure each to its verdict
**And** replaying `--base 29ed526669 --head 3bc0160e1d` passes, or each finding is explained in this story's Spec Change Log
**And** the source is registered, dispatched, in the report schema, in `detectors-ci` as `hunk-survival-check`, and in the contract, and the doctor package and live-tree suites exit 0

- **AC1 — The fixture repository reaches every verdict.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit -q -k hunk_survival
  ```

- **AC2 — The burn-down range is caught.** Expected: exit 0: the source exits 2 with a JSON findings array naming DW-atlas-egm-2026-11-1, DW-FU-53-3, DW-2-9-1 and DW-marshal-87-14 (an argparse refusal of an unknown source also exits 2 but prints no JSON, and fails this check).

  ```bash
  pixi run -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','29ed526669','--head','870b8c6437','--json'],capture_output=True,text=True); ids=('DW-atlas-egm-2026-11-1','DW-FU-53-3','DW-2-9-1','DW-marshal-87-14'); ok=p.returncode==2 and isinstance(json.loads(p.stdout or 'null'),list) and all(i in p.stdout for i in ids); sys.exit(0 if ok else 1)"
  ```

- **AC3 — The audited range is clean or explained.** Expected: exit 0, or each finding named in the Spec Change Log.

  ```bash
  pixi run -e pyforge-guild python -m pyforge.doctor.sources hunk-survival --base 29ed526669 --head 3bc0160e1d
  ```

- **AC4 — The task exists and runs on this branch.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild hunk-survival-check
  ```

- **AC5 — The detectors registry carries it.** Expected: exit 0, and no `SKIPPED` line. The file's registry tests skip under the stdlib-only `pyforge-ci` (`importorskip` of yaml, jsonschema and `pyforge.doctor`); the Detectors job runs it under `pyforge-doctor` (`pyforge-doctor-aggregate-scripts-test`).

  ```bash
  pixi run --frozen -e pyforge-doctor python -m pytest tests/scripts/test_detectors_doctor_sources.py -q -rs
  ```

- **AC6 — Doctor's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-test
  ```

- **AC7 — Doctor's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC8 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-doctor DOCTOR-CAP-102 (minted 2026-11-29); DOCTOR-CAP-78 (the range, realized); no AD moves.
- Dream: `docs/dreams/pyforge-doctor.md`, the 2026-11-29 entry "a resolved row carries its proof, and its fix survives the branch".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 77, minted with this story.
- Ledger key: `77-2-a-resolved-row-s-fix-survives-the-branch-and-a-test-only-row-touches-only-tests`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): AC2 now asserts the JSON findings name the four rows, since an argparse refusal of a not-yet-registered source also exits 2; AC5 runs `test_detectors_doctor_sources.py` under `pyforge-doctor`, where CI runs it, since it skips under `pyforge-ci`.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3). Red first: AC1's `pytest tests/unit -k hunk_survival` exit 2 before `sources/hunk_survival.py` existed (the module failed to import at collection). Green: exit 0 (26 passed). Status `in-review` until the independent code review (Step 4).
  - **Deviation: how a hunk is judged.** The Approach names `git apply --check -R` in a temporary index or directory. The source does not call `git apply`. `cli_bridge.run_git` takes no standard input. A scratch tree inside any repository makes `git apply` skip the patch's paths and pass, which would be a false survival. So the check runs in-process from `git diff-tree -p` and `git show` output. Nothing is written: not the working tree, not the index, not a temporary file.
  - **Deviation: what "survives" means.** A strict reverse-apply (the lines the hunk left must still be contiguous at HEAD) reads every later refinement of a fix as a revert. Measured with the same split among rows, it failed 157 rows of the audited range `29ed526669..3bc0160e1d`. The burn-down refined its own fixes in place (for example `durable=True` added to `fs_local.py`'s new call), and a look-alike function kept an old line (`core/policy.py:858`).
  - The source judges a hunk **undone** only when two things hold: the lines it left are gone, and what it replaced is back. For a modified hunk, every telling `-` line is in the file again and none of its telling `+` lines is. For a hunk that only added lines, none of its telling `+` lines is left. Lines are matched stripped, anywhere in the file, so a revert that adds a comment is still a revert (the lane commit `54de38fab4` did this in atlas `core_sources.py` and mason `recipe.py`).
  - A telling line is longer than four characters once stripped, and is not an import or a bare name in a list.
  - The calibrated cases are in `test_sources_hunk_survival.py`, and each is shown to matter by mutation, all on the shipped tests: making `_undone` the strict rule fails 4 of them (exit 1); dropping the split among rows fails 3 (exit 1); counting every closure line as a fix fails 2 (exit 1).
  - **Deviation: which commit, and which files.** The burn-down's commits each resolve many rows: one commit closed 30 herald rows and fixed `notices.py`. So:
    - A row's fix commit is one that wrote a `fixed` line for it. An `already fixed`, `obsolete` or `duplicate of` line claims no hunk.
    - A batch commit is split among the rows it fixed: each row owns the files its `location:` names. A row naming none owns the batch's files that no other row names, within its own station's packages.
    - The planning files also take `docs/dreams/` (Tier 0) and the spec-surface stamp file. The audit's `7782858300` touched a Dream beside its ledger rewrites, and every stamp rewrites the stamp file.
  - **Scope stays literal.** A test-only row resolved in a commit that changes production code fails, batch or not, because nothing tells its change from the others'.
  - **AC2** `--base 29ed526669 --head 870b8c6437 --json`: exit 2, a JSON array, 15 `hunk-survival` and 33 `hunk-survival-scope` FAILs. The check reads all four rows:
    - `DW-atlas-egm-2026-11-1`: `b7a9d747ab`'s `core_sources.py`.
    - `DW-FU-53-3`: `e3350d80dd`'s `dispatch_supervisor/__main__.py`.
    - `DW-2-9-1`: `b7a9d747ab`'s `recipe.py`.
    - `DW-marshal-87-14`: scope, `ba4a2fd9b8` also changed `scripts/worktree_sweep.py`.

    AC2's command exit 0.
  - **AC3** `--base 29ed526669 --head 3bc0160e1d`: exit 2. 18 `hunk-survival` FAILs in four groups, and 32 `hunk-survival-scope` FAILs, each explained:
    1. `b7a9d747ab`, atlas `tests/integration/publish/test_emit_range.py` and `tools/normalize_viz_build.py`. The audit's `6ede74dcbb` ("atlas fixes completed or reverted") reverted both hunks: the `COALESCE` projection and the anchor argument. The eight atlas rows that name no file of that batch own them by the station rule: DW-10-4-1, DW-10-4-3, DW-10-5-3, DW-10-5-6, DW-13-1-3, DW-13-1-4, DW-13-1-7, DW-13-1-9. They stay resolved without a line naming the commit that fixes them now.
    2. `fcfff17244`, atlas `trending_candidates/__main__.py` and its test. `6ede74dcbb` restored the standard exit 1 for a closed pipe. Seven atlas rows that name no file own them: DW-10-5-4, DW-10-5-8, DW-10-6-3, DW-12-2-1, DW-13-1-6, DW-13-1-8, DW-atlas-retro-2026-10-15-5. Groups 1 and 2 are real: each row is re-cited or reopened by atlas. Story 42.2 carries an atlas row for it.
    3. `ffa622265c`, marshal `cli/retire.py` (DW-5-9-1, DW-FU-4-10): a refinement read as a revert. The added `worktree_path: str | None = None` reads `Path | None` at `3bc0160e1d`. This is a known limit of the pure-addition rule: `DW-doctor-77-2-1`.
    4. `d4f1acc9f4`, `docs/map.yaml` (DW-FU-42-1-6): a generated stamp that `8cec5ab552` re-derived. Known limit: `DW-doctor-77-2-2`.
    5. Scope, 32 FAILs: each is a test-only row resolved in a quick-fix batch that also changed production code. The batches are `b7a9d747ab`, `eabbb656b1`, `e851dbcb5a`, `ba4a2fd9b8`, `ce96baa7ab`, `496601f322`, `71aaf28ec2`, `8106bbf9fa`, `ce17df0200`, `8b9e87c0ea`, `d3226635a9` and `49f4ac0889`. By the rule, a test-only row is committed with tests only; steward Story 155.4's how-to says so.
  - Runtime: both replays run in about 20 s, from one `ls-tree` of head, one `diff-tree` per judged commit and cached blob reads.
  - The compiled doctor skill moves to 0.1.7: the 6 exports `models.py` and `sources/__main__.py` hold moved, re-anchored line by line. `test_skf_domain_skill.py` read the old anchors (exit 1) and passes on 0.1.7. The `--base`/`--head` prose names `hunk-survival`. AGENTS.md's SKF block and `.claude/skills/.export-manifest.json` follow.
  - Registered as the Approach lists: the `Source` member, the `REGISTRY` row, `DISPATCH`, `--base`/`--head`, the report-schema enum, `_DOCTOR_SOURCE_TASKS`, the `hunk-survival-check` task, the regenerated `docs/reference/detectors.md` and `docs/how-to/pixi-tasks.md`, the contract rows, and the five source meta-tests. `tests/scripts/test_detectors_doctor_sources.py` gains the registry test (AC5).
  - `test_read_only_guard.py` needs no exemption: the source writes nothing.
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.

## Criteria from v6 epics.md (Story 77.2)

As an operator merging a burn-down,
I want a row whose fix a later commit reverted, or a test-only row that changed production code, to fail the pull request,
So that a ledger that reads `resolved` means the fix is still on the branch.

**Type:** feature • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-doctor DOCTOR-CAP-102 (minted 2026-11-29); DOCTOR-CAP-78 (the range, realized); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green)
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json`, `scripts/detectors.py`, `pixi.toml`, `docs/reference/detectors.md`, `docs/how-to/pixi-tasks.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`, `src/shared/packages/pyforge-doctor/tests/unit/`, `src/shared/packages/pyforge-doctor/tests/meta/`, `tests/scripts/test_detectors_doctor_sources.py`
**Spec:** `planning-artifacts/specs/spec-77-2-a-resolved-row-s-fix-survives-the-branch-and-a-test-only-row-touches-only-tests.md`
**Given** the burn-down of PR #2460 reverted the fixes of `DW-atlas-egm-2026-11-1`, `DW-FU-53-3` and `DW-2-9-1` in later "clear the red lanes" commits while the rows stayed `resolved`, and the test-only row `DW-marshal-87-14` shipped a production change to `worktree_sweep.py`
**When** a new Doctor source `hunk-survival` reads `origin/main..HEAD` as `ledger-regression` reads it, finds the commit that wrote each resolved row's resolution line, checks that its diff outside the ledgers and planning files still reverse-applies at `HEAD`, and checks that a row whose `location:` names test paths only was resolved by a commit that touches test paths only
**Then** `python -m pyforge.doctor.sources hunk-survival --base 29ed526669 --head 870b8c6437` FAILs naming the three reverted fixes and the scope of `DW-marshal-87-14`, and a tiny-git-repo fixture takes a surviving hunk, a reverted hunk, an out-of-scope test-only row, a re-cited row, a reopened row and a planning-only closure each to its verdict
**And** replaying `--base 29ed526669 --head 3bc0160e1d` passes, or each finding is explained in this story's Spec Change Log
**And** the source is registered, dispatched, in the report schema, in `detectors-ci` as `hunk-survival-check`, and in the contract, and the doctor package and live-tree suites exit 0
**Status:** done
