---
title: '139.15: the drift check and the sync runbook follow the store'
type: chore
ticket: 15
created: '2026-12-12'
status: done
story: 139-15-the-drift-check-and-the-sync-runbook-follow-the-store
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/bmad_drift_check.py", "tests/scripts/test_bmad_drift_check_env_count.py", "tests/scripts/test_bmad_drift_check_specs_retired.py", "tests/scripts/test_bmad_drift_check_tier3_classify.py", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "_bmad-output/projects/pyforge-marshal/SYNC-RUNBOOK.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/SYNC-RUNBOOK.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/project-parts.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/development-guide.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py
  - src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py
  - docs/governance/bmad-v7-conversion-judgments.toml
  - .claude/docs/bmad-v7-knowledge-base.md
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
warnings:
  - 'The store-content part (the runbook''s move and its skill names, `project-parts.json`, `development-guide.md`) is not committed here: a lane commits nothing under `_bmad-output/` except its plan. It is handed to the lead as a patch (Readings, item 6).'
  - 'The Then''s exit 0 cannot hold on this tree. `bmad-drift-check` is Doctor''s verdict, and Doctor''s `sources/factory.py` still reads the v6 `planning-artifacts/` paths, so the task exits 2 on 14 HARD `pin-missing` findings before and after this change (Readings, item 3). Doctor Story 83.8 owns them.'
  - 'The Then''s planted-drift clause is not built here: the verdict and its finding line are Doctor''s (Readings, item 4).'
deferred:
  - summary: >-
      Once the runbook moves, the root contract's detail page and the notes page still send a reader to its old path
      and to the v6 project folder; governance-currency gains one dead reference.
    evidence: |-
      2026-12-12. `docs/reference/agents-md-on-trigger.md:562-566` (the detail of AGENTS.md § Keeping the BMAD planning
      docs accurate) and `docs/reference/agent-instruction-notes.md:170-172` name
      `_bmad-output/projects/pyforge-marshal/SYNC-RUNBOOK.md`. On the patched clone the whole-tree governance-currency run
      reports 32 dead references against 31 without the patch; the new one is `agents-md-on-trigger.md` line 566. The
      AGENTS.md ritual line itself names only `bmad-drift-check` and still resolves. Scribe Story 44.5 owns the root
      contract; Story 44.6 owns the two pages. Closes when both pages name the runbook beside marshal's initiative. Read at the close, 2026-12-12: Stories 44.5 and 44.6
      are done and both pages still name the old path (`agents-md-on-trigger.md` line 561, and `agent-instruction-notes.md` lines
      189 and 396); the moved runbook is in marshal's initiative folder.
    location: docs/reference/agents-md-on-trigger.md:561
    severity: medium
  - summary: >-
      Other readers name the runbook's old path: the fleet scan's health strip, three policy files, the chain standard
      and the conversion's judgments companion.
    evidence: |-
      2026-12-12. `scripts/fleet_scan.py:1335` and `:1456` (marshal Story 139.14);
      `initiative-pyforge-marshal/marshal-policy.toml:267`, `:327` and `initiative-pyforge-doctor/marshal-policy.toml:353`
      (the policy-content patch of marshal Story 139.8); `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md:88`
      (steward Story 164.10); `docs/governance/bmad-v7-conversion-judgments.toml:197-199` lists the runbook
      `left_in_place` with owner marshal Story 139.6, while this Story's text moves it (the lead's). Closes when each
      names the runbook beside marshal's initiative, or the judgments entry goes when the patch lands. Read at the close,
      2026-12-12: the three policy files and the judgments entry were moved by the store patch; `scripts/fleet_scan.py` still
      names the old path at lines 963 and 1084, `CHAIN-STANDARD.md` at line 88, and so does a team-memory record
      (`.claude/memory/feedback/a-retro-cfe-minor-bump-of-the-conda-forge-expert-skill-trips.md`, line 8).
    location: scripts/fleet_scan.py:963
    severity: low
  - summary: >-
      Two descriptions still name the pre-conversion layout: the `bmad-drift-check` task's and the conda-forge-expert
      meta-test's docstring.
    evidence: |-
      2026-12-12. `pixi.toml:1373` (and its copy at `docs/how-to/pixi-tasks.md:151`) describes the artifacts as
      `_bmad-output/pyforge-marshal`; `.agents/skills/conda-forge-expert/tests/meta/test_bmad_artifacts_in_sync.py:12`
      names the runbook's old path. No Story of the move names either file for this. Closes when both name the
      initiative folder.
    location: pixi.toml:1373
    severity: low
  - summary: >-
      The test that holds the drift check to the skill under `.agents/skills/` plants only two decoy files, so a read of a
      script from the harness folder would pass
    evidence: >-
      2026-12-12, the separate review of Story 139.15 (28 mutants, 19 killed, 7 survived). `scripts/bmad_drift_check.py`
      reads `conda_forge_atlas.py` from `skill_dir()` (lines 402 and 412); the decoy test
      `tests/scripts/test_bmad_drift_check_specs_retired.py` (line 117) plants `CHANGELOG.md` and `SKILL.md` under the
      harness folder and no script. No owner is named.
    location: tests/scripts/test_bmad_drift_check_specs_retired.py:117
    severity: low
  - summary: >-
      Four branches of the drift check are untested: the plan-side sprint-change glob, a directory made when its folder
      exists, the by-path import of core's source, and `--fix` with no Tier-3 folder
    evidence: >-
      2026-12-12, the separate review of Story 139.15. `scripts/bmad_drift_check.py` line 567 globs
      `sprint-change-proposal-*.md` in the plan folder; line 618 makes the baseline's folder with `exist_ok`; line 84 names
      `_CORE_SRC`, imported by path. The review's information note: if doctor Story 83.8 moves the baseline home, line
      `scripts/fleet_scan.py:1425` (Story 139.14) and `baseline_path()` move with it; 83.8 left it beside Tier 3. No owner is
      named.
    location: scripts/bmad_drift_check.py:567
    severity: low
---

<intent-contract>

## Intent

**Problem:** after the conversion marshal's living factory documents sit in its initiative folder, but
`scripts/bmad_drift_check.py` still builds `_bmad-output/projects/pyforge-marshal/planning-artifacts/` and
`implementation-artifacts/` from a pattern of its own and reads the conda-forge-expert skill under `.claude/skills/`;
`SYNC-RUNBOOK.md` still sits in the v6 project folder and names skills v7 removed.

**Approach:** the script takes the initiative folder, the Tier-3 folder and the baseline from
`pyforge.core.planning_store` at call time and reads the skill under `.agents/skills/`; its classification rows stay
(doctor Story 83.8's); its exit codes stay. Its three test modules build their stores with the testing kit. The
store-content part (the runbook's move and its skill names, `project-parts.json`, `development-guide.md`) is handed
to the lead as a patch.

Ledger key: `139-15-the-drift-check-and-the-sync-runbook-follow-the-store`. Type / Effort / Deps: chore / M /
S-139.1, S-139.8 (both merged into this lane), steward:S-164.9 (done). Flag: none (a chore).

### Readings this Story makes

1. **Facts that differ from the Given (read at `0fdf3db31f`).** The script names `planning-artifacts` 43 times and
   `implementation-artifacts` 28 times, as the Given says. Doctor's retired-path guard counts only string constants
   other than docstrings: 41 and 25, its baseline rows. After the change the raw counts are 42 and 28 and the guard's
   are 40 and 24; the rows are lowered in the same commit. What remains is the classification (`TRACKED`, `classify`,
   `_TIER3_RUN_ARTIFACT_PATTERNS`), which Doctor Story 83.8 owns, and comments. The skill was read at
   `scripts/bmad_drift_check.py:72`, `REPO_ROOT / ".claude" / "skills" / "conda-forge-expert"`.
2. **Where the baseline lives.** The conversion left `.sync-baseline.json` in `_bmad-output/projects/pyforge-marshal/`
   (`docs/governance/bmad-v7-conversion-judgments.toml`, `left_in_place`), beside the Tier-3 folder that stays there
   (ruling (ae)). Doctor's `check_baseline` (`sources/factory.py:1267`) reads it there. So the script writes it at
   `execution_dir(root, "marshal").parent`, and `--write-baseline` and Doctor's check still meet. *For the lead:* if
   Story 83.8 moves Doctor's read into the initiative folder, the baseline moves with it, and `baseline_path()` is the
   one line to change.
3. **`bmad-drift-check` is Doctor's verdict.** Since Story 6.9 the pixi task runs `python -m pyforge.doctor.sources
   bmad-drift`; the script keeps `--json`/`--groundtruth`, `--fix` and `--write-baseline`, and a bare run exits 2
   with a pointer to Doctor. The Then's exit is therefore Doctor's, and Doctor reads the v6 paths: 14 HARD
   `pin-missing` before and after this change and on the patched clone. They are not silenced; the first `deferred:`
   entry names them and Story 83.8.
4. **The planted drift.** The Then asks that a planted drift in one station's living document be reported with its
   path under the initiative folder. The script computes no drift since Story 6.9, Doctor's finding line prints no
   subject path, and Doctor reads the v6 paths. A test of it in this Story's Surface would test Doctor. *For the
   lead:* move this clause to Doctor Story 83.8's Then, with the finding line naming its subject's path.
5. **What `--fix` does now.** The plan-side move of a sprint change proposal reads the initiative folder; the
   Tier-3 moves and stray removal read `execution_dir`. The rules themselves do not change; the v7 shapes are 83.8's.
   A tree with no initiative folder prints "BMAD project not found at …" and exits 0 for every mode, as a tree with no
   project folder did; nothing is written.
6. **The store content (handed as a patch).** The runbook moves to
   `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/SYNC-RUNBOOK.md`; its paths name the initiative
   folder and `.agents/skills/`; its Step 3 `git add` names the initiative folder and the baseline file;
   `development-guide.md` links it in the same folder; `project-parts.json` describes the script as it is. The patch
   and its README are in `~/.cache/pyforge-wave2-keep/lane-marshal-f/`. The tests do not depend on it.
7. **The runbook's skill names.** Each v6 skill maps to one the estate installs (`.claude/docs/bmad-v7-knowledge-base.md`
   §3): the correct-course, epics-and-stories and sprint-planning readiness steps go to `bmad-agent-po` (Sofia); the
   PRD steps go to `bmad-agent-pm` (John, on `bmad-facilitate`); `bmad-project-context` and `bmad-review` stay. A skill
   6.11 removed is described, not named, so governance-currency has nothing dead to report and needs no ignore marker.
8. **The `surface:` entry.** The script is on no Spec's `surface:` (it is allowlisted at
   `scripts/spec_surface_allowlist.txt:32`); the three test modules fall under the allowlist's `tests/**`. The render
   that adds it is the lead's.

### Living CAP citations

- spec-pyforge-marshal:MARSHL-CAP-39 (amended 2026-12-06).
- spec-pyforge-marshal:MARSHL-CAP-41 and MARSHL-CAP-42 (realized, no text change).

## Boundaries & Constraints

**Always:**
- Write each test first and show it red; read every verdict from its exit code.
- Every store path comes from `pyforge.core.planning_store`; the script spells no store literal.
- Lower the guard's baseline rows in the commit that lowers the script's counts.

**Never:**
- Never hand-edit a file under `_bmad-output/` other than this plan.
- Never change the classification rows (Doctor Story 83.8's) or Doctor's `factory.py`.
- Never silence a finding of `bmad-drift-check`.

## Acceptance Criteria

**Given** the script builds its store paths from a v6 pattern and reads the skill under `.claude/skills/`, and the
runbook sits in the v6 project folder naming v6 skills
**When** the script finds the initiative folder, the Tier-3 folder and the baseline through `planning_store`, reads the
skill under `.agents/skills/`, and the runbook moves beside marshal's initiative with the skills the estate installs
**Then** `pixi run --frozen -e pyforge-guild bmad-drift-check` exits 0 on the converted tree, or 2 only on a HARD
finding it names, with the same exit codes as before; the three `tests/scripts` modules exit 0 on kit-built stores;
a planted drift in one station's living document is reported with its path under the initiative folder (Readings,
item 4); doctor's guard baseline loses this script's rows in the same change
**And** every command in `SYNC-RUNBOOK.md` resolves; `scripts-lib-test` and `lint-types` exit 0 but for the ids red at
the start; the classification rows stay for Story 83.8

**Commands (each verdict read from its exit code):**
`pixi run --frozen -e pyforge-ci python -m pytest tests/scripts -q -n 6 --dist loadgroup -p no:cacheprovider`,
`pixi run --frozen -e pyforge-guild python -m pytest @tests/scripts/scripts-lib-test.txt -q -n 6 --dist loadgroup -p no:cacheprovider`,
`pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py -q -p no:cacheprovider`,
`pixi run --frozen -e pyforge-doctor python src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py --root .`,
`pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q`,
`pixi run --frozen -e pyforge-guild bmad-drift-check`, `pixi run --frozen -e pyforge-guild lint-types`;
on a clone with the patch applied, `python scripts/governance_currency_check.py --file
_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/SYNC-RUNBOOK.md`.

</intent-contract>

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-39 (amended 2026-12-06); MARSHL-CAP-41 and MARSHL-CAP-42 (realized); no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the entry "Marshal runs on the ticket tree" (2026-12-06);
  `docs/dreams/pyforge-steward.md`, rulings (ae) and (bd), and for the build (cb).
- Epic: Epic 139 of `spec-pyforge-marshal`, wave 2; lane branch `v7-w2-marshal-f`, cut from `b04c01cc82`, with
  `v7-w2-marshal-c`, `v7-w2-marshal-a2` and `v7-w2-doctor-a` merged in.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on `v7-w2-marshal-f`: `0504a0c572` (tests) and `1492975978` (the change, with the guard's two rows lowered).
The code part is done and moved to `in-review`. The store-content part is not on this branch: it waits for the lead
to apply the handed patch on the converted tree (Readings, item 6).

- Red first: the new and restated tests against the unchanged script, in a scratch copy of the tree (the old
  `--write-baseline` writes the real baseline, so not in the checkout): exit 1, 42 failed, 27 passed. Every new test
  is in the 42: the 33 classification samples planted under `execution_dir`, the three `--fix` tests, the runbook
  and baseline classes, the skill under `.agents/skills/`, the three no-store modes and `--write-baseline`'s place.
  The two restated mode tests (ground-truth shape and bare run, now on a kit-built store) pass on both sides: they
  hold behaviour that does not change.
- Green: the three modules, 69 passed in `pyforge-guild`; with the resolver guard, 30 passed and 1 skipped in
  `pyforge-ci` (the classification module needs PyYAML).
- `tests/scripts` in `pyforge-ci`: 5 failed at the start (`0fdf3db31f`) and the same 5 at the end; none new, none
  repaired (2105 to 2110 passed, the new tests).
- `scripts-lib-test`: 9 failed at the start and the same 9 at the end; none new, none repaired (1466 to 1467 passed).
- Doctor's `test_bmad_drift_tier3_marshal_shapes.py`: 3 failed at the start and the same 3 at the end
  (`test_every_tier3_rule_names_a_real_writer`, `test_marshal_ast_scan_covers_expected_segments`,
  `test_writer_tokens_still_present_in_cited_sources`; Doctor's writer citations name v6 paths, Story 83.8's).
- Doctor's retired-path guard: exit 0 at the start and the end; the script's `planning-artifacts` row 41 to 40 and
  `implementation-artifacts` row 25 to 24.
- Resolver guard: 15 passed. `lint-types`: exit 0.
- `bmad-drift-check`: exit 2 at the start, at the end and on the patched clone, with the same 14 HARD `pin-missing`
  and three warns each time (the first `deferred:` entry).
- On the patched clone: `governance_currency_check.py --file` on the moved runbook exits 0; the three modules and
  the resolver guard pass (84 passed).

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review of the code part (lane `v7-w2-marshal-f`, `0fdf3db31f..c6341ea490`) passed it, and a second review of the store
patch's integration (lane `v7-w2-integ-b`, reviewer `a77fd88654fc875c8`) passed this Story's part of it, with no send-back; the
send-back of that review was Story 139.8's. So `review_loop_iteration` is 1, for the code part and the integration together.

Measures, as the reviewers took them. Code part: the three modules 69 passed (guild) and 30 passed with 1 skipped (CI; the skip
is the module's `importorskip("yaml")`); red first, 42 failed and 27 passed on the old script; `lint-types` 0; `scripts-lib-test`
exits 1 on the same 9 ids as at the start, `tests/scripts` on the same 5, doctor's tier-3 shapes test the same 3; the guard's counts
fall as claimed (41 to 40, 25 to 24); 28 mutants, 19 killed, 1 equivalent and 7 survive (the two entries added above). `bmad-drift-check` exited 2
with 14 hard `pin-missing` findings at the start and at the head alike, because doctor's `factory.py` still read the v6 folder;
doctor Story 83.8 moved that and is done, and its review read `bmad-drift-check` at exit 0. Integration: the runbook is the reviewed patch plus two
citation repairs; every relink resolves; the removal of the judgments row is right; the runbook's governance-currency run exits 0
and every command, path and skill name resolves; the whole-tree governance-currency run reads one more dead reference than before
(`docs/reference/agents-md-on-trigger.md`), which the plan's third entry holds.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The Then on a planted drift reported with its path moved to doctor Story 83.8's Then (a planning amendment of 2026-12-12); 83.8
   built and reviewed it.
2. The baseline's home stays beside Tier 3, where doctor's `check_baseline` reads it.
3. The 11 living documents that linked the runbook at its old path were relinked mechanically at the integration, and the runbook
   joined `governance_currency_check.py`'s list (Story 139.19); the `pixi.toml` task description and its page go with steward
   Story 164.16.
4. Of the plan's six entries, three are removed as closed, each read at this close (the hard `pin-missing` findings, the runbook
   missing from the governed list, the documents' links); the three that remain are corrected to the lines read now, and two are added
   from the review.
5. MARSHL-CAP-39's tag reads built, by the decision line of this close on the marshal memlog; no other word moves.
6. Left for the lead session: marshal's `surface:` front matter should name `scripts/bmad_drift_check.py` (after
   `.marshal/seed-state.yml`), and then line 32 of `scripts/spec_surface_allowlist.txt` goes; at this close the script is allowlisted
   and no Spec's surface names it.

Landed on the wave's branch by cherry-pick: the code part, lane `v7-w2-marshal-f`, `983f5ed903` (the plan, a draft) to `3fd51eb4a1`
(the plan in review); the store patch, `bb6b8adf7f` (the runbook, its relinks and the policy re-points) and `83ebe8ae0a` (the repair
of two citations in the runbook).

Stays open: five deferral entries (one medium and four low); the lead session's sentences of decision 6. No operator-run proof is
owed.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-marshal-f` from the Story's text in `epics.md`, released by ruling (cb). Status
  `draft`.
- 2026-12-12: readings, deferrals and commands filled in; `ready-for-dev`. The tests (`0504a0c572`) and the change
  (`1492975978`) were committed before this line, while the plan still read `draft`; their red-first run is recorded
  under Result.
- 2026-12-12: `in-progress`; the end measurements run on this commit.
- 2026-12-12: built; Result filled in; `in-review`. The store-content patch waits for the lead.
- 2026-12-12: `done`, closed by the lead session after one separate review of the code part and one of the store patch's
  integration, both passed (`review_loop_iteration` is 1). Three entries are removed as closed, three corrected to the lines
  read at the close and two added; the Result's last part holds the reviews, the lead session's decisions and what stays open.

## Criteria from v6 epics.md (Story 139.15)

As the owner of the living factory documents,
I want the drift check and its runbook to reach each station's documents through the initiative folder,
So that the re-ground cadence keeps running after the folders are renamed.

**Type:** chore • **Effort:** M • **Deps:** S-139.1, S-139.8, steward:S-164.9 (moves the conda-forge-expert skill the check reads) • **FR/AD:** spec-pyforge-marshal:MARSHL-CAP-39 (amended 2026-12-06); spec-pyforge-marshal:MARSHL-CAP-41 and MARSHL-CAP-42 (realized); no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `scripts/bmad_drift_check.py`, `tests/scripts/test_bmad_drift_check_env_count.py`, `tests/scripts/test_bmad_drift_check_specs_retired.py`, `tests/scripts/test_bmad_drift_check_tier3_classify.py`, `_bmad-output/projects/pyforge-marshal/SYNC-RUNBOOK.md`, `_bmad-output/projects/pyforge-marshal/planning-artifacts/project-parts.json`, `_bmad-output/projects/pyforge-marshal/planning-artifacts/development-guide.md`; amended in the build's launch: `src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json`
**Given** `scripts/bmad_drift_check.py` names `planning-artifacts` 43 times and `implementation-artifacts` 28, and no Spec's `surface:` lists it (checked against every Spec's surface and `scripts/.spec-surface-baseline.json` on 2026-12-06); `SYNC-RUNBOOK.md` sits beside `planning-artifacts/` in marshal's project folder and its commands name the v6 skills; the check reads the conda-forge-expert skill under `.claude/skills/` (`scripts/bmad_drift_check.py:72`); and the check's Tier-3 classification reads the folder Tier 3 keeps (operator ruling 2026-12-07 (ae): 'Stays, add fresh-machine Story (Recommended)')
**When** the check finds each station's living documents and baseline through `pyforge.core.planning_store`, reads the conda-forge-expert skill under `.agents/skills/` (operator ruling 2026-12-07 (bd): 'One real tree for everything'), the runbook moves beside marshal's initiative and names the skills the estate installs, and this Story's render adds the script to this Spec's `surface:`
**Then** `pixi run --frozen -e pyforge-guild bmad-drift-check` exits 0 on the converted tree, or 2 only on a HARD finding it names, with the same exit codes as before; the three `tests/scripts` modules exit 0 on kit-built stores; a planted drift in one station's living document is reported with its path under the initiative folder
**And** every command in `SYNC-RUNBOOK.md` resolves (`governance-currency` reads it or a test does); `scripts-lib-test` and `lint-types` exit 0; `scripts/bmad_drift_check.py` has a second writer in the move: doctor's Story 83.8 adds the ticket tree's shapes to its classification (the hand-synced reference copy of doctor's `factory.py`) and waits on this Story (`doctor:S-83.8` names `marshal:S-139.15`), so this Story moves the store reads and leaves the classification rows to it
**Status:** backlog (released by the operator on 2026-12-11)
