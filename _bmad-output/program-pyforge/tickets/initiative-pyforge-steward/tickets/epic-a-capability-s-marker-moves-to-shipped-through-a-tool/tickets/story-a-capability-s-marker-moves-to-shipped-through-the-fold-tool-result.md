---
title: "a capability's marker moves to `shipped` through the fold tool, and the cutover check fails on a stale one"
ticket: 1
status: done
---

# 179.1 result

## Verification & AC Proof

`T` is `src/shared/packages/pyforge-steward/tests/unit`, `C` is
`src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger_check.py`, `F` is `scripts/bmad_v7_fold.py`,
`S` is the builder's scratch folder, which is not tracked. The tests ran through the lane's quiet-window wrapper. Every
run is of 2026-12-24.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|---|---|---|---|
| STEWRD-REQ-87, the finding | `C:603` (`_judge_stale_ready`), called at `C:748`; the rule `C:390` (`why_not_shipped`) over `C:361` (`covering_stories`) | `T/test_cutover_ledger_check.py` | red runs below; green run: 156 passed, exit 0 |
| STEWRD-REQ-86, the option | `F:1850` (`--ship`), `F:1327` (`ship_markers`), `F:1343` (the check's own rule) | `T/test_bmad_v7_fold.py` | red runs below; green run: 134 passed, exit 0 |
| A Story covers a capability through a requirement line | `C:343` (`_traces`), `C:361` | `T/test_cutover_ledger_check.py:550`, `:583`, `:589`, `:598`; `T/test_bmad_v7_fold.py:1981` | red, then green |
| Nothing is written when one id of several is refused | `F:1347` | `T/test_bmad_v7_fold.py:2001` | green; red with the line taken out (below) |
| A ticket file that is not UTF-8, or that may not be opened, is `refused:` | `F:1333` | `T/test_bmad_v7_fold.py:2033`, `:2044` | red, then green |
| Three guards | `F:1350`; `C:379`; `C:358` | `T/test_bmad_v7_fold.py:2061`; `T/test_cutover_ledger_check.py:605`, `:616` | green; red with each taken out (below) |
| `--repair` leaves a dated marker | `F:1736`, `F:1744` | `T/test_bmad_v7_fold.py:2123`, `:2132` | green; red with the guard taken out |
| A fold leaves a dated marker the map holds | `F:1234` | `T/test_bmad_v7_fold.py:2145`, `:2154` | green; red with the guard taken out |
| STEWRD-CAP-215, `steward cutover plan --check` exits 0 on the tree | `docs/foundry/capability-id-map.yaml` | `pyforge steward cutover plan --check` | exit 0, 0 findings, 153 warnings |
| The documents | `AGENTS.md:8`, `docs/reference/agents-md-on-trigger.md:70`, the chain standard `:222`, `foundry-capability-ledger/modes.md:185`, `docs/how-to/one-chain-station-ops.md:55` | scribe `tests/meta/test_instruction_surface_parity.py`; `wc -c AGENTS.md` | 296 passed, exit 0; 16251 bytes |
| DW-doctor-89-3-5, DW-steward-179-1-2 | the `resolution:` line of each row | `python -m pyforge.doctor.sources deferred-work --json` | exit 0 |

### Markers

`.pixi/envs/pyforge-steward/bin/python S/count.py`, exit 0 each time.

| Tree | shipped | retired | ready | none | rows |
|---|---|---|---|---|---|
| `d1746d98` | 788 | 76 | 80 | 97 | 1041 |
| this branch, after the second review | 835 | 76 | 33 | 97 | 1041 |

`.pixi/envs/pyforge-steward/bin/python S/moved_done.py`, exit 0: 1041 rows on both
sides, no field but `marker` differs; 47 markers moved from ready to shipped, each with a covering Story and none with
one that is not `done`, the text after the date as it was; 8 stay ready with a qualifier.

| Capability | Written by hand, by the lead's decision of 2026-12-24 | Row |
|---|---|---|
| DOCTOR-CAP-104 | `; not met: the retired-path guard's baseline holds no row, DW-doctor-83-12-2` | open |
| STEWRD-CAP-195 | `; not met: no live file cites a capability in a form of before the move, DW-steward-165-13-4` | open |
| STEWRD-CAP-191, STEWRD-CAP-193 | `; operator act open, DW-steward-164-7-2` | open |
| CUTOVR-CAP-11 | `; not met: the three packages' CLI and MCP green on a python-foundry checkout and one marshal dispatch against the foundry remote, DW-steward-121-2` | open |
| STEWRD-CAP-197 | `; not met: marshal's adapters matrix and models write no path of the v6 store, DW-steward-165-9-7`; back from shipped to its marker at `d1746d98` | open |
| CORE-CAP-17 | `; not met: no reader of the ticket tree beside pyforge.core.ticket_tree, DW-marshal-139-27`; back from shipped to its marker at `d1746d98` | open |
| SCRIBE-CAP-38 | `; not met: each live team-memory rule that names a retired planning artifact, DW-scribe-44-9-2`; back from shipped to its marker at `d1746d98` | open |

Story 118.3's entry (`backlog`) gained STEWRD-CAP-177 in its `covers`; `--ship STEWRD-CAP-177` is refused,
`covering Story not done: steward 118.3 (backlog)`.

### Red run

`S/red.sh`: the first tests, with the finding not called from `check()` and the fold tool as it stood at `d1746d98`.

- `T/test_cutover_ledger_check.py`: 5 failed, 138 passed, exit 1. `test_the_codes_are_the_written_set`,
  `test_a_ready_marker_whose_covering_stories_all_read_done_is_a_finding`,
  `test_a_covering_story_of_another_initiative_counts`,
  `test_a_ready_marker_with_other_text_after_its_date_is_stale`,
  `test_an_unreadable_tree_of_another_initiative_is_a_named_error`.
- `T/test_bmad_v7_fold.py`: 29 failed, 100 passed, exit 1. The `--ship` tests failed on
  `unrecognized arguments: --ship`; the repair, fold and `write_map` tests got `(shipped 2026-08-01)`, the marker of the
  archived Spec, in place of the later one.
- `test_why_not_shipped` and `test_ship_moves_the_markers_the_cutover_check_reports_and_refuses_the_rest` passed in this
  run, since `why_not_shipped` and `covering_stories` were in the file.

`S/red4.py`: the tests as `2eb1b043` holds them, with `C`, `cutover_ledger.py` and `F` as `77304403` holds them.

- `T/test_cutover_ledger_check.py`: 7 failed, 149 passed, exit 1.
  `test_a_story_that_covers_a_requirement_whose_line_names_the_capability_covers_it`,
  `test_a_requirement_line_names_the_capabilities_after_its_arrow` (`two`, `of-another-spec`, `arrow-first`, `ascii`,
  `text-before`), `test_a_requirement_line_of_another_initiative_counts`.
- `T/test_bmad_v7_fold.py`: 3 failed, 130 passed, exit 1.
  `test_ship_reads_a_story_that_covers_the_capability_through_a_requirement_line`,
  `test_ship_refuses_a_ticket_file_that_is_not_utf_8` (`tickets.toml`, `initiative-pyforge-warden.md`).

`test_ship_refuses_a_ticket_file_it_may_not_open`, with `OSError` taken out of `F:1333`: 1 failed, 2 passed (`-k
"may_not_open or not_utf_8"`), exit 1; with it back: 3 passed, exit 0.

### Green run

`S/checks.sh 3`, on commit `2f517dcc`: 156 passed, exit 0; 134 passed, exit 0.

### Each part reverted

`S/mutate.py`: one part changed at a time, the two test files run with
`-k "ship or stale or cover or repair or put_back or write_map or marker or codes or requirement or tree or entry"`, the
file put back; on commit `60141086`. pytest exits 1 each time.

| Part changed | Result |
|---|---|
| no requirement line is read | 9 failed, 182 passed |
| a requirement line is read outside `## Requirements` too | 1 failed, 190 passed |
| the ids before the arrow count too | 1 failed, 190 passed |
| the arrow `<-` is not read | 1 failed, 190 passed |
| a Story that covers both ways is named twice | 1 failed, 190 passed |
| a reference with no status reads `done` | 1 failed, 190 passed |
| a ticket tree core refuses reads empty | 1 failed, 190 passed |
| `--ship` says nothing of a marker line it did not write | 2 failed, 189 passed |
| `--ship` lets a file that is not UTF-8 through as a traceback | 2 failed, 189 passed |
| the finding is not judged | 8 failed, 183 passed |
| a marker that says `not met` or `operator act open` moves | 9 failed, 182 passed |
| a capability with no covering Story moves | 22 failed, 169 passed |
| a covering Story that is not done does not hold the marker | 19 failed, 172 passed |
| the first covering Story alone is read | 10 failed, 181 passed |
| the Stories of the first initiative that covers it alone count | 1 failed, 190 passed |
| `--ship` moves the ids it does not refuse | 29 failed, 162 passed |
| `--ship` drops the text after the date | 1 failed, 190 passed |
| `--ship` moves by a rule of its own | 20 failed, 171 passed |
| `--repair` writes over a dated marker | 4 failed, 187 passed |
| `write_map` writes over a dated marker | 4 failed, 187 passed |

### Gates

| Command | Exit | Result |
|---|---|---|
| `python -m pyforge.doctor.sources docs-currency --json` | 2 | `docs/reference/roadmap.md` is generated from the id map, which this Story changes; `github-workflows.md` and `station-cheat-sheet.md` are stale too, and this Story changes neither a workflow nor a station's CLI |
| `pyforge steward cutover plan --check` | 0 | 0 findings, 153 warnings; on the map of `d1746d98`, with the check of `f6dfe2ce`, 58 findings and the same 153 warnings |
| `python -m pyforge.doctor.sources` with `deferred-work`, `home-path-citations`, `ticket-trace`, `spec-lint`, `chain-completeness`, `forward-dependency`, `hunk-survival` | 0 each | |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | |
| steward `tests/meta/test_capability_ledger_live.py` | 0 | 15 passed |
| `T/test_bmad_v7_fold_guild.py`, `T/test_cutover_ledger.py` | 0, 0 | 21 passed; 73 passed |
| steward `tests/meta/`: `test_oracle_map.py`, `test_cap_citations.py`, `test_public_contract.py`, `test_station_tests_trigger_map.py`, `test_cutover_case_list.py` | 0 each | 15, 23, 31, 72 and 4 passed |
| scribe `tests/meta/test_instruction_surface_parity.py`, `tests/meta/test_cutover_wording.py` | 0, 0 | 296 passed; 13 passed |
| `F --repair` on a scratch copy of the tree (`S/repair_probe.py`) | 0 | `changed 0`; the tool of `d1746d98` changes 4 rows: STEWRD-CAP-43 and MARSHL-CAP-47 from retired to shipped, STEWRD-CAP-125 and STEWRD-CAP-126 lose `not met` |
| `F --ship MARSHL-CAP-309 --ship <an id with no row>` in `pyforge-doctor`, where `import pyforge.steward` fails | 1 | `covering Story not done: marshal 139.24 (planned)`; `has no row in docs/foundry/capability-id-map.yaml` |

## Not run or not verified

- No whole suite, no `pr-preflight` and no `spec_surface_check.py`: the lead runs them.
- `docs/reference/roadmap.md` was not generated again.
- The success clauses of the 47 moved capabilities were read against the open deferred-work rows, not proved by a run of
  their own checks.
- DW-steward-179-1-1 is open: a fold of one Spec put back drops the map rows of its initiative's other Specs.

## Review

Two rounds by one independent reviewer, who did not build the Story. The reports and probes are in the scratch folder `review-179-1` of this effort.

- Round 1 ended with FAIL (code): ten findings. The lead's decisions are the points this file's second round answers.
- Round 2 read `77304403..b9e70f7f` and ended with FAIL (wording): no fault in the code or the tests, three sentences not true, and one marker for the lead to judge. Under the operator's rule of 2026-12-24 for this effort, the lead corrected the text and closed the review.

| Point of round 2 | What the lead did |
| --- | --- |
| 1, the clause of STEWRD-CAP-195 | the marker and the table above take the words of its success line |
| 2, the second red run's fold count | the sentence on `S/red4.py` names the commit whose tests ran |
| 3, how-to step 6 | `docs/how-to/one-chain-station-ops.md:55` names the qualifiers the check passes over |
| SCRIBE-CAP-38 | back to `ready`, with its open row |
| a requirement trace with a colon, wrapped, or under `*` is not read | no change: 647 lines with an arrow in the store, none of these forms |

- Verdict: PASS

## Follow-ups

- `steward cutover plan --check` judges a `ready` marker against the covering Stories and says nothing of a `shipped` one with a covering Story that is not done. On 2026-12-24 fifteen capabilities read so, each marked before that day, STEWRD-CAP-1 and MARSHL-CAP-306 among them (`src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger_check.py:603`). Whether a Story minted later than the marker reopens its capability has to be decided first. Severity: low.
