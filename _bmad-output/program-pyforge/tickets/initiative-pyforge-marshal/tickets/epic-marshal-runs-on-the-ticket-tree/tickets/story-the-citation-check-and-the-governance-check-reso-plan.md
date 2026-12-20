---
title: "139.19: the citation check and the governance check resolve ids and names after the fold"
type: chore
ticket: 19
created: '2026-12-12'
status: done
story: 139-19-the-citation-check-and-the-governance-check-resolve-ids-and-names-after-the-fold
spec: spec-pyforge-marshal
difficulty: 'medium'
risk: 'low'
review_loop_iteration: 1
followup_review_recommended: false
surface: ["scripts/ad_citation_check.py", "scripts/.ad-citation-baseline.json", "tests/scripts/test_ad_citation_check.py", "scripts/governance_currency_check.py", "tests/scripts/test_governance_currency_check.py", "scripts/.cap-citation-baseline.json", "tests/scripts/scripts-lib-test.txt", "docs/foundry/capability-id-map.yaml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/foundry/capability-id-map.yaml
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - skills-lock.json
  - tests/scripts/test_pyforge_ci_is_stdlib_only.py
warnings: []
deferred:
  - summary: >-
      The guild's prose is not read for bare ids: its memlog and two archived Specs hold 18 bare decision ids and 71
      bare capability ids that resolve in no guild Spec (the guild has no spine); prefixed and qualified ids there are
      read. Owner: steward Story 165.13, which prefixes the live citations; the check then reads bare ids there.
    evidence: |-
      2026-12-12, measured with the check's rules on the guild initiative: 68 of the 71 bare capability ids are in its
      `.memlog.md`, the merged memlog of the four governance Specs, which no check read before the fold
      (`docs/governance/` was never scanned). The review of 2026-12-16 judged it outside this Story's Then.
      2026-12-12, the separate review of Story 139.19: owner steward Story 165.13, which prefixes the live
      citations, after which the check reads bare ids there. Read at the close: the skip for the guild's decision
      ids is `scripts/ad_citation_check.py` line 571 (`if name == _GUILD:`) and the skip for its bare capability ids
      is line 661 (`if name != _GUILD:`); the review named them at lines 472 and 562 before the fix moved them.
    location: scripts/ad_citation_check.py:571
    severity: medium
  - summary: >-
      A misspelt station Spec qualifier on a capability citation is not a finding: the check reads a qualifier only
      when the table of prefixes lists it, so a station Spec's prefix with a mistyped station name passes.
    evidence: |-
      2026-12-16, tried and reverted: reading every unlisted station-Spec qualifier as a finding adds eight NEW rows on
      this tree, all of one closed Spec that herald's dated records cite (its memlog, its rekey record, two plans)
      (the tried run: 38 NEW rows, 30 before it).
      2026-12-12, the separate review of Story 139.19 (the narrow re-review): the conclusion first drawn here, that
      the rule needs the table to list closed Specs or a baseline for them because a typo and a closed Spec are told
      apart only by the table, is wrong. A rule that flags an unlisted `spec-pyforge-*` or `pyforge-*` qualifier only
      when its form is in neither the rows' `cited_as` nor the map's `dated_forms` adds 0 NEW rows. The lead session
      builds that rule, with its test, as a fix-now in the wave 2 integration change. Read at the close, line 682 is
      the `if` that skips a qualifier the table does not list.
    location: scripts/ad_citation_check.py:682
    severity: low
  - summary: >-
      The baseline's reason for the retired steward requirement prefix says the id was never defined by its Spec,
      but the steward initiative defines its successor.
    evidence: |-
      2026-12-12, the separate review of Story 139.19 (the narrow re-review, a low note). In
      `scripts/.cap-citation-baseline.json` the entry for the steward memlog's citation of that prefix's requirement
      12 (`at`: the steward `.memlog.md` line 1621) carries the reason "dated record cites an id its Spec never
      defined"; the steward initiative ticket defines `STEWRD-REQ-12` (line 51). The file is the check's data and
      this close edits no script or baseline; the review named no owner.
    location: scripts/.cap-citation-baseline.json:46
    severity: low
  - summary: >-
      Doctor's `docs_currency` mirror still resolves a skill under `.claude/skills/`, which the governance check no
      longer reads.
    evidence: |-
      2026-12-12, read: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py` line 493
      builds `target / ".claude" / "skills" / name`; it mirrors `scripts/governance_currency_check.py`, which this
      Story moved to `.agents/skills/` and `skills-lock.json`.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py:493
    severity: low
---

<intent-contract>

## Intent

**Problem:** `scripts/ad_citation_check.py` reads each project's capabilities from the `## Capabilities` block of a
`planning-artifacts/specs/*/SPEC.md` and its spines from `planning-artifacts/architecture/`, both gone after the fold:
on `8d1da2b825` it defines no AD and no CAP, so all 1,178 station-source citations fail and the two runbooks left in
the project folders report eight NEW rows. It reads no prefixed id and no qualified CAP citation at all.
`scripts/governance_currency_check.py` resolves a skill against `.claude/skills/`, which the move emptied, and does not
govern the sync runbook.

**Approach:** the citation check walks `pyforge.core.planning_store.initiatives()`, the guild's among them. A
capability is a requirement line of the initiative ticket (`- <PREFIX>-CAP-<n>:`, `- <PREFIX>-REQ-<n> (FR-<n>):`); the
table of prefixes and the rows of `docs/foundry/capability-id-map.yaml` are read on every run, no copy kept. A
prefixed id resolves directly (its prefix in the table, a requirement line defining it); a bare or parenthesised id
resolves in its own initiative against every Spec the table gives that initiative; a qualified citation whose
qualifier the table lists (a Spec's name before a colon or a space, or a short ledger prefix before a colon) resolves
through the rows' `cited_as`, or through the map's `dated_forms`, the forms a dated record cites that no row can carry. A spine
is an initiative's dated `architecture-<project>-<date>/` run folder or `ARCHITECTURE-SPINE.md` in a companion folder
the table names; the files read are the initiative's Markdown and a station's project-folder top-level files. The
guild's prose is read for prefixed and qualified citations only (four Specs, no spine). Both baselines are re-keyed to
the paths the fold moved their files to and shrink. The governance check resolves a skill in `.agents/skills/` (a
linked folder counts) or among `skills-lock.json`'s keys, and governs marshal's initiative `SYNC-RUNBOOK.md`. PyYAML
reads the map, so the citation test file guards on it and joins `scripts-lib-test`. Tests first, red.

Ledger key: `139-19-the-citation-check-and-the-governance-check-resolve-ids-and-names-after-the-fold`. Type / Effort /
Deps: chore / M / S-139.1, steward:S-164.4, steward:S-164.1, steward:S-164.9 (landed on `8d1da2b825`). Flag: none.

## Boundaries & Constraints

**Always:** each test first and red, its log in the lane's scratch; fixture stores under `tmp_path`, paths from
`planning_store`; no store-path literal in either script (the one-resolver guard).

**Never:** edit a governance document, a memlog, the id map (but for its one `dated_forms` key, which
`--write-dated-forms` derives and the fix after the review wrote), a requirement line or a `tickets.toml`; grow a
baseline (after its one re-base in that fix); widen an allow-list for `governance-currency`, which may stay red until scribe's Story 44.6.

## Acceptance Criteria

As the Story's Given / When / Then / And in the archived `epics.md` (`### Story 139.19:`).

## Binding

- Capability: MARSHL-CAP-112 (realized, no text change); CHNSTN-CAP-9, the citation standard (realized); no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md` (2026-12-06, 2026-12-12); released by ruling (cb).
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-guild python scripts/ad_citation_check.py` -- expected: no SOURCE row; every NEW row
  is a citation the map or a dated record carries, listed in the Result
- `pixi run --frozen -e pyforge-guild python -m pytest @tests/scripts/scripts-lib-test.txt -q` -- expected: no failing
  id the start commit lacked
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts -q` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` --
  expected: no row naming either script
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0

</intent-contract>

## Result

**Built** on `v7-w2-marshal-p`: `d82767f1fd` (the citation check, its tests, both baselines, the `scripts-lib-test`
entry) and `cf8ebce7ee` (the governance check and its tests).

- The citation check walks `planning_store.initiatives()`, the guild's among them, and reads the table of prefixes and
  the rows of `docs/foundry/capability-id-map.yaml` on every run. A prefixed id resolves directly; a bare or
  parenthesised id resolves in its own initiative against every Spec the table gives it; a qualified citation whose
  qualifier the table lists resolves through the rows' `cited_as` or the map's `dated_forms`; an open question's id,
  which carries a further number, is no capability id. Spines are an initiative's dated `architecture-<project>-<date>/` run folders and the
  `ARCHITECTURE-SPINE.md` of a companion folder the table names. The files read are each initiative's Markdown and a
  station's project-folder top-level files; the guild's prose is read for prefixed and qualified ids only. The
  exemptions for the eval-quality CLI's own documented decisions are keyed by station and path inside the initiative.
- On the tree: 222 ADs in 9 spines, 874 bare CAPs in 9 initiatives, no SOURCE row (1,178 at start). The AD baseline
  goes from 7 rows to 6: five re-keyed to the files the conversion and fold moved them to; two healed by the fold's
  repair (the unifying-strategy SPEC and `stack.md` now cite the atlas spine's decision by its qualified id); one
  added, `story-retire-provision-runner-bmad-loop-in-favour-of-m-plan.md` line 114, the never-write proof of a
  steward decision, the same text as the baselined `archive-v6/epics.md` line 543, which the conversion
  (`fa49527c64`) copied into that Story's plan. The CAP baseline goes from 14 rows to 4: the four re-keyed memlog rows
  (one atlas, three doctor); mason's ten healed, its requirement lines define them.
- At `cf8ebce7ee` the check exited 1 with 37 NEW CAP rows no baseline held, and 47 at `efc7341633`: the 10 more were
  this plan's own text quoting the forms, which the check reads as prose in marshal's initiative. The fix after the
  review (below) makes it exit 0, and its row counts are the ones it states.
- The governance check resolves a skill in `.agents/skills/` (a linked folder counts) or among `skills-lock.json`'s
  keys; `.claude/skills/` is no resolution root. It governs `SYNC-RUNBOOK.md` in marshal's initiative folder, found
  through `planning_store`.

**Then, test by test** (`tests/scripts/test_ad_citation_check.py`, `tests/scripts/test_governance_currency_check.py`):
a folded id, `test_a_folded_id_resolves_bare_or_parenthesised_in_its_initiative`; a prefixed id,
`test_a_prefixed_id_resolves_directly_in_any_initiative`; a qualified citation in a dated record,
`test_a_qualified_citation_in_a_dated_record_resolves_through_the_map`; a line derived from the PRD,
`test_a_line_derived_from_the_prd_resolves_and_the_ticket_s_own_lines_are_definitions`; a linked skill folder,
`test_a_linked_skill_folder_resolves`; a removed skill name, `test_a_removed_skill_name_is_a_finding`. The three
planted failures exit 1 naming the file and the id:
`test_a_planted_citation_the_map_lacks_fails_naming_file_and_id`,
`test_a_planted_prefixed_id_no_requirement_line_defines_fails_naming_file_and_id`,
`test_a_planted_prefix_the_table_lacks_fails_naming_file_and_id`. The baseline only shrinks in count:
`test_the_committed_baselines_only_shrink`. The runbook: `test_the_sync_runbook_is_governed_in_marshal_s_initiative`.

**Red first:** the new test files against `10fd31dbcd`'s scripts, 2026-12-12: 33 failed, 12 passed (28 citation
tests, the five new governance tests, and the live-tree governance test, red at start). Its log was written under the
lane's old tmpfs scratch, cleared on 2026-12-13, and is lost; the review re-proves red by reverting `d82767f1fd` and
`cf8ebce7ee`'s script changes.

**Bar**: start `8d1da2b825` against final `cf8ebce7ee`, both measured 2026-12-16 in one scratch clone with the
worktree's envs (`/home/rxm7706/.cache/pyforge-wave2-work/lane-marshal-p/cbar-start/` and `/home/rxm7706/.cache/pyforge-wave2-work/lane-marshal-p/cbar-final/`; the clone is deleted). The 2026-12-12
final bar was lost with the old scratch before it finished.

- marshal unit and meta half: the same 8 ids at start and end; the other non-live half: 0 and 0; the live half: the
  same 59 ids.
- `tests/scripts` in `pyforge-ci`: the same 7 ids (`test_ad_citation_check.py` skips there for want of PyYAML, as
  `test_pyforge_ci_is_stdlib_only.py` allows once `scripts-lib-test` names it); `scripts-lib-test`: the same 8 ids,
  `test_ad_citation_check.py`'s 30 tests passing among the rest.
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0 at `cf8ebce7ee`.
- Ratchets: core `test_station_exclusions_only_shrink.py` 18 passed at start and end; steward
  `test_station_tests_trigger_map.py` the same 8 failures at start and end, none naming this Story's files.
- One-resolver guard: exit 1 at start and end; its rows name only `scripts/bmad_v7_fold.py`,
  `scripts/bmad_v7_fold_check.py` and `scripts/bmad_v7_fold_guild.py`, neither check.
- `python scripts/ad_citation_check.py`: exit 1 at start (0 ADs and 0 CAPs defined, 1,178 SOURCE rows, 8 NEW rows) and
  at end (no SOURCE row, 37 NEW rows at `cf8ebce7ee` and 47 at `efc7341633`; 0 after the fix below).
- `python scripts/governance_currency_check.py`: exit 1 at start (35 findings) and end (the same 35 and the runbook's
  `missing-document`); `test_governance_currency_check.py::test_main_exits_zero_on_live_tree` red at both.
- No new failing id in any suite.

**Root handoffs:** `tests/scripts/scripts-lib-test.txt` now names `tests/scripts/test_ad_citation_check.py`; the
citation check reads `docs/foundry/capability-id-map.yaml` and the store, the governance check `skills-lock.json` and
`.agents/skills/`. If the station-tests trigger map should run `scripts-lib-test` when the id map or the lock changes,
that is steward's `ROOT_HANDOFF_INPUTS` (this lane does not edit it).

**For the lead:**

1. Decided 2026-12-16 by the lead, as the review corrected it, and built in the fix below: the forms the remode table
   maps sit in the map's `dated_forms` (outside every `cited_as`); the rest are baselined once.
2. Decision: the AD baseline's one added row (above) is the conversion's copy of a baselined citation, not a new
   defect; the count shrinks (7 to 6). Recommendation: accept it as re-keyed debt.
3. `governance-currency` stays red until scribe's Story 44.6 (25 `skill-not-found` rows naming `bmad-spec`, `bmad-prd`,
   `bmad-architecture`, `bmad-create-epics-and-stories`, `bmad-product-brief` and `bmad-sprint-planning`, 10
   `path-not-found` rows, the same as at start) and until Story 139.15's handed patch moves `SYNC-RUNBOOK.md` into
   marshal's initiative (one `missing-document` row this Story adds). `test_main_exits_zero_on_live_tree` is red at
   start and end for the same reason.

### Fix after review, 2026-12-16

The review sent Story 139.19 back: F1 (the check exits 1 with 47 NEW rows at `efc7341633`), F2 (the lead's first
decision, that every qualified form belongs in the map, was unsound) and F3 (`--repair` rewrote this plan's own
text). The lead accepted the review's correction of decision (1): the 14 derivable forms go in the map's own
`dated_forms` key, outside every `cited_as`, and the 22 rows no capability can answer are baselined once. Fix
commits on `v7-w2-marshal-p`, on `efc7341633`: `958d63571b` (this plan's text), `cb0cce894b` (the map step, the
check, the baseline, the tests), then the plan commits.

**Corrections to the Result above**, made in place:

- 47 NEW CAP rows at `efc7341633`, not 37: the 37 at `cf8ebce7ee` and 10 more from this plan's own text, which
  sits in marshal's initiative, so the check read the forms it quoted as prose (F1).
- Of the 18 distinct forms behind the 29 qualified NEW rows, 14 are derivable and 4 are not (F2). The 14 are the `pap`
  forms numbered 7 to 20: steward's remode table (`remode-2026-11-10.md`, lines 75 to 88) says each is the
  unifying strategy's capability of that number. The 4 have no target: the unifying Spec's second `daf` capability
  (its archived `SPEC.md` line 159 reads "Not absorbed -- falsified and closed"), a sixth capability under the `fnr`
  qualifier, a seventh capability of the regenerate-not-fold Spec (it defines five) and a fourth of the
  capability-ledger Spec (it defines three). The text above and the lead's first decision took all 29 rows for
  derivable; a form added to a row's `cited_as` would also make the fold's `--repair` rewrite the dated records that
  hold it, and `write_map` regenerates the rows from the fold's inventory and drops it.
- `--repair` on a scratch clone of `efc7341633` changed 3 citations of this plan's text and no other file (F3): the
  cutover Spec's ledger-prefixed form to its prefixed id, and two memlog row ids of atlas and doctor to marshal's
  prefix. The plan now quotes no bare or qualified id, and `--repair` on a scratch clone of `cb0cce894b` reports 0
  changes and leaves every file as it was (`git status --porcelain` empty).
- The red count of the new test files was 33 failed and 12 passed, not 34 and 11.

**The map step (F2).** `python scripts/ad_citation_check.py --write-dated-forms` reads the "The Unifying rename"
section of steward's remode table, accepts a row `| pap:CAP-<n> | pyforge-unifying-strategy:UNIFY-CAP-<n> |` only
when the map has a row for `UNIFY-CAP-<n>` and the initiative ticket a requirement line for it, and writes a
top-level `dated_forms` list (`form`, `id`, `source`) in `docs/foundry/capability-id-map.yaml` after `prefixes` and
before `capabilities:`, 14 entries, each `source` the remode line. It refuses a row that fails either test, naming
it, and writes nothing. The check reads the list beside `cited_as`, for an entry whose id is still a row of the map;
a `dated_forms` that is not a list of such entries is "unreadable" (exit 2). The fold's `--repair` reads only the
rows' `cited_as` and `write_map` keeps the head of the map, so neither touches the key: on a scratch clone of
`cb0cce894b`, `--repair` changed 0 files and `write_map` over the map's 969 rows changed 0 bytes.

**The baseline.** `scripts/.cap-citation-baseline.json` goes from 4 rows to 26: 13 rows of the 4 forms no capability
carries and 9 ids no requirement line defines (the fold's working ids numbered 1001 to 1006 and 2001, one
superseded steward prefix (the requirement it cites has a successor, `STEWRD-REQ-12`), one story file's id), each in a new `reasons` entry with the file and line of its first
citation and the reason "dated record cites an id its Spec never defined"; `--write-cap-baseline` keeps a row's
reason for as long as the row is found. `test_the_committed_baselines_only_shrink` is re-based once, from 14 to
26, with that reason in its docstring: these are first reads of classes the check did not read before the fold, not
re-keyed rows, and from this count on the baseline only shrinks.

**Tests, each red first** (logs under `/home/rxm7706/.cache/pyforge-wave2-work/lane-marshal-p-fix/logs/`;
`red-1-new-tests.log`: 9 failed, 31 passed on the untouched script, each failing for the missing step or key; green
at `cb0cce894b`: 40 passed):
`test_the_dated_forms_step_is_idempotent_and_changes_no_other_byte_of_the_map`;
`test_the_dated_forms_step_refuses_a_row_whose_target_is_no_capability_and_writes_nothing` (two rows: no requirement
line, no map row);
`test_a_dated_form_the_step_derived_resolves_and_one_it_did_not_is_named` (the 14 resolve, the one numbered 21 is
named);
`test_a_dated_form_resolves_only_while_its_id_is_a_row_of_the_map`;
`test_the_folds_repair_and_write_map_keep_the_dated_forms_and_rewrite_no_dated_record` (on a scratch tree; its
`cited_as` control plants the forms into the rows and shows `--repair` then rewrites the remode record, which is why
they live outside it);
`test_the_committed_dated_forms_are_what_the_step_derives_from_the_remode_table`;
`test_each_row_baselined_as_a_dated_record_s_undefined_id_names_its_line_and_its_reason`;
`test_writing_the_cap_baseline_keeps_the_reasons_of_the_rows_still_found`.

**D4, not built.** An unlisted station-Spec qualifier on a capability citation is not a finding. A test and a few
lines made it one (`red-2-d4.log`, then green), and the check then read 38 NEW rows, not 30: eight rows of one closed
Spec herald's dated records cite (`d4-measure-38-new-8-spec-pyforge-pages.log`), because only the table tells a typo
from a closed Spec. The change and its test were reverted; the second deferral says so.

**D1.** The guild's unread bare ids stay a deferral (medium; owner steward Story 165.13): the review judged them outside
this Story's Then.

**Bar**, on `cb0cce894b` against `efc7341633` (the fix's last code commit; the plan commits after it change no test or
script), measured 2026-12-16 in one scratch clone with the worktree's envs
(`/home/rxm7706/.cache/pyforge-wave2-work/lane-marshal-p-fix/cbar-start/` and `cbar-final/`):

- marshal unit and meta half: the same 8 failing ids at start and final, 14,216 passed and 17 skipped at both; the other
  non-live half: 0 and 0 (32 passed, 4 skipped); the live half: the same 59 ids (28 failed, 31 errors).
- `tests/scripts` in `pyforge-ci`: the same 7 ids, 2,109 passed and 111 skipped at both. `scripts-lib-test`: the same
  8 ids, 1,529 passed against 1,519: the ten more are this fix's new tests in a file that runs there.
- The fold's own tests (steward's `test_bmad_v7_fold.py` and `test_bmad_v7_fold_guild.py` in `pyforge-steward`, which
  also run `scripts/bmad_v7_fold_check.py`): 83 passed at start and at final.
- Ratchets: core `test_station_exclusions_only_shrink.py` 18 passed at both; steward
  `test_station_tests_trigger_map.py` the same 8 failing ids (59 passed), none naming this lane's files.
- One-resolver guard: 1 failed at both, its rows name only the fold's three scripts, neither check.
- `python scripts/ad_citation_check.py`: exit 1 at start (47 NEW rows) and exit 0 at final ("ok: no new issues; the
  baselined set is unchanged or smaller": 26 CAP rows, 6 AD rows).
- `python scripts/governance_currency_check.py`: exit 1 at both, the same 36 findings.
- `lint-types`: exit 0 on the final commit of the fix.
- No new failing id in any suite.

**Root handoffs, added by this fix:** the citation test file now imports `scripts/bmad_v7_fold.py` and reads
`_bmad/method/scripts/frontmatter.py` from the checkout to run the fold's repair on a scratch tree; it runs in
`scripts-lib-test`, not in a station package, so no station ratchet reads it. The check reads
`docs/foundry/capability-id-map.yaml`'s new key and steward's remode table through `planning_store`.

**For the lead:**

1. Surface: `docs/foundry/capability-id-map.yaml` (governed by steward's Spec, whose map it is) is now on this plan's
   Surface for its one `dated_forms` key. Reconcile line for the steward initiative's memlog: the map gained a
   top-level `dated_forms` key, derived by `scripts/ad_citation_check.py --write-dated-forms`, which `scripts/bmad_v7_fold.py`
   neither reads nor rewrites.
2. When this lane lands again on a tree whose conversion is re-run, the key is re-derived with the same command, and
   a `reasons` entry's `at` line is a line of a dated record that conversion may move: the test of the committed
   baseline names any entry whose line no longer holds the cited token. The script that derived the lines is
   `/home/rxm7706/.cache/pyforge-wave2-work/lane-marshal-p-fix/reasons.py` (a scratch script, not committed).

### Reviews and `done`, 2026-12-12 (the lead session)

The separate review (reviewer `a302a19085adff90b`, lane `v7-w2-marshal-p`, `8d1da2b825..efc7341633`, which covers
this Story and Story 139.12) sent this Story back once, on three findings: the check exited 1 with 47 NEW rows
(F1); the lead session's first decision, that every qualified form belongs in the map, was unsound, since only 14
of the 18 forms are derivable and a form added to `cited_as` makes the fold's `--repair` rewrite dated records (F2);
and `--repair` rewrote this plan's own text (F3). The fix (`efc7341633..0226a8ca05`, session `a3fe4de25eedeea82`)
passed a narrow re-review by the same reviewer. `review_loop_iteration` is 1, as the lead session set it for this
close.

Measures, as the reviewer took them. At `efc7341633`: the same failing ids as the start in every suite (marshal
unit and meta half 8, live half 59, `tests/scripts` 7, `scripts-lib-test` 8, the ratchets the same), `lint-types`
exits 0, `governance-currency` 36 findings (the 35 and the runbook's). At the re-review of the fix: `dated_forms`
holds 14 entries that match the remode table's lines 75 to 88, the step is idempotent, refuses a row with no map
row or no requirement line, and names the form numbered 21; `--repair` changed 0 files twice and `write_map` is
byte-identical; the fold's tests, 83, pass; the 22 reasoned baseline rows each hold their token and none is
derivable; the check exits 0 and exits 1 naming a planted id; 4 mutants were killed; the plans read true.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The review's correction of the first decision stands: the 14 derivable forms are the map's `dated_forms`,
   outside every `cited_as`, and the 13 unmappable and 9 undefined rows are baselined once, each with its file, line
   and reason.
2. The AD baseline's one re-keyed row (the conversion's copy of a baselined citation) is accepted; the count
   shrinks, 7 to 6.
3. `governance-currency` stays red until scribe Story 44.6 and Story 139.15's runbook move; it is checked at the
   wave's close.
4. The guild's unread bare ids (the first deferral) belong to steward Story 165.13. The qualifier rule (the
   second deferral) is built by the lead session in the wave 2 integration change; its evidence is corrected above.
5. The baseline reason for the retired steward requirement prefix says the Spec never defined the id; its successor
   exists (the third deferral, added by this close).
6. A line on the steward initiative's memlog, "Surface reconcile", records the map's new `dated_forms` key,
   which `scripts/ad_citation_check.py --write-dated-forms` derives and `scripts/bmad_v7_fold.py` neither reads nor
   rewrites; on a tree whose conversion is run again, the key is derived again with the same command.
7. No status tag moves and no capability text: no requirement line carries an unbuilt tag that names this Story,
   MARSHL-CAP-112 and CHNSTN-CAP-9 are cited as realized with no text change, `contract.md` needs no change, and no
   row of the capability ledger names this Story in its note. The memlog holds the event and no decision line.

Landed on the wave's branch by cherry-pick with Story 139.12, as 17 picks of lane `v7-w2-marshal-p`: this Story's
`c497badf61` to `08131339fe`, which is also the last pick of both. On the wave's branch the test files of both
Stories and the skill's meta tests: 341 passed, and the skill-forge test that was red before the landing. The
citation check then named two NEW rows in a plan of steward Story 164.4 that quoted the two undefined ids; the lead
session reworded them, and the check exits 0.

Stays open: four deferral entries in this plan (the guild's bare ids, medium, steward Story 165.13; the qualifier
rule, low, the wave 2 integration change; doctor's `docs_currency` mirror, low; the baseline's reason wording, low);
`governance-currency`, red until Stories 44.6 and 139.15 land. No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-p` from the Story's text in the archived `epics.md`, released by
  ruling (cb). `draft`, then `ready-for-dev`, then `in-progress`. Two files join the Surface: `scripts/.cap-citation-baseline.json`, the
  CAP class's ratchet the script reads and re-keys beside the AD one, and `tests/scripts/scripts-lib-test.txt`, which
  must name the citation test file once it guards on PyYAML (`tests/scripts/test_pyforge_ci_is_stdlib_only.py`).
- 2026-12-16: `in-review` at `cf8ebce7ee`, with the Result above. Four `deferred:` entries: the map's missing
  cited forms, the dated records' undefined ids, the guild's bare ids, and doctor's `docs_currency` mirror.
- 2026-12-16, after the review (SEND BACK): `in-review` again at the fix commits above. The surface gains
  `docs/foundry/capability-id-map.yaml`; the first two deferrals (the map's missing forms, the dated records'
  undefined ids) are closed by the map step and the one-time baseline; two entries open (D1 raised to medium, D4 new,
  low) and the doctor mirror's severity reads low.
- 2026-12-12: passed the narrow re-review of its fix; closed `done` by the lead session (see "Reviews and `done`" in
  Result). `review_loop_iteration` is 1. The qualifier deferral's evidence is corrected, one low deferral is added
  for the baseline's reason wording, and one Result sentence names the successor of the retired steward prefix.
