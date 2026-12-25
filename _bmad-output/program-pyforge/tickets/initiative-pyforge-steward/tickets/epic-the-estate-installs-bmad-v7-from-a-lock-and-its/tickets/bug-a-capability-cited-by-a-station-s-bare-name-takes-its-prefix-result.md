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
`~/.cache/pyforge-w46/build-steward-164`. All runs are of 2026-12-24, on branch `w46d-steward-164-cite`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| V1: the prefixed id for a bare `CAP-n` right after each of the eight names, with or without a possessive | `R:181`, `R:195`, `R:491`, `R:565` | `test_a_bare_id_right_after_a_stations_name_is_that_stations_own` (`TR:324`), 48 cases: eight names by six forms | red run: 48 failed. Green run: 48 passed |
| V1: a list the form begins, and a later bare id on its line | `R:195`, `R:660` | `test_a_stations_name_begins_a_list_and_names_a_spec_as_a_specs_name_does` (`TR:356`), 4 cases | red run: 4 failed. Green run: 4 passed |
| V1: the guard on an item cited under another prefix reads the form | `R:622` | `test_a_citation_by_a_stations_name_guards_its_item_as_a_specs_name_does` (`TR:430`) | red run: failed. Green run: passed |
| V1: the eight names and their prefixes, from the real map | `R:181` | `test_the_real_map_gives_the_eight_stations_and_each_ones_prefix` (`TR:397`) | red run: failed. Green run: passed |
| V1: `core`, `guild`, `unifying`, a colon, words between, a longer word | `R:195` | `test_no_other_word_is_read_as_a_station` (`TR:392`), 7 cases | passed in the red run and in the green run |
| V2: a number the Spec does not have is named and stays | `R:195` | `test_a_number_the_stations_spec_does_not_have_is_named_and_stays` (`TR:372`), 3 cases | red run: 3 failed. Green run: 3 passed |
| V3: the check fails on a new one in a live file | `C` reads through `R` | `test_exits_1_on_a_new_citation_by_a_stations_bare_name` (`TC:69`) | red run: failed, exit 0 where 1 is asked. Green run: passed |
| V4: the check exits 0 on the tree | the rewritten files, commit `1e17ed5d` | `python scripts/cap_citation_check.py` | with the changed `R`, before `L` and the files were changed: 35 findings, exit 1. At `1e17ed5d`: `ok: no live file cites a capability in a form of before the move`, exit 0 |
| V5: each file kept in the old form stands in `L` | `L:36`, `L:37`, `L:83`, and the `[elsewhere]` entries as they stood | `python scripts/cap_citation_rewrite.py --list` | the two decks `dated`; `.agents/skills/conda-forge-expert/tests/meta/test_no_retired_bmad_skill_ids.py` and `docs/governance/guild-roster.json` `elsewhere`; `scripts/bmad_v7_fold_guild.py`, whose two lines `L:83` keeps, is not printed |

### The two ways the form could be given

| Way | Command | Observed Result |
| --- | --- | --- |
| the bare name in each station row's `cited_by` | `.pixi/envs/pyforge-guild/bin/python S/way_a.py --a`, which runs `scripts/ad_citation_check.py` with those names added in memory | exit 1; `39 distinct broken citation(s)`; among them `cites doctor:CAP-77, which docs/foundry/capability-id-map.yaml lacks` and `cites marshal:CAP-270, which ... lacks` |
| the map as it stands, the way built | the same script without `--a` | exit 0; `26 distinct broken citation(s)`, `26 baselined` |

`scripts/ad_citation_check.py:209` reads a bare `CAP-n` with no regard to the word before it, and `:703` skips a
qualifier with a space unless it starts with `spec-`.

### Citations changed

| Changed by | Citations | Files | Evidence |
| --- | --- | --- | --- |
| `cap_citation_rewrite.py --write` | 27 | 20 | its output, `S/write.txt` |
| hand, the number is another Spec's | 6 | 6 | `FTFLAG-CAP-7` in the retrofit switch tests of atlas, marshal and scribe (each docstring named it); `GATCOV-CAP-3` and `FTFLAG-CAP-2` in core's two companions (each docstring names the Spec's folder); `UNIFY-CAP-18` in marshal's `core/planning_graph.py` (`src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store.py:50` takes its hook spec from `pyforge.core.hooks`, to which `src/shared/packages/pyforge-core/README.md:33` gives that id) |
| hand, name and number on two lines | 1 | 1 | `src/platform/config/object_storage.py` |
| hand, a deck's style comment | 2 | 2 | `scripts/deck_currency.py --root . --deck pyforge-steward`: the same output before and after |

With the poster's comment changed too, `deck_currency.py` printed `verdict   drifted: 1 finding(s)`, an `input-hash` on
the infographic deck's stamp; the poster was put back.

### Red run

`.pixi/envs/pyforge-guild/bin/python -m pytest tests/scripts/test_cap_citation_rewrite.py tests/scripts/test_cap_citation_check.py -q -n 0`,
the new tests on `R` as it stood at `e68b3f6c`.

```
58 failed, 81 passed in 23.67s
exit=1
```

### Green run

The same command on the changed `R`.

```
139 passed in 23.28s
exit=0
```

### Gates

| Gate | Exit | Result |
| --- | --- | --- |
| `pixi run --frozen -e pyforge-steward pyforge-steward-test`, beside the live suite and the detectors below | 1 | first half 3066 passed, 3 skipped; second half `test_three_sleeping_lanes_finish_under_two_seconds_with_overlapping_offsets` failed on `assert 3.7091467489954084 < 2.0`, 32 passed |
| the second half again, alone: `pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_concurrency.py -q -n 0` | 0 | 33 passed |
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 2 | one `fail`: `docs/reference/roadmap.md: stale against its generator (scripts/docs_roadmap.py)`; not regenerated |
| `pixi run --frozen -e pyforge-guild ticket-trace-check`, beside the two suites | 0 | one `warn`: the guild's trace timed out on the ticket store's lock |
| the same, alone | 0 | nine `ok` |
| `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` | 0 | 2743 passed, 4 skipped; then 75 passed |
| `pyforge steward preflight prove-row DW-steward-165-13-4 --station pyforge-steward --per-hunk` | 0 | `is proved`; without the fix: fails; with it: passes |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | |
| `cap-citation-check`, `ad-citation-check`, `spec-lint-check`, `chain-completeness-check`, `deferred-work-check`, each by its pixi task | 0 | |
| steward's `test_station_tests_trigger_map.py` and `test_cap_citations.py` | 0 | 72 passed; 23 passed |
| `TR`, `TC`, `tests/scripts/test_docs_pixi_tasks.py`, `tests/scripts/test_ad_citation_check.py` | 0 | 188 passed |
| atlas's `test_retrofit_flags.py` | 0 | 10 passed |
| core's two `ci_trigger_companion` files, in `pyforge-guild` | 0 | 12 passed |
| herald's `test_public_contract.py` and `test_docs_site_nav.py` | 0 | 44 passed; 14 passed, 1 skipped |
| marshal's `test_challenge_core.py`, `test_factory_challenge.py` and `test_retrofit_flags.py` | 0 | 158, 129 and 78 passed |
| scribe's `test_retrofit_flags.py` and `test_team_memory_currency.py` | 0 | 115 passed |
| `scripts/docs_pixi_tasks.py --check` | 0 | `current` |
| `pixi project export conda-environment -e build`, compared with `environment.yaml` | 0 | the same text |

## Not run or not verified

- The suites of atlas, doctor, herald, marshal, mason, scribe, warden and core.
- `src/platform/tests/test_object_store_seam.py`, whose docstring changed: no platform environment is installed here.
- The docs site's own build and checks; three of its files changed (two in a comment, `nav.ts` also in the text of an
  error).
- `detectors-ci`, `pr-preflight` and `spec_surface_check.py`.
- A station's name at a line's end with its `CAP-n` on the next line: `R` and `C` read one line at a time.
- `marshal:CAP-270 / marshal:CAP-271` at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/refs.py:7`: a
  station's name with a colon, which `R` and `C` do not read.
- `Steward's CAP-1` at `.agents/skills/conda-forge-expert/tests/meta/test_no_retired_bmad_skill_ids.py:187` stays:
  its words are the pre-flight release catalog's, `STEWRD-CAP-9` in the map (`spec-bmad-method-core-upgrade CAP-1`),
  and the reading here would give `STEWRD-CAP-1`.

## Review
