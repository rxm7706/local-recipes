---
title: "83.7: Deferred work is read from a plan's deferred list and the initiative's ledger"
type: feature
ticket: 7
created: '2026-12-12'
status: done
story: 83-7-deferred-work-is-read-from-a-plan-s-deferred-list-and-the-initiative-s-ledger
spec: spec-pyforge-doctor
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (the Story's Flag line)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/backlog_intake.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py", "scripts/deferred_work_intake.py", "scripts/deferred_work_check.py", "scripts/deferred_work_promote.py", "scripts/deferred_work_baseline.py", "scripts/apply_verification_verdicts.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_due_for_verification.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_deferred_work.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_due_for_verification.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_counts.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_backlog_intake.py", "src/shared/packages/pyforge-doctor/tests/unit/test_cli_backlog_intake.py", "tests/scripts/test_deferred_work_intake.py", "tests/scripts/test_deferred_work_promote.py", "tests/scripts/test_deferred_work_baseline.py", "tests/scripts/test_apply_verification_verdicts.py", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-deferred-work-is-read-from-a-plan-s-deferred-lis-plan.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
warnings:
  - >-
    Built on lane `v7-w2-doctor-f` from the folded wave tip `8d1da2b825`. Doctor Stories 83.3 and 83.4 build on top of
    this Story in the same lane and also change `sources/chain.py` and `sources/store.py`; each Story's change is in
    its own commits.
deferred:
  - summary: >-
      On the converted tree `deferred-work-check` exits 2 with 213 `spec-frontmatter-only-deferral` FAILs: 206
      deferrals of plans the wave builds wrote after the conversion, which no intake run has carried yet; 4 of
      converted plans never carried (marshal 139.1, 3; marshal 139.3, 1); and 3 whose summary the fold's repair
      rewrote in the plan and the row alike, so the plan's fingerprint no longer matches the row's `origin:
      spec-deferred` line (doctor DW-FU-23-6-2 and DW-FU-30-3, steward DW-FU-62-1-2). The Story's And clause (exit 0)
      waits on those ledger writes, which are the lead's.
    evidence: >-
      `python -m pyforge.doctor.sources deferred-work` in `-e pyforge-guild` at `6b0a8c7d73`: exit 2, 213 lines, every
      one `spec-frontmatter-only-deferral`; every other deferred-work check passes.
    location: scripts/deferred_work_intake.py:68
    severity: high
  - summary: >-
      The fold (1030de6cba) and its repair (99f034b36b) rewrote the summary of 8 ledger rows (doctor DW-FU-23-6-2 and
      DW-FU-30-3, herald DW-herald-59-6 and DW-herald-50-3-2, marshal DW-AUD-2026-07-31-1, steward DW-FU-8-1-7,
      DW-VOCAB-2026-09-14-14 and DW-FU-62-1-2), so their fingerprints moved, against the Story's premise that none
      does; ids and open counts are unchanged.
    evidence: >-
      Each row's `summary:` lines at `fa49527c64^` (the v6 path) differ from the lane head (the initiative path); the
      eight ledgers hold 2486 ids, 930 open, at both.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:3929
    severity: medium
  - summary: >-
      `chain.resolve_source_spec` still holds the literal `implementation-artifacts`: it classifies a recorded
      `source_spec:` value that names Tier 3 and reads no path, so the retired-path guard keeps its row (count 1) for
      Story 83.12, which empties the guard's baseline, to settle.
    evidence: >-
      `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py --root .` exits 0
      with the row `chain.py` / `implementation-artifacts` / 1; the literal is in `resolve_source_spec`.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4926
    severity: low
  - summary: >-
      `followup-review-uncarried` names its project `initiative-pyforge-<station>` (Story 83.6) while every other
      `deferred-work` finding names it `pyforge-<station>`, the grandfather baseline's key: one source, two spellings.
    evidence: >-
      `_followup_review_findings` against `_check_project_deferred_work` in `sources/chain.py`.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4612
    severity: low
  - summary: >-
      `deferred_work_promote.py` names the tracked ledger as a Tier-3 file for the guild: `_tier3_rel` falls back to the
      home's tracked path when the home has no Tier-3 file, so `promote --project guild` says `no Tier-3 file at
      initiative-pyforge-guild/deferred-work-ledger.md -- nothing to promote`, naming the ledger as the missing Tier-3
      file. The guild has no Tier 3 and nothing to promote; the message should say that.
    evidence: >-
      `scripts/deferred_work_promote.py` `_tier3_rel` (the fallback) and the `tier3_path is None` branch that prints it.
      Raised by the review of this Story (its DEFER 3, low).
    location: scripts/deferred_work_promote.py:207
    severity: low
  - summary: >-
      Intake refuses a deferral whose `location:` is a bare file name with a line number: `_is_path_token("pixi.toml:1248")`
      is False (no slash, and the extension reads `toml:1248`), so marshal 139.9's `location: pixi.toml:1248` is refused
      as no path while `pixi.toml` alone is accepted, and `src/x.py:12` passes only because of its slash. A rule older than
      this Story.
    evidence: >-
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py` `finding_has_resolvable_location` passes
      the whole `location:` value to `_is_path_token`, which has no line-suffix case. Raised by the review of this Story
      (its DEFER 4, low).
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4167
    severity: low
  - summary: >-
      No test covers the fallback's rule that a project folder holding several `deferred-work-ledger.md` files yields
      none: `_Repo.v6_ledger` returns the one home only when exactly one is found
    evidence: >-
      2026-12-12, the narrow re-review of Story 83.7's fix. `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py`
      `v6_ledger` ends `return homes[0] if len(homes) == 1 else None`; the re-review planted two ledgers and a decoy
      and saw the fallback decline them, and found no test that does. No owner is named.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py:448
    severity: low
---

## Intent

**Problem:** on the converted tree the deferred-work detectors, intake, promotion, the baseline stamper and the
verdict applier look for each ledger at `_bmad-output/projects/<p>/planning-artifacts/deferred-work-ledger.md` and
for story-spec deferrals under `planning-artifacts/specs/`. Neither exists any more: each ledger is
`<initiative>/deferred-work-ledger.md` and a build writes its deferrals in its plan. `backlog-intake` globs the old
path and finds nothing; `hunk-survival` lists no ledger, and a ledger the conversion moved would read as written
afresh, every carried `resolution:` line judged again.

**Approach:** every source and script takes an initiative's ledger and a station's Tier-3 folder from the store
adapter (`sources/store.py`), extended in a commit of its own. Tier 3 stays where it is and may be absent.

### Readings this Story makes

- **The unit.** Each initiative the store holds is one unit: its ledger, and for a station its Tier-3
  `deferred-work.md`. A finding's `project` stays the Tier-3 project's name, `pyforge-<station>` (the key
  `scripts/.deferred-work-baseline.json` is stamped by), and `guild` for the guild's initiative, which has no Tier 3.
  The baseline's keys do not change, so the deferred-work baseline needs no new stamp (the Epic's "stamped once" has
  nothing to stamp here; reported in the Result).
- **A plan's deferrals.** Every plan and story file of an initiative's epics (`store.ticket_files`) is read for a
  `deferred:` list. A deferral is carried when its initiative's ledger holds its `origin: spec-deferred
  <fingerprint>` and a `source_spec:` that names the plan's file, or the v6 story spec its entry was converted from
  (`spec-<v6_key>.md`, the name the rows written before the move carry; the conversion left them as written, as
  doctor Story 83.6's follow-up check reads them). An uncarried one stays `spec-frontmatter-only-deferral`, a FAIL,
  as an anonymous Tier-3 entry is (`tier3-entry-unidentified`, a FAIL): no check code moves.
- **Intake** writes the plan's repo-relative path as `source_spec:` and mints `DW-<station>-<epic>-<entry>` from
  the entry's reference; a file that joins no entry mints from its own name, as before.
- **hunk-survival.** The judged ledgers are the initiatives' ledgers at `head`. A commit that moved a ledger (a git
  rename) reads the rows before it at the ledger's old path, so a line the move carried unchanged is not written
  again and is never judged. The planning files are any `deferred-work-ledger.md`, `docs/dreams/`, the stamp file,
  anything under the planning store, and anything tracked under `_bmad-output/projects/` (v6 history: a project
  folder's tracked part was its planning; Tier 3 is never tracked).
- **backlog-intake** reads each initiative's ledger; a tree with no store is one `backlog-intake-unevaluable` WARN
  (`store.unevaluable`), where the glob found nothing and said OK.

## Boundaries & Constraints

**Always:** reach every store path through `sources/store.py`; show each new or restated test red first; read every
verdict from its exit code; keep every check code, `Source` member and exit code.

**Never:** edit a ledger, `tickets.toml`, a `SPEC.md`, a memlog or a Dream; resolve a `location:` that names a
pre-cutover path (it is recorded text); move a row's id or fingerprint; run intake or promotion with `--fix` on the
tracked tree.

## Acceptance Criteria

The Story's Given / When / Then / And, as `archive-v6/epics.md` § Story 83.7 holds them.

## Binding

- Capability: DOCTOR-CAP-36 (amended 2026-12-06); DOCTOR-CAP-10, DOCTOR-CAP-26, DOCTOR-CAP-29, DOCTOR-CAP-34 and
  DOCTOR-CAP-102 realized with no text change; no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it.

## Verification

**Commands:** the deferred-work, due-for-verification, hunk-survival and backlog-intake unit tests; the scripts'
tests in `tests/scripts`; `deferred-work-check`, `due-for-verification-check` and `hunk-survival-check` on the lane;
doctor's two halves and `tests/scripts` compared by failing test id with the start commit (`8d1da2b825`); both
cross-station ratchets; `lint-types`; the planning-store guard; the retired-path guard.

## Result

**Built and committed; ready for review.** Commits on `v7-w2-doctor-f`, from the folded wave tip `8d1da2b825`:

- `c86eb626bb`: this plan, `ready-for-dev`.
- `654d057558`: the store adapter hands the deferred-work readers and writers a ledger's path, a station's Tier-3
  file, an initiative's project name and the store's paths relative to a checkout root, with its own tests (the
  2026-12-12 amendment: an adapter extension in a commit of its own).
- `de55f09927`: this plan, `in-progress`.
- `319ee08582`: deferred work is read from each initiative's ledger and every plan's deferred list (`sources/chain.py`,
  the four deferred-work scripts and `apply_verification_verdicts.py`, their tests, the guard's rows).
- `9410717a71`: hunk survival reads each initiative's ledger and follows the ledger's move.
- `b348868a68`: backlog intake scans each initiative's ledger and is `backlog-intake-unevaluable` with no store.
- `bfe240f0d1`, `00ab09bacf`: `ruff format` and a `mypy` annotation, so `lint-types` exits 0.
- `6b0a8c7d73`: the due-for-verification tests name a code root without a repository path, so steward's trigger-map
  meta-test again finds doctor's package half reading nothing outside its package.
- The commit that writes this section moves the status to `in-review`.

**Each Then, its tests** (each red against the code as it stood; the red logs were lost when `/tmp` was cleared on
2026-12-13, so the review re-proves red by reverting the fix):

- A plan's `deferred:` entry with no twin FAILs `deferred-work` and passes once intake has run:
  `tests/unit/test_sources_chain_deferred_work.py::test_a_plans_deferral_with_no_twin_fails_deferred_work`,
  `::test_a_plans_deferral_passes_once_intake_has_run`, `::test_a_ledger_row_naming_the_v6_story_spec_is_the_plans_twin`,
  `::test_a_story_files_deferral_with_no_plan_is_read_too`; `tests/scripts/test_deferred_work_intake.py::test_after_intake_a_plans_deferral_has_its_tracked_twin`.
- A Tier-3 entry with no twin is the finding it is today, and no Tier-3 folder raises none:
  `test_sources_chain_deferred_work.py::test_tier3_only_id_reports_fail` (restated: its evidence names the initiative
  ledger and the Tier-3 file), `::test_project_with_no_tier3_ledger_reports_ok`, `::test_fully_promoted_project_reports_ok`.
- `doctor backlog-intake 13.1` finds a row in a converted ledger: `test_sources_backlog_intake.py::test_a_row_in_a_converted_ledger_is_found`,
  `test_cli_backlog_intake.py::test_backlog_intake_finds_a_row_in_a_converted_ledger`; with no store:
  `test_sources_backlog_intake.py::test_a_tree_with_no_planning_store_is_unevaluable`.
- A row resolved in a range still has its hunks judged: `test_sources_hunk_survival.py`, `_counts.py` and
  `_citations.py` over a ledger at the initiative path (`store.deferred_work_ledger_rel`); a closure touching only the
  initiative folder is planning-only: `test_sources_hunk_survival_citations.py::test_a_closure_touching_only_the_initiative_folder_is_planning_only`.
- A ledger the conversion moved passes `hunk-survival-citation` and a line written after the move citing the old
  folder FAILs it: `test_sources_hunk_survival_citations.py::test_a_moved_ledgers_carried_lines_pass_and_its_new_line_is_judged`,
  `::test_a_line_written_after_the_move_that_cites_the_old_planning_folder_fails`.
- Promotion, the baseline stamper and the verdict writer write the ledger at its new home: the restated
  `tests/scripts/test_deferred_work_promote.py` (and `::test_a_stray_project_folder_that_is_no_station_is_never_promoted`),
  `test_deferred_work_baseline.py` and `test_apply_verification_verdicts.py`.

**The And clause, measured on the lane head:**

- Open rows of the eight ledgers: before (`fa49527c64^`, the v6 paths) 2486 ids, 930 open; after (the initiative
  paths) 2486 ids, 930 open; per station the id sets are equal. No row's id changed.
- `due-for-verification-check` exits 0 (2479 due WARNs, 255 cluster WARNs, 8 coverage WARNs) and
  `hunk-survival-check` exits 0 (5 planning-only closures, 5 resolution lines judged, 0 reopened).
  `deferred-work-check` exits 2: 213 `spec-frontmatter-only-deferral` FAILs, deferrals no intake run has carried
  into a ledger (deferred below; the ledger writes are the lead's), 218 once this plan's own five deferrals are
  counted. Every other deferred-work check passes. In a scratch clone of `6b0a8c7d73`, re-stamping three rows'
  `origin: spec-deferred` lines (the fold moved their fingerprints) and running `scripts/deferred_work_intake.py
  --fix` carried 209 deferrals and left one FAIL: marshal 139.9's deferral whose `location: pixi.toml:1248` intake
  refuses as no path (a rule older than this Story; `pixi.toml` alone is accepted).
- Fingerprints: the fold (`1030de6cba`) and its repair (`99f034b36b`) rewrote the summary of 8 ledger rows and of 4
  converted plans' deferrals, so those fingerprints moved (deferred below); this Story moves none.
- The deferred-work baseline's keys stay `pyforge-<station>`: nothing to re-stamp. The retired-path guard's baseline
  lost the rows of every file this Story changed but `chain.py`, whose `implementation-artifacts` row is 1 (deferred).
- The bar against the start (`8d1da2b825`, measured again in a clone on 2026-12-16): no test id fails at the lane
  head that did not fail at the start. Doctor unit half 0 and 0; live half 112 at the start, 108 at the head (4
  repaired: `test_live_sources_chain_deferred_work.py` 3, `test_live_sources_chain_due_for_verification.py` 1);
  speed 0 and 0; `tests/scripts` (pyforge-ci) 7 and 7; `scripts-lib-test` (pyforge-guild) 14 = 14, the same ids (the build
  listed `test_fleet_picture_baseline_drift_attention::test_dispatch_branch_candidates_do_not_import_marshal` as
  repaired: that id fails in a clone and passes in the worktree, so the start and the head were measured by different
  methods; the review and the fix session measured both in a clone); the aggregate scripts test (pyforge-doctor) 1 and 1; core ratchet passes; steward ratchet 8
  and 8, none naming a file of this Story; the planning-store guard 1 and 1 (the fold scripts); the retired-path guard
  exits 0. `pixi run --frozen -e pyforge-guild lint-types` exits 0.

**Fix after review, 2026-12-16.** The review of the build (a74496532045d37aa) sent it back with one finding and two
medium deferrals; the lead set them fix-now, in lane `v7-w2-doctor-f-fix` from `3b011e5972`. Each has a test written
first and run red on the unchanged source, then green after the fix, and a mutant of the fix run red.

- **F1, a guild plan's deferral could never be cleared** (`f183a4a7b4`). `chain.mint_id_for_entry` took only the eight
  stations, so `scripts/deferred_work_intake.py --fix` aborted with `unrecognized station 'guild'` on any plan of the
  guild's initiative. It now takes `guild` and mints `DW-guild-<story>` ids. Test:
  `tests/scripts/test_deferred_work_intake.py::test_a_guild_plans_deferral_is_ingested_and_its_twin_clears_the_check`
  (a guild plan through `_ingest_project`: ingested, the twin in the guild's ledger clears the `deferred-work`
  finding, a second run is a no-op). Red: `guild: ABORTED, no write ... unrecognized station 'guild'`. Mutants, both
  red: the fix reverted, and the review's M14 (`guild` dropped from `deferred_work_homes`).
- **DEFER 1, a ledger moved and rewritten in one commit read as new rows** (`c95acf53ff`).
  `hunk_survival._Repo.before` followed the ledger's move only through `git diff-tree -M`, which reads a commit that
  also rewrote more than half of the file as a deletion and an addition: every carried row then counted as written
  there and was judged again. When git reports no rename for an initiative's ledger, `before` now reads the one
  `deferred-work-ledger.md` under that initiative's project folder in `_bmad-output/projects/` at the parent (found by
  its name, so the code spells no retired path). Test: `test_sources_hunk_survival_citations.py::test_a_ledger_moved_and_rewritten_past_git_rename_detection_still_carries_its_lines`
  (the plant asserts git reports no rename; the row closed before the move passes, the row closed after it citing the
  old planning folder still FAILs). Red: the carried row `DW-p-1` also FAILs. Mutants, both red: the fallback removed,
  and every ledger line read as carried.
- **DEFER 2, a deferred list below 8 KB of frontmatter was never read** (`0059b00057`). `discover_plan_deferrals`
  looked for `deferred:` in the first 8192 bytes of the file. It now looks in the whole frontmatter block, the one
  the parser reads. Test: `test_sources_chain_deferred_work.py::test_a_deferred_list_after_a_long_surface_is_still_read`
  (a `surface:` list over 9 KB above `deferred:`; the plant asserts the offset). Red: zero findings. Mutant, red: the
  8192-byte slice restored.
- **The correction.** `scripts-lib-test` is 14 = 14, the same ids (above), not 14 and 13.
- **Deferrals.** None of this plan's five original entries is closed by the fix. The review's DEFERs 3 and 4 stay
  as the two low entries now at the end of `deferred:` (`deferred_work_promote.py` `_tier3_rel`; a bare file name with
  a line number as a `location:`). The review's DEFERs 1 and 2 were never entries here and are fixed above.
- **On the tree.** `deferred-work-check` (exit 2, 218 `spec-frontmatter-only-deferral` FAILs), `hunk-survival-check` (exit 0,
  5 planning-only closures, 5 lines judged) and `due-for-verification-check` (exit 0, 2742 lines) read the same at the
  code commits as at `3b011e5972`, line for line; the rows are 2486 ids, 930 open, as before. The two entries this
  part adds to `deferred:` are the only change after that: two more FAILs (220) until an intake run carries them.
- **The bar against `3b011e5972`**, both sides measured in a disk clone by the same direct-environment method, the
  head being the three fix commits and this plan's text but for these figures: the failing ids are equal, none new,
  none repaired. Doctor unit half 0 and 0 (3069 passed, then 3071: the two new doctor tests); live half 108 and 108;
  speed 0 and 0; `tests/scripts` (pyforge-ci) 7 and 7; `scripts-lib-test` (pyforge-guild) 14 and 14 (1483 passed, then
  1484: the new intake test); the aggregate scripts test 1 and 1; core ratchet passes; steward ratchet 8 and 8, none
  naming a file of this fix; the planning-store guard 1 and 1; the retired-path guard exits 0; `lint-types` exits 0.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`a74496532045d37aa`). The first, on lane `v7-w2-doctor-f`
(`8d1da2b825..3b011e5972`), sent the Story back on one finding (F1) and left two medium and two low deferrals. The
lead session set F1 and the two medium deferrals fix-now, and a fix session (`a7b957020a7d2a230`, lane
`v7-w2-doctor-f-fix`, `3b011e5972..83044af78f`, four commits) made them. The narrow re-review of the fix passed it, so
`review_loop_iteration` is 2.

Measures, as the reviewer took them. First round, id for id against `8d1da2b825`: no new failing id (the doctor unit half
3,057 to 3,069 passed; the live half 112 to 108 failing ids; `scripts-lib-test` 14 and 14, the builder's 'repaired' id
being a difference of a clone against a worktree); 14 mutants, 13 killed, the survivor (M14, `guild` dropped from
intake's homes) being the proof of F1. The review confirmed the lead's decision (1) in a clone: re-stamping three rows
(`94ec64114609`, `523aab3190e9`, `8e3f7371b58c`), setting marshal 139.9's deferral location to `pixi.toml` and running
`deferred_work_intake.py --fix` ingested 215 deferrals (doctor 31, marshal 105, scribe 11, steward 68) and left
`deferred-work-check` at exit 0. Second round: the guild plan's deferral is ingested (`DW-guild-3-1` and `-2`, the guild's
ledger created), `deferred-work-check` goes from 2 to 0 on the plant, a second `--fix` is a no-op and M14 is killed; the
rename-miss plants pass and fail as they should, and the fallback declines two ledgers, a mismatched project name, a decoy
ledger and a prefix sibling, with the real tree's `hunk-survival-check` unchanged at exit 0; a 9.5 KB `surface:` plant is
read; the doctor unit half 3,071 passed and the scripts 101; `deferred-work-check` reads 220 findings, the 218 of before
and the plan's two new entries.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. `deferred-work-check` exits 0 only in the wave's integration change, after this lane lands, in this order: re-stamp
   the `origin:` fingerprints the fold moved with the intake's own fingerprint function, never by hand (the three rows
   `DW-FU-23-6-2`, `DW-FU-30-3` and `DW-FU-62-1-2`, and any other row the fold rewrote); put marshal 139.9's `jinja2`
   deferral location at `pixi.toml`; run `scripts/deferred_work_intake.py --fix` on the wave; then the check exits 0. The
   Story's And clause (exit 0) is verified there, so it is not met by this close. On the landed wave the check reads 279
   `spec-frontmatter-only-deferral` FAILs, all of one kind, which that intake run carries.
2. The Story's premise that no fingerprint moves is false for the eight ledger rows the fold rewrote (the second
   `deferred:` entry); it is recorded here and the fold's text is not reverted.
3. F1 and the review's two medium deferrals are fixed, not deferred; the review's DEFERs 3 and 4 stay as the two low
   entries now in this plan's list. The two entries the fix added are kept, and the integration change's intake run
   carries them.
4. The review's text corrections are made in this close. In the doctor contract: the `backlog-intake` check-code row names
   `backlog-intake-unevaluable`; the `store.unevaluable` row names `backlog-intake` among its callers; the
   `pyforge.core` row names `store_root`; and the Reads rows of `deferred-work`, `due-for-verification`, `backlog-intake`
   and `hunk-survival` name each initiative's ledger and each plan's `deferred:` list through the store adapter. The
   `due-for-verification-check` task description in `pixi.toml` (and its generated row in the pixi tasks page) and the
   `gather` docstring of `sources/backlog_intake.py` say each initiative's ledger. The fifth entry of the build's list,
   which named that description, is closed by this edit and is removed from `deferred:`. The pixi tasks page was edited
   by hand to the same words as `pixi.toml`, which is what the generator writes into the row.
5. Four of the build's entries held a path with no line; they now hold the line read in this tree
   (`scripts/deferred_work_intake.py:68`, and `chain.py:3929`, `:4926` and `:4612`).
6. The status tag of DOCTOR-CAP-36, `(unbuilt; Story 83.7)`, reads `(built 2026-12-12; Story 83.7)`, since it names only
   this Story and the Story is `done`. No other word of the capability moves.

Landed on the wave's branch through a landing session (lane `v7-w2-land-doctor-f`) after a conflict in `store.py` with
Stories 83.2 and 83.5 at the second pick: 14 picks, `d1f9017bd9` (the plan, ready for dev) to `28d01f1026` (the plan's
record of the fix), and `4597ea94b7`, which prunes the v6-path guard's baseline of the fourteen files the rewrite
cleared. At landing the three Stories' 28 doctor test files passed (967).

Stays open: seven deferral entries in this plan (one high, one medium, five low); `deferred-work-check` exit 0, which waits
for the integration change's intake run (decision 1). No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: `done`, closed by the lead session after two review rounds (a send-back and its narrow re-review, both
  passed by the second; `review_loop_iteration` is 2). The Result's last part holds the reviews, the lead session's
  decisions and what stays open; the build's locations carry lines and one entry is removed.

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-REQ-35` (FR-35). Restored `DOCTOR-REQ-35` on `archive-v6/epics.md` line 4961: Story 83.7's `FR/AD` line names `FR-35`.
