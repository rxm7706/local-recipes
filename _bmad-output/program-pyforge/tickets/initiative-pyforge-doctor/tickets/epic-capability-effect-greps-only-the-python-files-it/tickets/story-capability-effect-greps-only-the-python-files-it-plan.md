---
title: '80.1: Capability-effect greps only the Python files it counts'
type: bugfix
ticket: 1
created: '2026-11-30'
status: done
story: 80-1-capability-effect-greps-only-the-python-files-it-counts
spec: spec-pyforge-doctor
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py'
  - 'src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-realization-gate-hygiene/tickets/story-a-capability-with-no-caller-outside-its-own-test-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-capability-effect-runs-a-project-s-git-greps-sid/tickets/story-capability-effect-runs-a-project-s-git-greps-sid-plan.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/cli_bridge.py
  - docs/dreams/pyforge-doctor.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** On 2026-11-30 at 18:37, a full `pr-preflight` (`--jobs 4`, run for Story 79.1) drove the host into a global out-of-memory kill. The kernel's dump lists six `git` processes of about 9.3 GB each (55 GB of 60 GB) while `detectors-ci` was running.

- **The command.** `capability-effect`'s `_git_grep_symbol_lines` runs `git grep -n -w -I --untracked --no-exclude-standard -- <symbol>` with only exclusion pathspecs (`deferred-work-ledger.md` and the `_PRUNED_DIR_NAMES` directories). So it reads every tracked, untracked and ignored file.
- **The parallelism.** `_prefetch_symbol_greps` (Story 68.1) runs up to eight of these greps at once.
- **The file.** The worktree held a copied, gitignored `.claude/data/conda-forge-expert/vdb/data.vdb6` (10 GB), plus `data.index.vdb6` (1.2 GB) and `cf_atlas.db` (1.1 GB). `git grep` loads an untracked file whole before `-I` can skip it as binary.
- **The waste.** The detector counts a hit only in a `.py` file (`_is_code_reference_path`), so every other file a grep opens is read in full and then its hits are dropped.
- **CI.** CI's checkout has no `.claude/data/` and never sees this. The host crash while landing marshal Story 137.1 (PR #2466) fits the same cause.

**Approach:** each grep names `:(glob)**/*.py` as its one positive pathspec, after the symbol and before the existing exclusions. Git then opens only Python files. `--untracked --no-exclude-standard` stays, so an ignored Python file is still read, as before. The pruned directories, the `deferred-work-ledger.md` exclusion, the side-by-side prefetch and the corpus fallback do not change. Every finding stays as it is, because the hits the pathspec drops were never counted.

Ledger key: `80-1-capability-effect-greps-only-the-python-files-it-counts`.

### Living CAP citations

- spec-pyforge-doctor DOCTOR-CAP-17 (the caller-outside-its-own-tests check; realized, no text change).
- Story 21.9 (the grep), Story 68.1 (the greps side by side).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Every finding on the live tree stays line for line the same.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never change the counting rule (`_is_code_reference_path`), the pruned directories, the prefetch's parallelism or the corpus fallback.
- Never add a flag, a capability or an architecture decision.

## Acceptance Criteria

**Given** the grep reads every file, ignored ones included, and counts only `.py` hits
**When** each grep names `:(glob)**/*.py` as its one positive pathspec
**Then** a git fixture whose ignored non-Python file names the symbol yields no hit from that file, an ignored Python file still yields its hit, and the same test fails against the grep as it stood
**And** the detector's findings on the live tree are unchanged with `.claude/data/` present, its peak resident size stays far under 1 GB, and the doctor package and live-tree suites exit 0

- **AC1 — The fixture test fails first, then passes.** Expected: before the fix the new test fails (a hit from the ignored non-Python file comes back); after it, it passes.

  ```bash
  pixi run -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py -q
  ```

- **AC2 — The findings do not move, and memory stays small with the large ignored files present.** Expected: the JSON equals the run made before the fix (with `.claude/data/` set aside, since the old grep could not survive it), and the maximum resident set size is far under 1 GB.

  ```bash
  /usr/bin/time -v pixi run -e pyforge-guild python -m pyforge.doctor.sources capability-effect --json
  ```

- **AC3 — Doctor's suites pass.** Expected: each exits 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-test
  pixi run -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC4 — The local merge bar is green with the large ignored files present.** Expected: exit 0.

  ```bash
  TMPDIR=$HOME/.cache/pyforge-preflight-tmp PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight -- --jobs 4
  ```

</intent-contract>

## Result (2026-11-30)

- `_git_grep_symbol_lines` names `:(glob)**/*.py` as its one positive pathspec, right after the symbol; the exclusions, `--untracked --no-exclude-standard`, the prefetch and the corpus fallback are as they were.
- Tests (`test_sources_capability_effect_caller_reach.py`): a git fixture whose ignored `data/index.db` and tracked `src/notes.md` name the symbol returns only `src/a.py` and the ignored `vendored/mod.py`; it failed on the grep as it stood (the `.db` and `.md` hits came back). A `run_git` spy holds that the only positive pathspec git receives is `:(glob)**/*.py`, so the narrowing is git's, not a filter after the read.
- Findings: `python -m pyforge.doctor.sources capability-effect --json` gives byte-identical output (907 findings) from the old grep with `.claude/data/` set aside and the new grep with the 10 GB `data.vdb6` present; peak resident size 147 MB (`/usr/bin/time -v`), 3.6 s.
- `pyforge-doctor-test` 2880 passed; `pyforge-doctor-live-test` 1552 and 4 passed (23 s, where the run with the data file present took 106 s); `lint-types` exit 0.
- Independent review (a separate agent, read against this spec): the fix keeps every count; the new test's blank lines failed `ruff format` (fixed); the spy test above was added on its advice. Two other doctor greps keep the same reach and are recorded as `DW-doctor-80-1-1` (medium): `chain.py`'s `_call_site_count` and `hygiene.py`'s `_grep_lines`, neither in `detectors-ci`; `due-for-verification` peaked at 264 MB with the data file present.

## Criteria from v6 epics.md (Story 80.1)

As an operator who runs a full `pr-preflight` in a worktree that holds large gitignored data files,
I want capability-effect's `git grep` to open only the Python files whose hits it counts,
So that the detector cannot take the host's memory.

**Type:** fix • **Effort:** S • **Deps:** 21.9, 68.1 • **FR/AD:** spec-pyforge-doctor DOCTOR-CAP-17 (realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix)
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py`
**Spec:** `planning-artifacts/specs/spec-80-1-capability-effect-greps-only-the-python-files-it-counts.md`
**Given** `_git_grep_symbol_lines` runs `git grep -w -I --untracked --no-exclude-standard` over every file, ignored ones included, up to eight at once, and counts a hit only in a `.py` file, so a gitignored 10 GB data file drove six greps to about 9.3 GB each and a global out-of-memory kill
**When** each grep names `:(glob)**/*.py` as its one positive pathspec beside the existing exclusions
**Then** a git fixture whose ignored non-Python file names the symbol yields no hit from that file, an ignored Python file still yields its hit, and the same test fails against the grep as it stood
**And** `python -m pyforge.doctor.sources capability-effect --json` gives the same findings as before with `.claude/data/` present, at a peak resident size far under 1 GB, and the doctor package and live-tree suites exit 0
**Status:** done
