---
title: '83.16: A moved or reordered line is code, not a citation rewrite, in the fleet scan''s content dating'
type: fix
ticket: 16
created: '2026-12-17'
status: done
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/fleet_scan.py", "tests/scripts/test_fleet_scan_fold_dating.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - scripts/fleet_scan.py
  - tests/scripts/test_fleet_scan_fold_dating.py
warnings:
  - >-
    Built on doctor's lane `v7-w3-doctor-a` from the integration branch tip `6211c987f1`, after Story 30.6 in the same
    lane. `scripts/fleet_scan.py` is marshal Story 139.14's file and joined Story 83.10's Surface on the lead session's
    decision of 2026-12-12; this Story edits `_commit_patches`, `_is_citation_rewrite`, `_CITED_ID` and the one call in
    `_content_touched_uncached`, and nothing else in it.
deferred:
  - summary: >-
      One cited `.md` path swapped for another still reads as the fold's rewrite of a path, so a commit that only
      repoints a citation from `docs/a.md` to `docs/b.md` in a file with no date of its own is read as bookkeeping
    evidence: >-
      2026-12-17, planning this Story. `scripts/fleet_scan.py` `_CITED_PATH` masks every cited `.md` path to one token,
      and the fold's own rewrites of a path are of many shapes: a v6 `spec-<station>/SPEC.md` to the initiative ticket,
      a recomputed `../` path, a path below `_bmad-output/projects/` to one below the initiative (`rewrite_reference` in
      `scripts/bmad_v7_fold.py` and `rebase_moving`). No rule on the two paths alone tells a swap from a rewrite; only
      the commit can (a fold commit, as DW-doctor-83-10-3 proposes for a memlog line). Left open for that reason; the
      Story's other two cases, a changed number and a reordered line, are closed.
    location: scripts/fleet_scan.py:1440
    severity: low
  - summary: >-
      `_CITED_ID` does not see the fold's backtick-quoted Spec name dropped with its id, a two-qualifier form or a
      lettered id, so 68 of the 1023 files of the citation rewrite `edef7ec09d` still read as edits, as they did before.
    evidence: |-
      2026-12-17, the separate review of Story 83.16; the owner is a doctor Story of Epic 83. Of the 68, 51 drop a
      backtick-quoted Spec name with its id and 17 are a two-qualifier form, a lettered id or a qualified id in
      backticks; none is a code-stage file, so no board effect today.
    location: scripts/fleet_scan.py:1445
    severity: low
  - summary: >-
      A literal `ID` or `PATH` word in a line masks the same as a cited id or path, and only the cited-count compare
      stops it; no test holds that compare, and the call site of `_is_citation_rewrite_commit` has no multi-hunk test.
    evidence: |-
      2026-12-17, the separate review of Story 83.16; the owner is a doctor Story of Epic 83. Mutant M4 (drop the
      cited-count compare in `_is_citation_rewrite`) and a mutant that judges only the first hunk at the call site
      (`fleet_scan.py:1557`) both survived.
    location: scripts/fleet_scan.py:1481
    severity: low
  - summary: >-
      The number rule reads the first fold's map-driven renumber (`R1` written as `ATLAS-REQ-5`, commit `1030de6cba`) as
      an edit; harmless today, a note for a future run of the fold.
    evidence: |-
      2026-12-17, the separate review of Story 83.16; the owner is a doctor Story of Epic 83. On the fold commit 581
      files flip from bookkeeping to edit, all `tickets.toml`, story plans and epic tickets, stages that are not
      content-dated, so no board effect.
    location: scripts/fleet_scan.py:1484
    severity: low
---

<intent-contract>

## Intent

**Problem:** `_is_citation_rewrite` was handed every removed line and every added line of a commit as two flat lists,
masked each cited id and each cited `.md` path to one token, sorted both lists and compared them. So two lines
reordered, a line moved from one place of the file to another, two cited lines swapped, a number changed
(a bare id's number twelve read as thirteen) and a qualifier changed (`spec-foo-v2 CAP-1` to `spec-foo-v3 CAP-1`) all read as the fold's
rewrite. For a file that feeds another stage, a station's `pyproject.toml` among them, such a commit was skipped when
the scan dated the code stage, and a retro written before it read current though the file said something else.

**Approach:** `_commit_patches` keeps each hunk's removed and added lines apart, in the order the diff has them
(`(date, kind, hunks)`); `_is_citation_rewrite(removed, added)` judges one hunk, the lines one for one in order, after
the mask, and reads back what the mask hides, the number of each id and the Spec or tag a retained qualifier names;
`_is_citation_rewrite_commit(hunks)` reads a commit as bookkeeping only when every hunk is. A line moved from one hunk
to another leaves one side of it in each hunk and so is never one. `_content_touched_uncached` calls the commit form.

</intent-contract>

## Boundaries & Constraints

**Always:** keep every existing row of `test_a_change_of_ids_and_cited_paths_alone_is_not_an_edit` as it stands; keep
the fold's own rewrites (a bare capability id written under its initiative's prefix with its number kept, `R7` as `ATLAS-REQ-7`, the owner's name dropped with its id, a cited
path) bookkeeping; show each new test red on the script as it stood.

**Never:** change `_CITED_PATH`, the memlog readers, `_memlog_line_is_the_folds` or any other function of the file;
edit the runbook (rule 4's sentence says a commit that "only rewrites the capability ids and the `.md` paths it cites"
is bookkeeping, which stays true; a line moved or renumbered was never "only" that).

## Acceptance Criteria

The Story's Given / When / Then / And, as entry 16 of this epic's `tickets.toml` holds them.

## Binding

- Capability: DOCTOR-CAP-22 (amended 2026-12-06 and 2026-12-07), no text moves; no AD moves. Flag: none (`type: fix`).
- Closes DW-doctor-83-10-2 for a changed number, a reordered line and a moved line, and the final review's low item
  (the qualifier mask). The third case of its row, a swapped path, is the first deferral above.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', and the wave 3 build brief.

## Verification

**Commands:** `tests/scripts/test_fleet_scan_*.py` (guild env); the sweep `chain-currency-sweep-check` on a scratch clone
at `96e3e94310` (before) and at `df6253ad01` (after); doctor's two halves and the two cross-station ratchets compared
with the start commit.

## Result

Built on `v7-w3-doctor-a` after Story 30.6: `df6253ad01` (code and tests).

**Then, each with its test** (red log `red-8316.log` in the lane's scratch folder
`/home/rxm7706/.cache/pyforge-wave2-work/w3-doctor-a/`, 20 failures on the script as it stood):

- The fold's own rewrites stay bookkeeping: the existing rows of `test_a_change_of_ids_and_cited_paths_alone_is_not_an_edit`
  hold as they stand, and four rows join them (a retained qualifier beside the prefixed id, `spec-x:CAP-n` to
  `spec-x CAP-n`, a `fnd:`-qualified bare id gaining the cutover Spec's prefix with its number kept, three ids on a line renumbered by the fold only).
- Two lines reordered inside one hunk, two cited lines swapped, a bare id written under a prefix with another number, a bare id's number changed, `R7` as
  `ATLAS-REQ-8`, a slash pair of bare ids written under a prefix with the second number changed, `spec-foo-v2 CAP-1` as `spec-foo-v3 CAP-1`, `note:CAP-1`
  as `pip:CAP-1`, `spec-foo CAP-1` as `spec-bar` with the same id under a made-up `FOO` prefix, and a qualifier gained each read as an edit:
  `test_a_reorder_a_renumbering_and_a_changed_qualifier_are_edits` (eleven rows, each `assert True is False` before).
- A line moved from one hunk to another reads as an edit: `test_a_commit_is_a_citation_rewrite_only_when_every_hunk_is`
  (the hunk-pair rows) and `test_the_patches_of_a_commit_keep_each_hunk_apart_and_in_order` (the new shape of
  `_commit_patches`, on a log with two hunks, a rename and a new file).
- On a scratch git repository built as `_code_station` builds one, a commit that only reorders two lines of a station's
  `pyproject.toml` (and one that moves a line to the end) after its retro moves the code stage's date to that commit's
  day (`2026-12-18`, was `2026-11-11`) and the retro's `code` feeds `retro` finding fires:
  `test_a_commit_that_only_moves_lines_of_the_package_is_code_motion_for_the_retro_written_before_it`, two rows; the
  citation rewrite's commit still does not (`test_the_citation_rewrite_is_not_code_motion_for_the_retro_written_before_it`).
- `chain-currency-sweep-check` on the branch tip before (`96e3e94310`) and after (`df6253ad01`), on a scratch clone,
  `--json`, exit 0 and `{"findings": [], "errors": [], "retired": []}` both times, byte-identical; no station turns
  red. No other reader of `_CITED_ID` or `_CITED_PATH` exists (a search of the tree finds only
  `_is_citation_rewrite`; the steward persona test has its own regex of the same name).

**Suites** (start `6211c987f1`, end `7a16b89d6b`, one run of each for both Stories, in the lane's scratch folder
`w3-doctor-a/`): doctor's package half 3219 passed, then 3220 passed (the schema test is the one new); the live half
1631 passed and one failing id, `tests/unit/test_check_speed_budget.py::test_doctor_check_completes_within_the_five_second_budget`
(6.5 s against 5 s on a machine at load 35 to 65), at the start and at the end, no new id; `tests/scripts` files of both
Stories 157 passed, then 187; six more `tests/scripts` files that read the map or the fleet scan, 685 passed; the core
ratchet 18 passed and the steward ratchet 69 passed, both times.

### Reviews and `done`, 2026-12-17 (the lead session)

- One full review, by a separate session (operator ruling (bx)), with Story 30.6 of the same lane: 83.16 PASS, no
  send-back, four low deferrals. As the reviewer measured: `test_fleet_scan_fold_dating.py` 56 passed, and 20 failed,
  36 passed against the base's `fleet_scan.py`; 16 mutants, 13 killed and 3 survived (one equivalent); on real history
  the per-hunk rule flips nothing on Story 165.13's citation rewrite (`edef7ec09d`, 1023 files) or the fold's repair
  (`99f034b36b`, 612 files), and 581 files of the fold itself (`1030de6cba`), none of a content-dated stage;
  `scan_fleet` old and new on the lane's tree, 182 rows, 0 differ; `chain_currency_sweep_check.py --json` exit 0,
  byte-identical to the build's. The swapped-path deferral the build left is sound, as the reviewer judged it.
- Decision of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the plan's list of edit cases describes the made-up prefix of one test row without writing it
  as a capability id, which the citation check named (`ade20e3b14`).
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `3bc45ddada` (lane commits
  `df6253ad01`, `7a16b89d6b` and `0ae2170520`, with Story 30.6's).
- Open: four low deferrals (above): the swapped-path case, three ids `_CITED_ID` misses, the untested masking and
  multi-hunk call site, and the old fold's renumber read as an edit. DW-doctor-83-10-2 is resolved in the wave's
  closeout for the two cases this Story closes.

## Spec Change Log

None: DOCTOR-CAP-22 is realized with no text change.
