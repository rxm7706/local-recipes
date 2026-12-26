---
title: "a Story built under BMAD v7 is in the flag gate's scope"
ticket: 2
status: done
---
## Verification & AC Proof

The commands ran on branch `w46b-doctor-2`, base `3572711b`, on 2026-12-24. The integration branch was merged in at
`2c9a3246`; a line that says "after the merge" was run on a head that holds it. "Fix round" is the round after the review of
`543afbf9`; its runs were made at `f441fab4` where the line names no other head. "Third round" is
the round on `2205f6fa` for the flag inventory; its runs were made on the scripts of `6273d2f7`. A test command ran from the root as
`.pixi/envs/<env>/bin/python -m pytest <file> -q`; the environment is `pyforge-guild` where the row names no other.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| A v7 Story of `type: story` with no key is refused by the gate | `scripts/flag_rule.py:386`, `scripts/flag_gate_check.py:408`, `:817`, `:849` | `tests/scripts/test_flag_gate_check.py:3119` | Red with the base scripts: exit 1, the gate answered `(0, [])`. Green: exit 0 |
| The key is read from the Story file, not from the plan or the result file beside it | `scripts/flag_gate_check.py:358`, `:610` | `tests/scripts/test_flag_gate_check.py:3214`, `:3279`, `:3423` | Red with the base scripts for the first two: exit 1. The third was added after a changed line passed the other tests; it is red against that line (exit 1, 1 failed) and green on the tree |
| A Story in scope with no Story file and no plan is refused by name | `scripts/flag_gate_check.py:198`, `:817` | `tests/scripts/test_flag_gate_check.py:3246` | Red with the base scripts: exit 1. Green: exit 0 |
| A Story file whose `type` is `Story`, `task` or missing is refused by the tree mode and by `--spec` (fix round, F6) | `scripts/flag_rule.py:72`, `scripts/flag_gate_check.py:199`, `:392`, `:801` | `tests/scripts/test_flag_gate_check.py:3445`, `:3478`, `:3506`; `tests/scripts/test_flag_rule.py:561` | Red on `543afbf9`: exit 1, 6 failed; `--spec` exited 0 on the three files. Green: exit 0 |
| A ticket's kind is read from its Story file, and an unknown kind is judged as a Story (fix round, F4) | `scripts/flag_gate_check.py:352`, `scripts/flag_rule.py:394` | `tests/scripts/test_flag_gate_check.py:3521`, `:3539`; `tests/scripts/test_flag_rule.py:546` | Green on `543afbf9`. Red with the reviewer's change of each line: exit 1, 1 failed; exit 1, 4 failed |
| The warned list takes a Story's status from the result file beside its Story file (fix round, F4) | `scripts/flag_inventory.py:763` | `tests/scripts/test_flag_inventory.py:1175` | Green on `543afbf9`. Red with the reviewer's change of the line: exit 1, 1 failed |
| Marshal's dispatch refuses the same Story by the gate's own answer | no change to marshal's source | `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_refuses_a_v7_story_with_no_flag_key_live_tree.py:89`, in `pyforge-marshal` | Red with the base scripts: exit 1, 1 failed, 1 passed, the verdict was `pass`. Green: exit 0, 2 passed |
| A spike, a bug and a Story minted before 2026-12-24 stay out of scope | `scripts/flag_rule.py:73`, `:184`; `scripts/flag_rule_baseline.py:60`, `:128`, `:148`; `docs/governance/flag-rule-baseline.json` | `tests/scripts/test_flag_gate_check.py:3174`; `tests/scripts/test_flag_rule.py:546`, `:790`, `:839`; `python scripts/flag_rule_baseline.py --stamp-v7` | Red with the base scripts: exit 1. Green: exit 0. The stamp: exit 0, 94 Stories at `c8d9f0e1`; a second run exits 1 and refuses |
| The mandates name the v7 Story | `_bmad/custom/bmad-agent-po.toml:13`, `_bmad/custom/bmad-agent-dev.toml:63` | `src/shared/packages/pyforge-marshal/tests/meta/test_flag_mandate_overrides.py:148`, in `pyforge-marshal` | Red: exit 1, 1 failed, 4 passed. Green: exit 0, 5 passed |
| The roster holds the sixth value and its meaning | `docs/governance/guild-roster.json:124`, `:137` | `tests/scripts/test_flag_rule.py:87`, `:107` | `:87` red with the base roster: exit 1. Green, both: exit 0. `:107` was not run against the base roster |
| `flag-gate-check` exits 0 on the live tree | 28 Story files carry a key | `pixi run --frozen -e pyforge-guild flag-gate-check` | Exit 0 after the merge and in the fix round: 2397 judged, 0 fail, 0 warn. Red before the keys: exit 1, 28 fail; with 24 keys: exit 1, 4 fail |
| The inventory reports equal a fresh run | `docs/governance/flag-inventory/`, `scripts/flag_inventory.py:763` | `python scripts/flag_inventory.py --out-dir <scratch>`, then `diff -r -I '^- Read at SHA'` against the tracked folder; `tests/scripts/test_flag_inventory.py:690` | Exit 0 and exit 0. The line `Read at SHA` was left out of the comparison. The test: red with the base scripts, exit 1; green, exit 0 |
| In a checkout the reports count what git tracks (third round) | `scripts/flag_inventory.py:181`, `:343`, `:451`; `scripts/flag_gate_check.py:294` | `tests/scripts/test_flag_inventory.py:1303`, `:1334`, `:1349`, `:1372`; `scripts/flag_inventory.py` again with a stray file in `src/shared/packages/pyforge-mason/.mypy_cache/`, which CUTOVR-CAP-4's surface holds, and in a clone; each `diff -r` against the tracked reports | Red on `2205f6fa`: exit 1, 4 failed. Green: exit 0. With the stray file: exit 0. In the clone: exit 0, the line `Read at SHA` left out |
| The suites of each package touched exit 0 | | See "Suites" | Doctor's first suite, marshal's two: exit 0. Doctor's live suite: exit 1 on one speed-budget test, exit 0 when that file ran alone, twice. The suites of steward, core, scribe, herald and warden: **not run** |

The four Stories that carried no key at `4d358764`. The values are the lead's reading of 2026-12-24. The review refused
one of them, `detector-or-gate` for warden 40.1, and the lead changed two others in the fix round.

| Story | Value | The lead's reason | A fact read here |
| --- | --- | --- | --- |
| herald 76.2 | `no-new-user-surface`; `docs-only` before the review | The Story adds a deck folder, not a command, option, route or setting of any product; `PITCH_TITLES` holds no row for it yet, and without one the deck reads "PyForge PyForge Pipeline Workbench" | The Story asks for the folder `presentations/pyforge-pipeline-workbench/` with a React deck; `PITCH_TITLES` is at `scripts/fleet_scan.py:2303`, holds one row, `agentic-sdlc`, and gives the card its title at `:2339` |
| steward 173.1 | `no-new-user-surface` | The Story moves an installed dependency to its next major version. `provision --module` has no new option; it reads a new row of its table | `docs/governance/bmad-module-set.toml` had no `skf` row at `c8d9f0e1`; the skill `skf-init-forge` is added and `skf-setup` is removed |
| steward 179.1 | `no-new-user-surface`; `detector-or-gate` before the review | The finding is a change of an existing check, and the option is on `scripts/bmad_v7_fold.py`, a tool the repository runs on itself | The Story says the fold tool gains an option and the cutover check gains a finding. It was not built here |
| warden 40.1 | `detector-or-gate`, which the review refused | The review (F1): the advisory does not change the verdict, and the Story adds a setting that a user reaches. Warden 40.2, built in another lane, gives the flag and replaces this line; the Story file of 40.1 was not edited here | `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py:313` names the setting `WARDEN_TEA_REVIEW_RUNNER`, `:627` holds the report. At `c8d9f0e1` warden's other optional scanner, opengrep, is read behind a flag (`cli.py:1362`) |

### Red runs

- The new tests of `test_flag_gate_check.py` and `test_flag_rule.py`, before the change: exit 1, 20 failed, 5 passed.
- The same two and `test_flag_inventory.py`, `-k "v7 or itself_out or stand_in or spike"`, with the four scripts of the
  base put back: exit 1, 21 failed, 3 passed, before the test now at `tests/scripts/test_flag_gate_check.py:3423` was
  added. The same selection in the fix round: exit 1, 26 failed, 3 passed; with the scripts of the head, exit 0, 29 passed.
- `test_a_feature_story_of_v6_keeps_its_scope_when_v7_builds_it`, before its change: exit 1, the gate answered `(0, [])`.
- Nine changed lines, one at a time, against the same selection: eight exit 1. The ninth, which reads the plan before
  the Story file, exited 0; with the test at `tests/scripts/test_flag_gate_check.py:3423` it exits 1.
- `test_flag_gate_check.py` after the first change: exit 1, 1 failed, 546 passed; the live-tree test did not know the new
  finding `flag-story-file-missing`.
- `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, in `pyforge-steward`: exit 1, 3
  failed, 69 passed; the new marshal test's inputs were not declared.
- `test_no_unheld_copy_of_a_roster_list.py`, `test_no_source_reads_a_retired_planning_path.py` and
  `test_flag_gate_stays_outside_every_station.py`, in `pyforge-doctor`: exit 1, 1 failed, 702 passed; `test_flag_rule.py`
  held a copy of a roster list.
- Fix round, the new tests on the scripts of `543afbf9`, `-k "unknown_type or unknown_kind or type_v7_does_not or
  tickets_kind or warned_storys or came_from_v6 or kinds_of_a_v7"`: exit 1, 6 failed, 6 passed. The six that failed are the
  tests of F6; the six that passed are the tests of F4.
- Fix round, the reviewer's three changed lines on the scripts of `543afbf9`, one at a time,
  `-k "unknown_kind or tickets_kind or warned_storys or came_from_v6"`: exit 1 each, with 1, 1 and 4 failed.

- Third round, the four new tests of `test_flag_inventory.py`, `-k "in_a_checkout or listing_that_fails"`, on the scripts of
  `2205f6fa`: exit 1, 4 failed. Five changed lines of the filter, one at a time, with the same selection: exit 1 each.
- Third round, the former script with the same stray file: the row CUTOVR-CAP-4 moved from `(+135 more)` to `(+138 more)`.

### Green runs

- `test_flag_gate_check.py`, `test_flag_rule.py`, `test_flag_inventory.py`: exit 0, 550 passed, 1 skipped. At the base:
  exit 0, 523 passed, 1 skipped. After the merge: exit 0, 550 passed, 1 skipped. Fix round: exit 0, 561 passed, 1 skipped.
  Third round: exit 0, 565 passed, 1 skipped.
- Marshal's `test_dispatch_flag_gate.py`, the new live-tree test and `test_flag_mandate_overrides.py`: exit 0, 41 passed;
  fix round, the same.
- Steward's `test_station_tests_trigger_map.py`: exit 0, 72 passed.
- The same three files of doctor: exit 0, 703 passed; fix round, the same.
- Fix round, `flag_gate_check.subjects` on the live tree with the gate of `543afbf9` and with this one: the same 2397
  subjects, and 0 with a `type` that v7 does not write.
- `tests/scripts/test_v6_planning_path_check.py`: exit 0, 80 passed.
- `test_detectors_task_match.py` and `test_pyforge_ci_is_stdlib_only.py`: exit 0, 69 passed, 3 skipped.
- Core's `test_flag_gate_ci_trigger_companion.py`: exit 0, 7 passed. Core's `test_roster_matches_the_guild_roster.py`,
  `test_roster.py` and `test_flags.py`: exit 0, 9 passed. Both ran in `pyforge-guild`; `.pixi/envs/pyforge-core` does not
  exist here.
- Scribe's `test_team_memory_currency.py`, in `pyforge-scribe`: exit 0, 112 passed.
- `tests/scripts/test_bmad_agent_dev_override.py`: exit 0, 8 passed.

### Gates

- `flag-gate-check`: exit 1 at `4d358764`, the four Stories above; exit 0 after the merge and the four keys.
- `docs-currency-check`: exit 2, five findings, the same five after the merge. Two pages are stale on
  `docs/governance/guild-roster.json`, which this Story changed: `docs/how-to/cut-over-to-bmad-v7.md` and `docs/explanation/herald-four-moments.md`. Three generated pages
  are stale: `docs/reference/roadmap.md`, `docs/reference/github-workflows.md`, `docs/reference/station-cheat-sheet.md`.
  For the last two, `git diff --name-only 3572711b HEAD -- .github pixi.toml pixi.lock 'src/shared/packages/*/src'
  'scripts/docs_*'` listed 0 files at `4d358764`.
- `ticket-trace-check`: exit 2 at `4d358764`, steward's 7 ids that a plan does not name; exit 0 after the merge.
- `v6-planning-path-check`: exit 1 on `docs/governance/flag-inventory/pyforge-mason.md:19`; exit 0 after the row for that
  report in `scripts/v6_planning_path_baseline.toml`.
- `lint-types`, `cap-citation-check`, `deferred-work-check`, `story-status-check`, `spec-lint-check`,
  `home-path-citations-check`, `chain-sprawl-check`, `chain-completeness-check`, `governance-currency`,
  `ad-citation-check`: exit 0 each.
- After the merge, once more: `deferred-work-check`, `spec-lint-check`, `v6-planning-path-check`, `cap-citation-check`:
  exit 0 each.
- Fix round: `flag-gate-check`, `deferred-work-check`, `ticket-trace-check`, `lint-types`, `spec-lint-check`,
  `v6-planning-path-check`, `cap-citation-check`, `story-status-check`, `governance-currency`: exit 0 each.
  `docs-currency-check`: exit 2, the five findings named above. The inventory comparison above: exit 0.
- Third round: `flag-gate-check`, `lint-types`, `ticket-trace-check`, `deferred-work-check`, `home-path-citations-check`,
  `v6-planning-path-check`, `spec-lint-check`, `story-status-check`: exit 0 each.
- `git diff --check 3572711b HEAD`: exit 0; fix round, exit 0; third round, exit 0.
- `tickets.py status` for doctor, marshal and steward: exit 0 each. On a scratch copy of the store, `tickets.py mark` of a
  Story that carries a key exits 0, and spec-lint on that copy after it exits 0.

### Suites

Run after the merge, one after the other, each as `pixi run --frozen -e pyforge-<station> <task>` behind this effort's wait
script, which starts a command when no other session's gate runs.

| Task | Exit code | Output |
| --- | --- | --- |
| `pyforge-doctor-live-test` | 1 | First part: 1698 passed. Second part, `test_check_speed_budget.py`: 1 failed, 3 passed, a median of 5.60 s of CPU against the budget of 5.0 s, at a load average of 17.60 read at 16:03, with repository checks of this session running beside it |
| `pyforge-doctor-test` | 0 | 3637 passed |
| `pyforge-marshal-test` | 0 | 14339 passed, 17 skipped; 27 passed, 4 skipped |
| `pyforge-marshal-live-test` | 0 | 747 passed |

`test_check_speed_budget.py` alone, in `pyforge-doctor`, at a load average that fell from 11.61 to 8.53: exit 0, 4 passed; exit 0, 4 passed.
`git diff --stat 3572711b HEAD -- src/shared/packages/pyforge-doctor` prints nothing.

### The launch that exits 2

`DW-doctor-89-2-2` in `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md`. The command
in the row prints `0 31 {'done'}`: 0 tracked Stories have a plan or result file that declares the `surface` and that the gate
does not judge.

### Flag inventory

Runtime capabilities with no flag, by `Runtime CAPs with no flag` in the eight reports. The scripts of the base, run on
this tree, also give 110. After the merge and the four keys, `diff -r -I '^- Read at SHA'` of the tracked reports against a
fresh run exits 0.

| | atlas | doctor | herald | marshal | mason | scribe | steward | warden | sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Before, read at `812dd9ca` | 5 | 2 | 13 | 48 | 5 | 12 | 15 | 2 | 102 |
| After | 5 | 3 | 13 | 50 | 5 | 13 | 19 | 2 | 110 |
| Third round, read at `6273d2f7` | 5 | 3 | 13 | 50 | 5 | 13 | 19 | 2 | 110 |

Five rows changed in the third round, each in the paths it lists: HERALD-CAP-23 from `(+14149 more)` to `(+360 more)`,
MASON-CAP-1 from 342 to 335, STEWRD-CAP-202 from 855 to 804, STEWRD-CAP-204 from 13898 to 109 and CUTOVR-CAP-4 from 153 to
95.

### Not run or not verified

- The whole suites of steward, core, herald, scribe and warden. In the fix round and
  the third round, no whole suite of any station.
- A path of a `Surface` that Doctor's resolver finds at the root as an untracked file, while the package holds a tracked one
  of that name: the report calls it absent. 0 of the 1270 fragments read on the live tree resolve below the package.
- `tickets.py move` on a Story of the v7 list. The sentence on the page rests on the review's run (F7).
- `pr-preflight`, `detectors-ci`, the spec surface check and its stamp, and the regeneration of
  `docs/reference/roadmap.md`.
- Marshal 142.3, marshal 142.5 and steward 179.1 were not built when their Story files were read. The two marshal
  Stories carry `no-new-user-surface`, to confirm when they are built.
- Marshal 142.4 was judged by `git diff 52a64752 w46b-marshal-4`, not by a merged change.
- Herald 76.1 to 76.5 were not built when their entries were read. Their values rest on the text of the
  Stories.

## Review

Three rounds by one independent reviewer, who did not build the Story. The reports are in the scratch folder
`review-89-2` of this effort.

- Round 1 ended with FAIL (code), for the setting of warden 40.1, with six further findings and four wordings. The
  second round of this file answers them.
- Round 2 read `543afbf9..cc49c966` and ended with FAIL (wording): no fault in the code or the tests, one reason that
  argued for the value it replaced. Under the operator's rule of 2026-12-24 for this effort, the lead corrected the
  text and closed the review.

| Point of round 2 | What the lead did |
| --- | --- |
| G1, the reason for herald 76.2 | the reviewer's text, in the Story file and in the table above |
| G2, the message of `flag-story-type-unknown` on a note | `scripts/flag_gate_check.py:809` says where a note goes |
| G3, the page on a listed Story, a spike and a bug | `docs/reference/story-spec-flag-block.md:63` names them |
| G4, one word of a commit message | no change |

- After round 2 the lead found that the flag inventory counted files git ignores; the third round of this file, on
  `2205f6fa`, answers it. Round 3 of the review read `2205f6fa..3d8d17be` and passed. One minor point stays as it is:
  `_tracked_filter` would not end on a missing path below a tracked link that points at itself, a case the reviewer
  found no way to reach from the inventory.

- Verdict: PASS
