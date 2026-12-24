---
title: "a capability's marker moves to `shipped` through the fold tool, and the cutover check fails on a stale one"
ticket: 1
status: in-review
---

# 179.1 result

## Verification & AC Proof

`T` is `src/shared/packages/pyforge-steward/tests/unit`, `C` is
`src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger_check.py`, `F` is `scripts/bmad_v7_fold.py`,
`S` is the builder's scratch folder `~/.cache/pyforge-w46/steward-179-1`. Every run is of 2026-12-24.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|---|---|---|---|
| STEWRD-REQ-87, the finding | `C:576` (`_judge_stale_ready`), called at `C:721`; the rule `C:363` (`why_not_shipped`) over `C:345` (`covering_stories`) | `T/test_cutover_ledger_check.py` | red run: 5 failed, 138 passed, exit 1; green run: 143 passed, exit 0 |
| STEWRD-REQ-86, the option | `F:1850` (`--ship`), `F:1327` (`ship_markers`), `F:1343` (the check's own rule) | `T/test_bmad_v7_fold.py` | red run: 29 failed, 100 passed, exit 1; green run: 129 passed, exit 0 |
| Nothing is written when one id of several is refused | `F:1347` | `T/test_bmad_v7_fold.py:1981` | green; red with the line taken out (below) |
| `--repair` leaves a dated marker | `F:1736`, `F:1744` | `T/test_bmad_v7_fold.py:2059`, `:2068` | green; red with the guard taken out |
| A fold leaves a dated marker the map holds | `F:1234` | `T/test_bmad_v7_fold.py:2081`, `:2090` | green; red with the guard taken out |
| The markers on the tree | `docs/foundry/capability-id-map.yaml` | `F --root . --ship <id>`, 49 ids | exit 0; `git diff --numstat` 49 49; 9 reported ids not moved (below) |
| STEWRD-CAP-215, `steward cutover plan --check` exits 0 on the tree | | `pyforge steward cutover plan --check` | **not met on the tree: exit 1, 9 findings**, all `stale-ready-marker`, the 9 below |
| The same, with the 9 moved | | `S/full_move.py`, on a scratch copy | exit 0, 0 findings, 153 warnings |
| The documents | `AGENTS.md:8`, `docs/reference/agents-md-on-trigger.md:70`, the chain standard `:222`, `foundry-capability-ledger/modes.md:185`, `docs/how-to/one-chain-station-ops.md:55` | scribe `tests/meta/test_instruction_surface_parity.py`; `wc -c AGENTS.md` | 296 passed, exit 0; 16251 bytes |
| DW-doctor-89-3-5 | doctor's ledger `:5121` | | `status: resolved` |

### Count

`.pixi/envs/pyforge-steward/bin/python S/count.py`, exit 0 each time.

| Tree | shipped | retired | ready | none | rows |
|---|---|---|---|---|---|
| `d1746d98` | 788 | 76 | 80 | 97 | 1041 |
| after the moves | 837 | 76 | 31 | 97 | 1041 |

Of the 80 ready rows at `d1746d98`, 62 have covering Stories that all read `done` and 18 have one that does not. Of the
62, 4 say `not met` (REGEN-CAP-2, REGEN-CAP-3, REGEN-CAP-4, ATLAS-CAP-43); the check reported the other 58.

### Reported and not moved

| Capability | Row or Story | Path |
|---|---|---|
| DOCTOR-CAP-103 | DW-doctor-78-3-1, DW-doctor-78-3 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md:3740`, `:3692` |
| DOCTOR-CAP-104 | DW-doctor-83-12-2 | the same file `:4886` |
| STEWRD-CAP-195 | DW-steward-165-13-4 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md:11191` |
| STEWRD-CAP-191, STEWRD-CAP-193 | DW-steward-164-7-2, which names neither | the same file `:9901` |
| CUTOVR-CAP-11 | DW-steward-121-2, which does not name it | the same file `:7177` |
| STEWRD-CAP-177 | Story 118.3, `backlog` | `capabilities-pyforge-steward.md:762` names it in the success clause |
| STEWRD-CAP-172 | Story 109.4, `backlog` | `capabilities-pyforge-steward.md:750` |
| STEWRD-CAP-173 | Story 109.5, `in-progress` | `capabilities-pyforge-steward.md:754` |

### Red run

`~/.cache/pyforge-w46/when-quiet-ends.sh S/red.sh`: the new tests, with the finding not called from `check()` and the
fold tool as it stood at `d1746d98`.

- `T/test_cutover_ledger_check.py`: 5 failed, 138 passed, exit 1. `test_the_codes_are_the_written_set`,
  `test_a_ready_marker_whose_covering_stories_all_read_done_is_a_finding`,
  `test_a_covering_story_of_another_initiative_counts`,
  `test_a_ready_marker_with_other_text_after_its_date_is_stale`,
  `test_an_unreadable_tree_of_another_initiative_is_a_named_error`.
- `T/test_bmad_v7_fold.py`: 29 failed, 100 passed, exit 1. The `--ship` tests failed on
  `unrecognized arguments: --ship`; the repair, fold and `write_map` tests got `(shipped 2026-08-01)`, the marker of the
  archived Spec, in place of the later one.
- `test_why_not_shipped` and `test_ship_moves_the_markers_the_cutover_check_reports_and_refuses_the_rest` passed in this
  run, since `why_not_shipped` and `covering_stories` were in the file; the next table shows them red.

### Green run

`~/.cache/pyforge-w46/when-quiet-ends.sh S/checks.sh 2`, on commit `1e0100a1`: 143 passed, exit 0; 129 passed, exit 0.

### Each part reverted

`~/.cache/pyforge-w46/when-quiet-ends.sh .pixi/envs/pyforge-steward/bin/python S/mutate.py`: one part changed at a time,
the two test files run with `-k "ship or stale or cover or repair or put_back or write_map or marker or codes"`, the
file put back. pytest exits 1 each time.

| Part changed | Result |
|---|---|
| the finding is not judged | 5 failed, 99 passed |
| a marker that says `not met` or `operator act open` moves | 9 failed, 95 passed |
| a capability with no covering Story moves | 20 failed, 84 passed |
| a covering Story that is not done does not hold the marker | 15 failed, 89 passed |
| the first covering Story alone is read | 7 failed, 97 passed |
| the Stories of one initiative alone count | 1 failed, 103 passed |
| `--ship` moves the ids it does not refuse | 27 failed, 77 passed |
| `--ship` drops the text after the date | 1 failed, 103 passed |
| `--ship` moves by a rule of its own | 19 failed, 85 passed |
| `--repair` writes over a dated marker | 4 failed, 100 passed |
| `write_map` writes over a dated marker | 4 failed, 100 passed |

### Gates

| Command | Exit | Result |
|---|---|---|
| `pyforge steward cutover plan --check` | 1 | 9 findings, 153 warnings; at `d1746d98` with this check, 58 findings and the same 153 warnings |
| steward `tests/meta/test_capability_ledger_live.py` | 1 | 1 failed, 14 passed: the same findings |
| `scripts/docs_roadmap.py --check` | 1 | `reference/roadmap.md` is stale: it is generated from the id map |
| `python -m pyforge.doctor.sources ticket-trace --json` | 2 | 5 ids of steward's plans 164.20 and 173.4, files this Story does not touch |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | |
| `python -m pyforge.doctor.sources spec-lint --json` | 0 | |
| `T/test_bmad_v7_fold_guild.py`, `T/test_cutover_ledger.py` | 0, 0 | 21 passed; 73 passed |
| steward `tests/meta/`: `test_oracle_map.py`, `test_cap_citations.py`, `test_public_contract.py`, `test_station_tests_trigger_map.py`, `test_cutover_case_list.py` | 0 each | 15, 23, 31, 69 and 4 passed |
| scribe `tests/meta/test_cutover_wording.py` | 0 | 13 passed |
| `F --repair` on a scratch copy of the tree (`S/repair_probe.py`) | 0 | `changed 0`; the tool of `d1746d98` changes 4 rows: STEWRD-CAP-43 and MARSHL-CAP-47 from retired to shipped, STEWRD-CAP-125 and STEWRD-CAP-126 lose `not met` |
| `F --ship MARSHL-CAP-309 --ship ZZZ-CAP-1` in `pyforge-doctor`, where `import pyforge.steward` fails | 1 | `covering Story not done: marshal 139.24 (planned)`; `has no row in docs/foundry/capability-id-map.yaml` |

## Not run or not verified

- No whole suite, no `pr-preflight` and no `spec_surface_check.py`: the lead runs them.
- `docs/reference/roadmap.md` was not generated again.
- The success clauses of the 49 moved capabilities were read against the open deferred-work rows, not proved by a run of
  their own checks.
- DW-steward-179-1-1 and DW-steward-179-1-2 are open: a fold of one Spec put back drops the map rows of its initiative's
  other Specs, and no tool writes the `not met` or `operator act open` qualifier.

## Review
