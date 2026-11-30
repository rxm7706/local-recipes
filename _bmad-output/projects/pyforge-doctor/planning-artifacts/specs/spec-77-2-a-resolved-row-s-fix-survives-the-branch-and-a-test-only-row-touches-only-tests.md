---
title: '77.2: a resolved row''s fix survives the branch and a test-only row touches only tests'
type: 'feature'
created: '2026-11-29'
status: 'ready-for-dev'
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
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/epics.md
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

- spec-pyforge-doctor CAP-102, minted 2026-11-29 (hunk survival and row scope); CAP-78 (the merge-base range), realized with no text change; no AD moves. The blocking step that runs this source in CI is steward Story 155.1's.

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

- Capabilities: spec-pyforge-doctor CAP-102 (minted 2026-11-29); CAP-78 (the range, realized); no AD moves.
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
