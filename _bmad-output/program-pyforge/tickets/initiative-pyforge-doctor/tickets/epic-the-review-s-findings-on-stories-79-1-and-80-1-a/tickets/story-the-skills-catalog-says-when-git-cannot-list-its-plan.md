---
title: '81.1: the skills catalog says when git cannot list its skills, and two texts are corrected'
type: bugfix
ticket: 1
created: '2026-11-30'
status: done
story: 81-1-the-skills-catalog-says-when-git-cannot-list-its-skills-and-two-texts-are-corrected
spec: spec-pyforge-doctor
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'scripts/docs_skills_catalog.py'
  - 'tests/scripts/test_docs_skills_catalog.py'
  - 'pixi.toml'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-81-1-the-skills-catalog-says-when-git-cannot-list-its-skills-and-two-texts-are-corrected.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-skills-catalog-reads-only-the-skill-director/tickets/story-the-skills-catalog-reads-only-the-skill-director-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-capability-effect-greps-only-the-python-files-it/tickets/story-capability-effect-greps-only-the-python-files-it-plan.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py
  - docs/dreams/pyforge-doctor.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The independent review of PR #2467 (doctor Stories 79.1 and 80.1, merged as `3ce7fef89f`) approved it, with three small findings the operator ruled are fixed now ("Fix them here", 2026-11-30):

- **N1 (`scripts/docs_skills_catalog.py`).** `_git_kept_skill_dirs` guards `git rev-parse --show-toplevel`: outside a work tree's top, every directory counts. It runs `git ls-files` with `check=True` and no guard. A failed listing, such as a corrupt index, is then an uncaught `CalledProcessError`, and `docs-currency` (`sources/docs_currency.py:734-747`) can report it only as a crash.
- **L2 (`pixi.toml`).** The `docs-skills-catalog` task description still says the page renders from "every .claude/skills/*/ directory". Since Story 79.1, only the directories git keeps render.
- **L1 (`DW-doctor-80-1-1`).** The row's evidence says "Neither is in `detectors-ci`", which is wrong for one of the two greps.
  - `hygiene.py`'s `_grep_lines` is reached by `bmad-output-hygiene`, which `scripts/detectors.py:351` runs in `detectors-ci`. The path is `_evaluate_station`, `_check_orphan_files`, `_inbound_reference_index`, then `_grep_lines`. It reaches ignored files only on its fallback scope, after the tracked-only grep raises (`hygiene.py:401-410`).
  - The row also omits that `chain.py`'s `_call_site_count` runs hourly through fleet-picture's `due-for-verification` (`scripts/fleet_picture.py:691`), on the primary checkout, which holds the real 10 GB vdb.

**Approach:** Test first.

1. **Show the gap.** A test in `tests/scripts/test_docs_skills_catalog.py` makes `git ls-files` fail in a git fixture and runs `main()` with `--check`. It is shown red against the generator as it stands.
2. **Guard the listing.** A failed listing (an `OSError`, or a `CalledProcessError`) raises a named error carrying the root and git's stderr. `main()` prints one `docs_skills_catalog: could-not-run: …` line to stderr and returns 2. That is the repository's could-not-run code (`docs_bmad_estate.py`), which `docs-currency` reports as could-not-run, never as stale and never as a pass. The module docstring's usage line names exit 2.
3. **Correct the task description.** It says which directories render, and names exits 0, 1 and 2.
4. **Correct the deferral.** Its `evidence:` line says where each grep runs. Its `location:` and `status: open` do not move.

Ledger key: `81-1-the-skills-catalog-says-when-git-cannot-list-its-skills-and-two-texts-are-corrected`. Type / Effort / Deps: fix / S / 79.1, 80.1. Flag: none (`spec-feature-flag-governance` Q1, a fix).

### Living CAP citations

- spec-pyforge-doctor DOCTOR-CAP-84 (the generated docs pages) and DOCTOR-CAP-17 (the caller-outside-its-own-tests check, whose deferral this corrects), each realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Keep exit 0 (current), exit 1 (stale), the `--root` option and the page's content as they are.
- Name the root and git's own error in the could-not-run line.
- Run doctor's suites and the docs generator tests before each commit. Read every verdict from its exit code, never through a pipe.
- `pixi.toml` is co-governed. Every Spec that `spec-surface-check` names gets its memlog line and a scoped stamp. Regenerate any page that renders the task description.

**Never:**
- Never fall back to reading every directory when the listing fails inside a work tree. That would render ignored skills again.
- Never move `DW-doctor-80-1-1`'s `location:` or close the row. Its fix is still open work.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `_git_kept_skill_dirs` guards `git rev-parse` but runs `git ls-files` with `check=True` unguarded, the `docs-skills-catalog` task description says every `.claude/skills/*/` directory renders, and `DW-doctor-80-1-1`'s evidence says neither remaining grep is in `detectors-ci`
**When** a failed `git ls-files` prints one `could-not-run` line naming the root and git's error and the generator exits 2; the task description says only the directories git keeps render and names exits 0, 1 and 2; and the row's evidence says `bmad-output-hygiene` (in `detectors-ci`) reaches `hygiene.py`'s `_grep_lines` and `chain.py`'s `_call_site_count` runs hourly through fleet-picture's `due-for-verification`
**Then** a test whose `git ls-files` fails gets exit 2 and the could-not-run line, not a traceback, and the same test fails against the generator as it stood
**And** `docs-skills-catalog -- --check` exits 0 on the live tree, `deferred-work-check` exits 0 with the row still open, and `docs-gen-test` and the doctor package and live-tree suites exit 0

- **AC1 — A failed listing reads could-not-run.** Red before the guard, green after. Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild python -m pytest tests/scripts/test_docs_skills_catalog.py -q
  ```

- **AC2 — The live page is current.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild docs-skills-catalog -- --check
  ```

- **AC3 — The deferral ledger stays valid.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild deferred-work-check
  ```

- **AC4 — The docs generator tests pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild docs-gen-test
  ```

- **AC5 — Doctor's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-test
  ```

- **AC6 — Doctor's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-doctor DOCTOR-CAP-84 and DOCTOR-CAP-17 (realized, no text change); no AD moves.
- Dream: `docs/dreams/pyforge-doctor.md`, the 2026-11-30 entry "the review's findings on Stories 79.1 and 80.1 are fixed".
- Ruling: the operator's "Fix them here" of 2026-11-30, on the review notes `review-pr-2467-2026-11-30.md`. The ruling of 2026-09-29 gives a tooling fix its own Story.
- Epic: Epic 81, minted with this story. Epic 78 is the unmerged `harness-parity-phase3` branch's.
- Ledger key: `81-1-the-skills-catalog-says-when-git-cannot-list-its-skills-and-two-texts-are-corrected`.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted from the station Dream's entry of that date on the operator's ruling "Fix them here", which names the three findings; status `ready-for-dev`. The ledger key is `backlog`.
- 2026-11-30: implemented. Red first: AC1 exit 1 at commit `b9dd88bad6` (`test_main_exits_2_with_a_could_not_run_line_when_git_cannot_list_the_skills`: the `CalledProcessError` escaped; 1 failed, 9 passed). Green: AC1 exit 0 (10 passed), AC2 exit 0, AC3 `deferred-work-check` exit 0 with `DW-doctor-80-1-1` still open and its `location:` unchanged, AC4 `docs-gen-test` exit 0 (87 passed), AC5 `pyforge-doctor-test` exit 0 (2881 passed), AC6 `pyforge-doctor-live-test` exit 0 (1552 and 4 passed), `pyforge-doctor-scripts-test` exit 0 (1487 passed, 107 skipped). `pyforge steward estate reconcile` left `environment.yaml` unchanged and refreshed the stamps of the three generated pages `pixi.toml` feeds; its own memlog line and stamp were replaced by this story's lines on the five Specs that govern the moved paths (doctor; core, marshal, steward and unifying-strategy for `pixi.toml`), each stamped scoped.
- 2026-11-30: status `done`, the last change before the PR: the ledger key is promoted through the worktree-local Tier-3 feed and `sprint-ledger-sync`, and the epics.md Status line reads done. An independent review in a fresh session judges it before merge.
- 2026-11-30: independent review (a fresh session) approved the PR at `634f2fa8e7` with no blocking finding; the operator ruled "Fix, then merge" on its findings in this story's own diff. L1: on a zeroed `.git/index` git writes two lines (`error: bad signature 0x00000000`, then `fatal: index file corrupt`) and the message took both, where the AC says one line; the test now corrupts a real index and asserts one stderr line naming both (red at `f6e58e0d88`, green after), and `detail` joins git's lines with `; `. L2: `docs_currency.py`'s module docstring and its exit-code comment said only `docs_bmad_estate.py` exits 2; they now name `docs_skills_catalog.py` too (the file joins this story's surface). N1: the generator's module docstring, which `--help` prints, says it reads each directory git keeps. N2: a second test covers the branch where git cannot start (it passed before the fix; it adds coverage). N3: the roadmap and its `docs/map.yaml` stamp are regenerated from a clean tree.

## Criteria from v6 epics.md (Story 81.1)

As an operator who reads a `docs-currency` verdict or the doctor deferral ledger,
I want the skills catalog to name a failed git listing, and its task description and the grep deferral to say what is true,
So that a broken git index reads as could-not-run, never as a crash or a stale page, and nobody acts on a wrong pointer.

**Type:** fix • **Effort:** S • **Deps:** 79.1, 80.1 • **FR/AD:** spec-pyforge-doctor DOCTOR-CAP-84 and DOCTOR-CAP-17 (realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix)
**Surface:** `scripts/docs_skills_catalog.py`, `tests/scripts/test_docs_skills_catalog.py`, `pixi.toml`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py`
**Spec:** `planning-artifacts/specs/spec-81-1-the-skills-catalog-says-when-git-cannot-list-its-skills-and-two-texts-are-corrected.md`
**Given** `_git_kept_skill_dirs` guards `git rev-parse` but runs `git ls-files` with `check=True` unguarded, the `docs-skills-catalog` task description says every `.claude/skills/*/` directory renders, and `DW-doctor-80-1-1`'s evidence says neither remaining grep is in `detectors-ci`
**When** a failed `git ls-files` prints one `could-not-run` line naming the root and git's error and the generator exits 2; the task description says only the directories git keeps render and names exits 0, 1 and 2; and the row's evidence says `bmad-output-hygiene` (in `detectors-ci`) reaches `hygiene.py`'s `_grep_lines` and `chain.py`'s `_call_site_count` runs hourly through fleet-picture's `due-for-verification`
**Then** a test whose `git ls-files` fails gets exit 2 and the could-not-run line, not a traceback, and the same test fails against the generator as it stood
**And** `docs-skills-catalog -- --check` exits 0 on the live tree, `deferred-work-check` exits 0 with the row still open, and `docs-gen-test` and the doctor package and live-tree suites exit 0
**Status:** done
