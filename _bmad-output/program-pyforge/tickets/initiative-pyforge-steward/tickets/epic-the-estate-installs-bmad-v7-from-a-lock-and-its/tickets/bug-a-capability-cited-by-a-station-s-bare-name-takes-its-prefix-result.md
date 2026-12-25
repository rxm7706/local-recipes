---
title: "a capability cited by a station's bare name takes its prefixed id"
ticket: 21
status: in-review
---

# 164.21 result

The entry covers `STEWRD-CAP-195`.

## Verification & AC Proof

`R` is `scripts/cap_citation_rewrite.py`, `C` is `scripts/cap_citation_check.py`, `L` is
`scripts/cap_citation_files.toml`, `TR` and `TC` are `tests/scripts/test_cap_citation_rewrite.py` and
`tests/scripts/test_cap_citation_check.py`, `S` is the builder's scratch folder,
`~/.cache/pyforge-w46/build-steward-164`. The branch is `w46d-steward-164-cite`, its base `e68b3f6c`. The first build,
of 2026-12-24, read the possessive as it reads the plain form. The second, of 2026-12-25, leaves the possessive as
written, by the lead's decision (steward's memlog, the line `Surface reconcile 2026-12-25`).

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| V1: the prefixed id for a bare `CAP-n` right after each of the eight names | `R:183`, `R:197`, `R:495`, `R:571` | `test_a_bare_id_right_after_a_stations_name_is_that_stations_own` (`TR:322`), 32 cases: eight names by four forms | red run: 32 failed. Green run: 32 passed |
| V1: a list the form begins, and a later bare id on its line | `R:197`, `R:666` | `test_a_stations_name_begins_a_list_and_names_a_spec_as_a_specs_name_does` (`TR:354`), 4 cases | red run: 4 failed. Green run: 4 passed |
| V1: the guard on an item cited under another prefix reads the form | `R:628` | `test_a_citation_by_a_stations_name_guards_its_item_as_a_specs_name_does` (`TR:490`) | red run: failed. Green run: passed |
| V1: the eight names and their prefixes, from the real map | `R:183` | `test_the_real_map_gives_the_eight_stations_and_each_ones_prefix` (`TR:457`) | red run: failed. Green run: passed |
| V1: `core`, `guild`, `unifying`, a colon, words between, a longer word | `R:197` | `test_no_other_word_is_read_as_a_station` (`TR:452`), 7 cases | passed in the red run and in the green run |
| V2: a number the Spec does not have is named and stays | `R:197` | `test_a_number_the_stations_spec_does_not_have_is_named_and_stays` (`TR:370`), 3 cases | red run: 3 failed. Green run: 3 passed |
| V3: a possessive stays as written, and is named with the station's own id as one reading | `R:105`, `R:208`, `R:695` | `test_a_stations_possessive_stays_as_written_and_is_named_with_its_own_id` (`TR:389`), 40 cases: eight names by five forms | red run: 40 failed. Green run: 40 passed |
| V3: a list the possessive begins, a later bare id on its line, a Spec's name beside it, and `before = written + not resolved` | `R:551`, `R:695` | `test_what_stands_beside_a_stations_possessive` (`TR:431`), 4 cases | red run: 4 failed. Green run: 4 passed |
| V4: the check fails on a new one of either form in a live file, and on the possessive after `--write` | `C:46`, `C:79` | `test_exits_1_on_a_new_citation_by_a_stations_bare_name` (`TC:69`) | red run: failed. Green run: passed |
| V5: the check exits 0 on the tree | the rewritten files | `pixi run --frozen -e pyforge-guild cap-citation-check` | exit 0 |
| V6: each file kept in the old form stands in `L` | `L:36`, `L:37`, `L:83`, and the `[elsewhere]` entries as they stood | `python scripts/cap_citation_rewrite.py --list` | the two decks `dated`; `.agents/skills/conda-forge-expert/tests/meta/test_no_retired_bmad_skill_ids.py` and `docs/governance/guild-roster.json` `elsewhere`; `scripts/bmad_v7_fold_guild.py`, whose two lines `L:83` keeps, is not printed |

### The two ways the form could be given

| Way | Command | Observed Result |
| --- | --- | --- |
| the bare name in each station row's `cited_by` | `.pixi/envs/pyforge-guild/bin/python S/way_a.py --a`, which runs `scripts/ad_citation_check.py` with those names added in memory | exit 1; `39 distinct broken citation(s)`; among them `cites doctor:CAP-77, which docs/foundry/capability-id-map.yaml lacks` and `cites marshal:CAP-270, which ... lacks` |
| the map as it stands, the way built | the same script without `--a` | exit 0; `26 distinct broken citation(s)`, `26 baselined` |

`scripts/ad_citation_check.py:209` reads a bare `CAP-n` with no regard to the word before it, and `:703` skips a
qualifier with a space unless it starts with `spec-`.

### Citations changed

`S/measure2.py` plans each live file's text of `e68b3f6c` with `R` of the second build. Its last line:
`before 71 written 23 in 17 files; not resolved 48`. It prints nine possessives among the 48.

| Changed by | Citations | Files | Evidence |
| --- | --- | --- | --- |
| `R`, the plain form and the one bare id read from it | 23 | 17 | `S/measure2.txt` |
| hand, a possessive that means a guild Spec's capability | 6 | 6 | `FTFLAG-CAP-7` in the retrofit switch tests of atlas, marshal and scribe (each docstring named it); `GATCOV-CAP-3` and `FTFLAG-CAP-2` in core's two companions (each docstring names the Spec's folder); `UNIFY-CAP-18` in marshal's `core/planning_graph.py` (`src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store.py:50` takes its hook spec from `pyforge.core.hooks`, to which `src/shared/packages/pyforge-core/README.md:33` gives that id) |
| hand, a possessive that means the station's own, and one bare id after it | 4 | 3 | `HERALD-CAP-4` in herald's `test_public_contract.py`, `DOCTOR-CAP-93` in marshal's `test_challenge_core.py`, `ATLAS-CAP-5` twice on one line of marshal's `test_factory_challenge.py`. The first build's `--write` wrote these four |
| hand, name and number on two lines | 1 | 1 | `src/platform/config/object_storage.py` |
| hand, a station's name with a colon | 2 | 1 | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/refs.py:7`: `MARSHL-CAP-270`, `MARSHL-CAP-271` |
| hand, a deck's style comment | 2 | 2 | `scripts/deck_currency.py --root . --deck pyforge-steward`: the same output before and after |

With the poster's comment changed too, `deck_currency.py` printed `verdict   drifted: 1 finding(s)`, an `input-hash` on
the infographic deck's stamp; the poster was put back.

### Citations kept in the old form

| Citation | Rule | Evidence |
| --- | --- | --- |
| `atlas CAP-20`, `docs/governance/guild-roster.json:143` | `L:62`: `the operator's: the session denials and protected refs; a change is a text for the lead` | `--list` prints the file as `elsewhere`, with 11 citations |
| `steward CAP-7`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_config.py:337` | `R:50`: `a string constant is behaviour (help, output, a pattern, a fixture)` | the line is inside the constant `_REAL_BMAD_CUSTOM_CONFIG_TOML`, lines 301 to 344 by `ast`, which the test writes as a config file |

### Red run

`.pixi/envs/pyforge-guild/bin/python -m pytest tests/scripts/test_cap_citation_rewrite.py tests/scripts/test_cap_citation_check.py -q -n 0`,
the tests of the second build on `R` and `C` as they stood at `e68b3f6c`.

```
86 failed, 81 passed in 24.44s
exit=1
```

The same tests on `R` and `C` of the first build, before one case of `TR:431` was changed: `45 failed, 122 passed`,
exit 1.

### Green run

The same command on `R` and `C` of the second build.

```
167 passed in 15.39s
exit=0
```

### Gates on the second build

| Gate | Exit | Result |
| --- | --- | --- |
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 2 | one `fail`: `docs/reference/roadmap.md: stale against its generator (scripts/docs_roadmap.py)`; not regenerated |
| `pixi run --frozen -e pyforge-guild deferred-work-check`, with the two bullets under `Follow-ups` below | 2 | two `fail`s: each bullet has no tracked twin; `python scripts/deferred_work_intake.py --fix --project pyforge-steward` mints their rows and was not run |
| `pyforge steward preflight prove-row DW-steward-165-13-4 --station pyforge-steward --per-hunk` | 0 | `is proved`; without the fix: fails; with it: passes |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | |
| `cap-citation-check`, `ad-citation-check`, `spec-lint-check`, `chain-completeness-check`, `ticket-trace-check`, and `deferred-work-check` before the two bullets were written, each by its pixi task, one at a time | 0 | |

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

- Any station's suite on the second build; steward's two ran on the first.
- The suites of atlas, doctor, herald, marshal, mason, scribe, warden and core.
- `src/platform/tests/test_object_store_seam.py`, whose docstring changed: no platform environment is installed here.
- The docs site's own build and checks; three of its files changed (two in a comment, `nav.ts` also in the text of an
  error).
- `detectors-ci`, `pr-preflight` and `spec_surface_check.py`.
- A station's name at a line's end with its `CAP-n` on the next line: `R` and `C` read one line at a time.
- A station's name with a colon (`marshal:CAP-270`) in a live file: `R` and `C` do not read it.
- `atlas' CAP-n`, a possessive with no `s` after the apostrophe: `R` and `C` do not read it.

## Follow-ups

- A comment of the conda-forge-expert surface names the wrong capability by a station's possessive: `Steward's CAP-1 pre-flight release catalog` at `.agents/skills/conda-forge-expert/tests/meta/test_no_retired_bmad_skill_ids.py:187`. The words fit `STEWRD-CAP-9`, the BMAD pre-flight's report of each retired skill (`spec-bmad-method-core-upgrade CAP-1` in the map), and `STEWRD-CAP-1` is `steward keys`. The surface changes by a `retro:` commit, so the id moves with mason's next one. Severity: low.
- A fixture's comment names the wrong capability by a station's plain name: `the steward CAP-7 reconcile` at `src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_config.py:337`. The words fit `STEWRD-CAP-15`, custom-module awareness (`spec-bmad-method-core-upgrade CAP-7` in the map), and `STEWRD-CAP-7` is the install of `eval-quality`. The line is part of a string the test writes as a config file, which the rewrite does not read. Severity: low.

## Review
