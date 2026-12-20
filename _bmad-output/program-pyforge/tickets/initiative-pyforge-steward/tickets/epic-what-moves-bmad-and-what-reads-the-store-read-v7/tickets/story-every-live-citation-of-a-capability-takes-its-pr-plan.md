---
title: '165.13: every live citation of a capability takes its prefixed id'
type: chore
ticket: 13
created: '2026-12-16'
status: done
story: 165-13-every-live-citation-of-a-capability-takes-its-prefixed-id
spec: spec-pyforge-steward
difficulty: 'large'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface: ["scripts/cap_citation_rewrite.py", "scripts/cap_citation_files.toml", "scripts/cap_citation_check.py", "tests/scripts/test_cap_citation_rewrite.py", "tests/scripts/test_cap_citation_check.py", "tests/scripts/scripts-lib-test.txt", "tests/scripts/test_bmad_override_check.py", "pixi.toml", "src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/skill_forge.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py", ".claude/memory/feedback/a-full-pr-preflight-run-as-its-own-systemd-run-user-collect.md", ".claude/memory/feedback/du-counts-each-inode-once-per-invocation-and-pixi-hardlinks.md", ".claude/memory/feedback/a-retro-cfe-minor-bump-of-the-conda-forge-expert-skill-trips.md", ".github/workflows/pyforge-station-tests.yml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/foundry/capability-id-map.yaml
  - scripts/ad_citation_check.py
  - scripts/bmad_v7_fold.py
  - scripts/v6_planning_path_check.py
  - src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py
warnings: []
deferred:
  - summary: >-
      Python string constants still cite capabilities in the forms of before the move (235 citations in 48 live
      files): help text, output and fixtures are behaviour, so the rewrite reads a Python file's comments and
      docstrings only
    evidence: >-
      2026-12-16, the build of steward Story 165.13. `scripts/cap_citation_rewrite.py` reads only comments and
      docstrings of a `.py` file; planning the live Python files as plain text finds 235 citations left in string
      constants (steward 106 in 11 files, doctor 31, marshal 31, scribe 24, herald 16, the rest 27), among them the
      help text of `src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py`, which `test_cap_citations.py`
      holds to the duty's contract rows. Owner: each station's lane, or a later steward Story that rewrites help and
      output with their tests.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py:198
    severity: low
  - summary: >-
      43 citations the rewrite cannot place stay as written and are printed on every run with their reason: a
      station's name stands just before a bare id, a line names two Specs before it, a bare id the flag Spec's line
      cannot own, or a list the flag Spec begins that continues with marshal's own number (kept whole, as written)
    evidence: >-
      `python scripts/cap_citation_rewrite.py` lists each: `docs-site/src/lib/nav.ts:2` (`doctor CAP-90`),
      `pixi.toml:1500` (a line naming doctor's and herald's Specs), the eleven
      `spec-feature-flag-governance CAP-7; CAP-<n>` lists of marshal's package (each list is two of the 43, its head
      and its member), such as `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/refresh.py:385`, the
      bare `CAP-6 (c)` of `src/shared/packages/pyforge-steward/src/pyforge/steward/frames.py:52` (the same file cites
      the steward Spec's CAP-6 (c)), and one qualified citation of a fourth capability-ledger capability no Spec
      defines, recorded under `[unresolved]` in `scripts/cap_citation_files.toml`. A bare id is never a finding of the
      check; each needs a reader's judgment.
    location: docs-site/src/lib/nav.ts:2
    severity: low
  - summary: >-
      439 citations in 92 files the list sets aside as `[elsewhere]` (station skills and personas 375, decks 23, the
      operator's own files 20, instruction files and generated pages 21) wait for the Story or the operator that owns
      each file
    evidence: >-
      `python scripts/cap_citation_rewrite.py --list` prints each file with its owner in the `[elsewhere]` reason in
      `scripts/cap_citation_files.toml`; the 20 in the session hook, the guild roster and four harness settings files
      are written as a text for the lead, `file:line old -> new`, at
      `/home/rxm7706/.cache/pyforge-wave2-keep/lead-text-operator-files-steward-k2-165-13.md`.
    location: scripts/cap_citation_files.toml:37
    severity: low
  - summary: >-
      A station's bare name before a bare id (`steward CAP-165`, `mason CAP-37`) is no form the map's table lists,
      so neither the rewrite nor the check reads it: 33 such in 30 live files
    evidence: >-
      The table of `docs/foundry/capability-id-map.yaml` lists `spec-<slug>`, `<slug>` and the short aliases in
      `cited_by`, never a station's bare name, and marshal Story 139.19's `scripts/ad_citation_check.py` reads the
      same set; e.g. `docs-site/src/lib/agent-data.ts` and the project hub line of operator ruling D28. Adding the
      names would change the map's table (Story 164.4's) and the check of Story 139.19.
    location: docs/foundry/capability-id-map.yaml:16
    severity: low
  - summary: >-
      The team-memory record fleet-landing-pass-liveness cites `FR-195 CAP-2` and `CAP-3` with no Spec named, so its
      description, its hub line and its heading keep the form; the Spec could not be placed from the record
    evidence: >-
      `docs/foundry/capability-id-map.yaml` joins no form of an `FR-195` intake to a row; the record names Story
      24.2 and no Spec. Owner: scribe's team-memory lane, with the operator's reading of which Spec it meant.
    location: .claude/memory/reference/fleet-landing-pass-liveness.md:3
    severity: low
---

# Story 165.13 build plan: every live citation of a capability takes its prefixed id

## Intent

**Problem:** inside the program store the fold's repair (Story 164.4) wrote every capability id with its Spec's
prefix; outside it the estate still cited a capability in the forms of before the move (`spec-x CAP-n`,
`spec-x:CAP-n`, `fnd:CAP-n`, a bare `CAP-n` beside a Spec's name, a list one of these begins), and nothing held the
one form.

**Approach:** one script, `scripts/cap_citation_rewrite.py`, reads each form as the fold and marshal Story 139.19's
check read it (the map through `ad_citation_check._read_id_map`: its `cited_as` forms, its `dated_forms` while the id
is a row, its table's `cited_by` qualifiers; a line through `bmad_v7_fold.cite_tokens`, whose list rule is the
fold's judgment F03) and writes the id the map gives, in the files the tracked list `scripts/cap_citation_files.toml`
calls live. It holds no form, prefix or id of its own. A repository detector, `scripts/cap_citation_check.py` (pixi
task `cap-citation-check`), runs the same planner and names by file and line each citation the script would rewrite,
so the two cannot disagree. Run as `python scripts/cap_citation_rewrite.py --write` from the repository root; a
second run changes nothing.

### Readings this Story makes

- **Three kinds are rewritten.** Qualified (a `CAP-n` after a qualifier the table lists, with a colon, a space, a
  possessive or markup between); continued (a bare `CAP-n` in a list a qualified or a prefixed id begins); named (any
  other bare `CAP-n` on a line that names a Spec before it, when every Spec the line names before it is that one and
  no station's name stands just before it). A `CAP-n` on a line naming no Spec is no form the script can place:
  neither counted nor changed. A qualifier the table does not list (an absorbed Spec's `spec-marshal-token-economy`,
  `hub:`) is no form of the map's and is left, as Story 139.19's check leaves it.
- **The qualifier goes with the id outside the store** (`spec-x CAP-n` and ``` `spec-x` CAP-n ``` become `X-CAP-n`);
  where a bracket stands between, it stays and the id takes the prefix (the fold's F11 form). Inside the store the fold
  kept the qualifier (judgment F11, whose own text calls dropping it "the other reading, and the operator's to
  choose"): this is that other reading, chosen here for live files because the Story's So asks for one id form and
  the live files landed since the fold already write the plain id. The operator's to confirm.
- **Only an id that is a row of the map is written**; any other answer is listed as not placed.
- **A Python file's comments and docstrings only.** A string constant is behaviour (help, output, a pattern, a
  fixture): left, and counted as a deferral.
- **A team-memory record keeps its `**Why:**` paragraph** as written (the And's rule); its rule and its *How to apply*
  take the prefixed id. Three records cite a capability by a bare id in their rule or *How to apply*; those three
  were rewritten by hand (`STEWRD-CAP-159`, `STEWRD-CAP-5`, `MARSHL-CAP-39`), their *Why* left.
- **The list's classes.** `[dated]`: Dreams, memlogs, archive copies, retros, change logs, files or folders named by
  their date, bmad-loop's run records. `[elsewhere]`: the instruction files and harness rule files (scribe Stories
  44.5 and 44.6), the station skills and personas (a rebuild), the conda-forge-expert surface (only a sanctioned
  retro commit may touch it), recipes, the decks and the dossier (herald Stories 74.3 and 74.6), the capability
  ledger (Story 165.7), the two generated maps never edited by hand, and the operator's files (the session hook, the
  guild roster, settings files). `[kept]`: files whose subject is the forms (the map, the conversion's judgments,
  Story 139.19's check, its tests and baselines, the fold's tests, this Story's own files, test durations), and
  single lines of eight files that show a form as an example. `[unresolved]`: one qualified citation of a capability
  no Spec defines. Every other file is live.
- **The check names** a citation the script would rewrite, a qualified form the map holds no row for that the list
  does not record, and a list entry naming a file no longer tracked. A bare id the script cannot place is never a
  finding.

## Boundaries & Constraints

No `SPEC.md`, requirement line, memlog, Dream, archive copy, deferral ledger, the map, the capability ledger, the
session hook, the guild roster or a settings file is edited. The program store is not read or written but for this
plan. The output of the rewrite lands as its own commits, which the lead drops at landing and makes again with
`python scripts/cap_citation_rewrite.py --write` on the wave tip.

## Acceptance Criteria

From `archive-v6/epics.md` § Story 165.13, each Then with its test (red logs under the lane's
`/home/rxm7706/.cache/pyforge-wave2-work/lane-steward-k/red/`):

- The check exits 0 on the tree (`test_the_check_exits_0_on_this_checkout`; `python scripts/cap_citation_check.py`
  exits 0 at the tip) and exits 1 naming file and line on a planted steward Spec name before a bare number, an `fnd:` alias before a bare number and
  a bare `CAP-7` beside a Spec's name (`test_exits_1_naming_file_and_line_on_each_planted_form`), and 0 on the same
  text in a Dream entry, a memlog, a retro and an archive copy (`test_exits_0_on_the_same_text_in_a_dated_record`).
  Red: `check-untouched-tree.log`, `check-rule-removed.log`.
- Every prefixed id written is a row of the map (`test_every_prefixed_id_written_is_a_row_of_the_map`), and an id
  that is not is never written (`test_an_id_that_is_no_row_of_the_map_is_never_written`, a planted map answer).
- A second run changes nothing (`test_a_second_run_changes_nothing`; on the tree, the second `--write` rewrote 0
  files).
- The script changes no file the list calls dated (`test_write_rewrites_the_live_files_and_no_dated_record` plants
  one at a live path and holds it, with a Dream, a memlog, a retro and an archive copy).
- Count before = written + not resolved, each not resolved with a reason
  (`test_the_count_before_is_the_count_written_plus_the_count_not_resolved`; on the tree 2364 = 2333 + 31).
  Red for the rewrite's tests: `rewrite-untouched-tree.log`, `rewrite-rule-removed.log`.
- Steward's `test_cap_citations.py` reads the prefixed form (`test_a_prefixed_id_is_read_and_held_to_the_map`,
  `test_a_rewrite_to_the_prefixed_form_is_no_rekey_but_a_wrong_prefixed_id_is`, the data-file test; red:
  `capcit-prefixed-rule-removed.log`), and its comment test, red at the start, passes.

## Binding

STEWRD-CAP-195 (outside the store, every live citation takes its prefixed id by one script and one check; a dated
record stays as written), with STEWRD-CAP-197.

## Verification

- `python scripts/cap_citation_check.py` and `python scripts/cap_citation_rewrite.py` (a dry run prints each
  citation not placed and `citations before: N = written W + not resolved U`).
- `pixi run -e pyforge-guild python -m pytest tests/scripts/test_cap_citation_rewrite.py tests/scripts/test_cap_citation_check.py`
  (they import PyYAML, so they run in `scripts-lib-test`; in `pyforge-ci` they skip).
- Both halves of steward's suite in `pyforge-steward`.

## Result

Built. On the tree the rewrite wrote 2333 citations in 1022 files (1203 `spec-x CAP-n`, 827 `spec-x:CAP-n`, 67
with markup, a possessive or a bracket, 83 short aliases and one ledger form, 96 continuing a list, 56 beside a
Spec's name), listed 31 it could not place, and set aside 307 files that hold a form. The check exits 0 after it.
Steward's package half passes as at the start (2854 passed, 4 skipped; 33 passed); its live half fails 14 ids
against 15 at the start, none new, and `test_comments_and_docstrings_cite_todays_ids` repaired. Each other station's
package half and `pyforge-core`'s and the testing kit's pass; `scripts-lib-test` and `pyforge-doctor-scripts-test`
fail only the ids that fail at the start.

Fix session of 2026-12-17 (the review passed; its findings sent back as fix-now; operator ruling (ch), 'Plain prefixed
id (Recommended)': outside the store a citation is the plain prefixed id). Five fixes, each held by a test that
failed first. The wrong-owner guard: a named or continued bare id is left unresolved when the file cites that number
and item marker under another prefix (`frames.py:52` keeps its `CAP-6 (c)`). A list one id of which has no owner stays
whole as written (the eleven marshal lists). A Spec's name goes with its alias (the Spec's name before an `fnd:` alias is dropped
with the alias), and one left before its own prefixed id is dropped (eight lines). The list judges the two date-named team-memory records
live (a new `[live]` class) and the doctor resolution-lines fixture dated. `scripts/cap_citation_files.toml` is
named in `steward_live_paths` of `.github/workflows/pyforge-station-tests.yml`, so the steward trigger-map ratchet's
line for it is gone (12 reads that do not fire their job become 11; the same 7 tests fail as at the start). The
counts now: 2359 = 2316 written (continued 94, named 50, qualified 2171, qualifier 1) + 43 not resolved, 307 files set
aside; the check exits 0; a second `--write` rewrites 0 files. The steward package half passes as at the start (2854
passed, 4 skipped; 33 passed) and its live half fails the same 13 ids as at `ae118f34d5`, none new.

### Reviews and `done`, 2026-12-17 (the lead session)

- One full review (`review-steward-k-165-13.md`, PASS; its findings sent back as fix-now) and one narrow re-review of
  the fixes (`rereview-steward-k2-165-13.md`, PASS), both by one separate session (operator ruling (bx)). As the
  re-review measured: a clean re-run equals the lane's output (2359 = 2316 + 43), a second run writes nothing, 0
  mismatched ids.
- Landed on the wave-2 branch (note 269 of the lead's running notes) and merged into the execution branch with PR
  #2553. Closed on the wave-3 integration branch; STEWRD-CAP-195's capability-ledger note now says it is built.
- Open: the 20 citations in files only the operator edits
  (`/home/rxm7706/.cache/pyforge-wave2-keep/lead-text-operator-files-steward-k2-165-13.md`) and the 21 in instruction
  files and generated pages wait for their owners, as this plan's deferrals record.

## Spec Change Log

None. (The fix session of 2026-12-17 changed the script, its list, the check, their tests and one workflow list; no Spec.)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-68` (FR-69). Restored on the evidence of `archive-v6/epics.md` line 12161, the archived Story 165.13's `**FR/AD:**` field: spec-pyforge-steward CAP-195 (as rewritten 2026-12-07 for operator rulings (aj) and (be) of that day); FR-69; works with spec-pyforge-stewa
