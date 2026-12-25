---
title: "a capability cited by a station's bare name takes its prefixed id"
ticket: 21
status: done
---

# 164.21 result

The entry covers `STEWRD-CAP-195`.

## Verification & AC Proof

`R` is `scripts/cap_citation_rewrite.py`, `C` is `scripts/cap_citation_check.py`, `L` is
`scripts/cap_citation_files.toml`, `TR` and `TC` are `tests/scripts/test_cap_citation_rewrite.py` and
`tests/scripts/test_cap_citation_check.py`, `S` is the builder's scratch folder,
`~/.cache/pyforge-w46/build-steward-164`. The branch is `w46d-steward-164-cite`, its base `e68b3f6c`. The first build,
of 2026-12-24, read the possessive as it reads the plain form. The second, of 2026-12-25, leaves the possessive as
written, by the lead's decision (steward's memlog, the first line `Surface reconcile 2026-12-25`). The third, of
2026-12-25, follows the independent review (FAIL): it leaves a citation split over two lines as written too (the
memlog's second line of that date).

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| V1: the prefixed id for a bare `CAP-n` right after each of the eight names | `R:192`, `R:206`, `R:553`, `R:632` | `test_a_bare_id_right_after_a_stations_name_is_that_stations_own` (`TR:323`), 40 cases: eight names by five forms, one in capitals | passed |
| V1: a list the form begins, and a later bare id on its line | `R:206`, `R:730` | `test_a_stations_name_begins_a_list_and_names_a_spec_as_a_specs_name_does` (`TR:360`), 4 cases | passed |
| V1: the guard on an item cited under another prefix reads the form | `R:691` | `test_a_citation_by_a_stations_name_guards_its_item_as_a_specs_name_does` (`TR:505`) | passed |
| V1: the eight names and their prefixes, from the real map | `R:192` | `test_the_real_map_gives_the_eight_stations_and_each_ones_prefix` (`TR:472`) | passed |
| V1: `core`, `guild`, `unifying`, a colon, words between, a longer word, a module's name, a path and a quoted word are not read | `R:110` | `test_no_other_word_is_read_as_a_station` (`TR:467`), 10 cases | passed |
| V2: a number the Spec does not have is named and stays | `R:206` | `test_a_number_the_stations_spec_does_not_have_is_named_and_stays` (`TR:376`), 3 cases | passed |
| V3: a possessive stays as written, and is named with the station's own id as one reading | `R:110`, `R:220`, `R:257` | `test_a_stations_possessive_stays_as_written_and_is_named_with_its_own_id` (`TR:396`), 48 cases: eight names by six forms | passed |
| V3: a list the possessive begins, a later bare id on its line, a Spec's name beside it, `atlas' CAP-n`, and `before = written + not resolved` | `R:110`, `R:610` | `test_what_stands_beside_a_stations_possessive` (`TR:443`), 5 cases | passed |
| V4: the check fails on a new one of either form in a live file, and on the possessive after `--write` | `C:48`, `C:83` | `test_exits_1_on_a_new_citation_by_a_stations_bare_name` (`TC:69`) | passed |
| V5: the check exits 0 on the tree | the rewritten files | `pixi run --frozen -e pyforge-guild cap-citation-check` | exit 0 |
| V6: each file kept in the old form stands in `L` | `L:36`, `L:37`, `L:83`, and the `[elsewhere]` entries as they stood | `python scripts/cap_citation_rewrite.py --list` | the two decks `dated`; `.agents/skills/conda-forge-expert/tests/meta/test_no_retired_bmad_skill_ids.py` and `docs/governance/guild-roster.json` `elsewhere`; `scripts/bmad_v7_fold_guild.py`, whose two lines `L:83` keeps, is not printed |
| V7: a citation split over two lines stays as written and is named: the name whole or cut at a hyphen, a station's name, an alias, a name before a prefixed id, five comment markers | `R:114`, `R:116`, `R:226`, `R:257`, `R:762`, `R:785` | `test_a_citation_split_over_two_lines_stays_as_written_and_is_named` (`TR:569`), 9 cases | passed |
| V7: its list, a possessive, an unknown number, and what is no split citation (a bracket before a prefixed id, an empty line between, a full stop, an unlisted Spec, a lone hyphen, a line of code); its guard on an item | `R:610`, `R:691`, `R:730` | `test_what_stands_beside_a_split_citation` (`TR:602`), 9 cases; `test_a_line_of_code_begins_no_split_citation` (`TR:611`); `test_a_citation_split_over_two_lines_guards_its_item_too` (`TR:517`) | passed |
| V8: the check fails on a split citation and on the head of a list a station's name begins and the map cannot place (`steward CAP-195` and a number no Spec has), and not on such a list of a Spec's name | `R:930`, `C:48`, `C:83` | `test_exits_1_on_a_split_citation_and_on_a_list_a_stations_name_begins` (`TC:94`) | passed |

### The two ways the form could be given

| Way | Command | Observed Result |
| --- | --- | --- |
| the bare name in each station row's `cited_by` | `.pixi/envs/pyforge-guild/bin/python S/way_a.py --a`, which runs `scripts/ad_citation_check.py` with those names added in memory | exit 1; `39 distinct broken citation(s)`; among them `cites doctor:CAP-77, which docs/foundry/capability-id-map.yaml lacks` and `cites marshal:CAP-270, which ... lacks` |
| the map as it stands, the way built | the same script without `--a` | exit 0; `26 distinct broken citation(s)`, `26 baselined` |

`scripts/ad_citation_check.py:209` reads a bare `CAP-n` with no regard to the word before it, and `:703` skips a
qualifier with a space unless it starts with `spec-`.

### Citations changed

`S/measure2.py` plans each live file's text of `e68b3f6c` with `R` of the third build. Its last line:
`before 119 written 19 in 14 files; not resolved 100`. Among the 100 it prints nine possessives and 48 split citations.

| Changed by | Citations | Files | Evidence |
| --- | --- | --- | --- |
| `R`, the plain form and the one bare id read from it | 19 | 14 | `S/measure3.txt` |
| hand, a possessive that means a guild Spec's capability | 5 | 5 | `FTFLAG-CAP-7` in the retrofit switch tests of atlas, marshal and scribe (each docstring named it); `GATCOV-CAP-3` and `FTFLAG-CAP-2` in core's two companions (each docstring names the Spec's folder) |
| hand, a possessive that means a capability of `pyforge-unifying-strategy` | 1 | 1 | `UNIFY-CAP-18` in marshal's `core/planning_graph.py` (`src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store.py:50` takes its hook spec from `pyforge.core.hooks`, to which `src/shared/packages/pyforge-core/README.md:33` gives that id) |
| hand, a possessive that means the station's own, and one bare id after it | 4 | 3 | `HERALD-CAP-4` in herald's `test_public_contract.py`, `DOCTOR-CAP-93` in marshal's `test_challenge_core.py`, `ATLAS-CAP-5` twice on one line of marshal's `test_factory_challenge.py`. The first build's `--write` wrote these four |
| hand, name and number on two lines | 48 | 43 | `src/platform/config/object_storage.py` in the first build. The other 47, in 42 files, are what `cap_citation_check.py` named before the third build's corrections (`S/split.txt`). Four of them the first build's `--write` had broken: marshal's `cli/context.py` twice, `core/context_bundle.py` and `core/findings.py`. One stands in a generated page: steward's `cli.py` holds its text, and `docs-station-cli` wrote `docs/reference/station-cheat-sheet.md` |
| `R`, a bare id after one of those 47 | 7 | 3 | the output of `--write`: `3 file(s) rewritten`, `continued 4, named 3`; `HERALD-CAP-33`, `-35`, `-53`, `-55` and `-66` in `docs-site/src/lib/herald-pages.ts`, `scripts/deck_export.py` and herald's `tests/unit/test_refresh.py` |
| hand, a fixture's comment, by the lead | 1 | 1 | `STEWRD-CAP-15` at `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_config.py:337` |
| hand, a station's name with a colon | 2 | 1 | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/refs.py:7`: `MARSHL-CAP-270`, `MARSHL-CAP-271` |
| hand, a deck's style comment | 2 | 2 | `scripts/deck_currency.py --root . --deck pyforge-steward`: the same output before and after |

With the poster's comment changed too, `deck_currency.py` printed `verdict   drifted: 1 finding(s)`, an `input-hash` on
the infographic deck's stamp; the poster was put back.

### Citations kept in the old form

| Citation | Rule | Evidence |
| --- | --- | --- |
| `atlas CAP-20`, `docs/governance/guild-roster.json:143` | `L:62`: `the operator's: the session denials and protected refs; a change is a text for the lead` | `--list` prints the file as `elsewhere`, with 11 citations |
| a style comment of steward's poster and of its infographic deck, under `presentations/pyforge-steward/project/` | `L:36`, `L:37`: the deck's stamp holds the poster's hash | `--list` prints both as `dated` |

### Red run

`.pixi/envs/pyforge-guild/bin/python -m pytest tests/scripts/test_cap_citation_rewrite.py tests/scripts/test_cap_citation_check.py -q -n 0`,
the tests of the third build on `R` and `C` of the second.

```
36 failed, 172 passed in 11.15s
exit=1
```

The tests of the second build on `R` and `C` as they stood at `e68b3f6c`: `86 failed, 81 passed`, exit 1.

### Green run

The same command on `R` and `C` of the third build.

```
208 passed in 11.20s
exit=0
```

### Gates on the third build

| Gate | Exit | Result |
| --- | --- | --- |
| `pixi run --frozen -e pyforge-guild docs-currency-check`, after the corrected files were committed | 2 | 18 `fail`s, `docs-currency-authored-stale`: 18 pages list a file whose comment or help text changed. A script compared each page with that diff (`S/pages.json`): no page holds six words in a row of a line that changed. The eleven sources' diffs, the passages that name a changed file and the lines that cite a capability were read; the pages were not read from end to end. Their `verified:` dates moved to 2026-12-25 |
| the same, after those pages, and two that list one of them, were committed | 0 | |
| the same, after the id map's marker was committed | 2 | one `fail`: `docs/explanation/the-tier-model-and-data-flow.md` lists the id map. Its one sentence on the map (line 36) says the map gives each old id its prefixed id; its date moved |
| the same, on the last commit's tree | 0 | |
| `pixi run --frozen -e pyforge-guild ad-citation-check`, with an example number in this file | 1 | one `NEW`: this file cited a number steward does not define; the example's text was changed |
| the same, after that change | 0 | `26 distinct broken citation(s)`, `26 baselined` |
| `pyforge steward preflight prove-row DW-steward-165-13-4 --station pyforge-steward --per-hunk`, before `_by_hand` was moved | 1 | `is unpinned (unjudged on a hunk that is not a pure add)` |
| the same, after the move | 0 | `is proved`; without the fix: fails; with it: passes |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | |
| `cap-citation-check`, `spec-lint-check`, `chain-completeness-check`, `deferred-work-check`, `ticket-trace-check`, each by its pixi task, one at a time | 0 | |
| `pixi run --frozen -e pyforge-guild docs-roadmap` | 0 | `docs/reference/roadmap.md` written: steward Epic 164 stands under `Now`, and steward's open rows are 372 |
| steward's `tests/unit/test_cli.py`, `tests/unit/test_session.py` and `tests/meta/test_cap_citations.py`, in `pyforge-steward` | 0 | 150 passed, 1 skipped |
| `tests/scripts/test_docs_station_cli.py` | 0 | 10 passed |
| `ast` of the 33 Python files of the corrected-citations commit, docstrings blanked, before and after | 0 | one differs: steward's `cli.py`, the help text of `session` |
### Gates on the first build, not repeated

| Gate | Exit | Result |
| --- | --- | --- |
| `pixi run --frozen -e pyforge-steward pyforge-steward-test`, beside the live suite and the detectors | 1 | first half 3066 passed, 3 skipped; second half `test_three_sleeping_lanes_finish_under_two_seconds_with_overlapping_offsets` failed on `assert 3.7091467489954084 < 2.0`, 32 passed |
| the second half again, alone: `pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_concurrency.py -q -n 0` | 0 | 33 passed |
| `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` | 0 | 2743 passed, 4 skipped; then 75 passed |
| steward's `test_station_tests_trigger_map.py` and `test_cap_citations.py` | 0 | 72 passed; 23 passed |
| `tests/scripts/test_docs_pixi_tasks.py`, `tests/scripts/test_ad_citation_check.py`, with `TR` and `TC` of the first build | 0 | 188 passed |
| atlas's `test_retrofit_flags.py` | 0 | 10 passed |
| core's two `ci_trigger_companion` files, in `pyforge-guild` | 0 | 12 passed |
| herald's `test_public_contract.py` and `test_docs_site_nav.py` | 0 | 44 passed; 14 passed, 1 skipped |
| marshal's `test_challenge_core.py`, `test_factory_challenge.py` and `test_retrofit_flags.py` | 0 | 158, 129 and 78 passed |
| scribe's `test_retrofit_flags.py` and `test_team_memory_currency.py` | 0 | 115 passed |
| `scripts/docs_pixi_tasks.py --check` | 0 | `current` |
| `pixi project export conda-environment -e build`, compared with `environment.yaml` | 0 | the same text |

## Not run or not verified

- Any station's suite on the second and the third build; steward's two ran on the first.
- The suites of atlas, doctor, herald, marshal, mason, scribe, warden, core and the testing kit.
- `src/platform/tests/test_object_store_seam.py`, whose docstring changed: no platform environment is installed here.
- The docs site's own build and checks; five of its files changed (four in a comment, `nav.ts` also in the text
  of an error).
- `detectors-ci`, `pr-preflight` and `spec_surface_check.py`.
- A station's name with a colon (`marshal:CAP-270`) in a live file: `R` and `C` do not read it.
- A list whose ids stand on two lines (`spec-x CAP-1,` and `CAP-2` below): the second line's id is read alone.
- `` steward `CAP-165` ``: `R` writes the id and leaves the closing backtick, as it does after a Spec's name.

## Follow-ups

- A comment of the conda-forge-expert surface names the wrong capability by a station's possessive: `Steward's CAP-1 pre-flight release catalog` at `.agents/skills/conda-forge-expert/tests/meta/test_no_retired_bmad_skill_ids.py:187`. The words fit `STEWRD-CAP-9`, the BMAD pre-flight's report of each retired skill (`spec-bmad-method-core-upgrade CAP-1` in the map), and `STEWRD-CAP-1` is `steward keys`. The surface changes by a `retro:` commit, so the id moves with mason's next one. Severity: low.
- A `CAP-n` with no Spec's and no station's name right before it stays in live files, and neither script counts or changes it (`scripts/cap_citation_rewrite.py:45`, their docstring). Measured on 2026-12-25 with a script that reads through their planner: 3,586 unprefixed `CAP-n` in 976 live files that neither script changes or names, 2,868 of them under `src/shared/packages/`; 134 stand right after `<station> Story N.M` and a bracket, a slash, a comma or a semicolon, as in `steward Story N.M (CAP-n)`. The count takes in 156 later ids of a list whose first id is unread, and 186 that stand after a Spec's name written in capitals, as in `SPEC-pyforge-core CAP-5`; it leaves out the ids that continue a prefixed or qualified citation, those after a Spec's name in small letters that the map does not list, and the 16 bare ids the rewrite prints. The success line of STEWRD-CAP-195 asks that no live file cites a capability in a form of before the move, and the map lists no such form, so somebody has to decide whether a bare `CAP-n` is one, and which Spec each of them means. Severity: medium.
- Neither script reads 287 live citations that name a Spec: 96 as `SPEC-pyforge-core CAP-n` in 70 files (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/admission.py:156`), 90 after another Spec's name in capitals in 51 files (`.gitignore:31`, `SPEC-marshal-token-economy CAP-2`), and 101 after the small-letter name of a Spec that was folded into a station's in 65 files (`.github/workflows/detectors.yml:287`, `spec-conda-forge-expert-rebuild CAP-3`). `docs/foundry/capability-id-map.yaml` gives the new id for 282 of them: the 96 by the row `CORE` of its `prefixes`, the others by `cited_as`; 5 have no row there. The 186 in capitals are inside the count of the bullet above, the 101 are not. Counted on 2026-12-25 by the second closure check of Epic 164, through the rewrite's own file list. Severity: low.
- The reader over two lines has edges that no live file reaches (`scripts/cap_citation_rewrite.py:114`): it knows the comment markers `#`, `#:`, `//`, `*` and `>` only, so after `##`, `--` or `;` a citation whose Spec's name is cut at the line's end is still rewritten and leaves the half name; `pyforge-` alone at a line's end does the same; and outside Python a line such as `station: steward` above a comment that starts with `CAP-5` is a false alarm. Severity: low.
- An id inside a Python string is read by neither script beyond the ones DW-steward-165-13 counts: 572 mentions in 103 live `.py` files stand with no name before them, 106 of them in 38 files outside the tests. `scripts/cap_citation_rewrite.py:45` reads comments and docstrings only. Found by the second closure check of Epic 164. Severity: low.
- The tag `pre-bmad-v7` is no longer on GitHub: `git ls-remote --tags origin` on 2026-12-25 lists `pages-site` and `substrate-nightly` only. The repository was created again on 2026-12-20 from one commit, after the move, so the last v6 commit is not in it. `docs/governance/guild-roster.json:450` and `docs/governance/rulesets/protected-refs.json:85` still protect the tag, and `docs/how-to/cut-over-to-bmad-v7.md:107` still checks the merge against it. The success line of STEWRD-CAP-199 names the tag. Severity: low.
- The active `pyforge-doctor` skill 0.1.8 cites the station contract by its v6 path (`.agents/skills/pyforge-doctor/0.1.8/pyforge-doctor/SKILL.md:125`) until the operator's attended rebuild with `skf-update-skill`; `scripts/v6_planning_path_baseline.toml:74` gives that reason and no open row tracked it. Severity: low.

## Review

Two rounds by one independent reviewer, who did not build the bug. The report is in the scratch folder `review-164-21` of this effort.

- Round 1, 2026-12-25, read `e68b3f6c..1df2a8af` and ended with FAIL (code): the rewrite had broken four citations whose Spec's name was cut at a line's end. It checked each changed citation against its text and the map and found no wrong id. The third build answers it.
- Round 2, 2026-12-25, read the third build and ended with FAIL (wording): the count under `Follow-ups` broke its own stated rule. It found the first round's fault gone, each id written by hand right, every mutant red and `prove-row` at exit 0. Under the operator's rule of 2026-12-24 for this effort, the lead corrected the text and closed the review. The reviewer did not read those corrections.

| Point of round 2 | What the lead did |
| --- | --- |
| 1, the count of bare `CAP-n` | the reviewer's text, in the bullet above and in the ledger row it gives |
| 2, a Spec's name in capitals, older than this bug | a bullet of its own, and its row; the epic's second closure check added the small-letter names to it |
| 3, edges no live file reaches | a bullet of its own, and its row |
| the nit on `DW-steward-165-13-2` | nothing: its first line keeps the count of the day it was written, and its `verified:` line of 2026-12-25 gives 39 |
| the message of commit 830dd228 | the commit was replayed with a message that says what was read |

Verdict: closed by the lead under the operator's rule of 2026-12-24 for a review that fails on wording alone.
