---
title: "a Story built under BMAD v7 is in the flag gate's scope"
ticket: 2
status: in-progress
---
## Verification & AC Proof

The commands ran on branch `w46b-doctor-2`, base `3572711b`, on 2026-12-24. A test command ran from the root as
`.pixi/envs/<env>/bin/python -m pytest <file> -q`; the environment is `pyforge-guild` where the row names no other.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| A v7 Story of `type: story` with no key is refused by the gate | `scripts/flag_rule.py:385`, `scripts/flag_gate_check.py:378`, `:774`, `:806` | `tests/scripts/test_flag_gate_check.py:3118` | Red with the base scripts: exit 1, the gate answered `(0, [])`. Green: exit 0 |
| The key is read from the Story file, not from the plan or the result file beside it | `scripts/flag_gate_check.py:344`, `:580` | `tests/scripts/test_flag_gate_check.py:3213`, `:3278`, `:3422` | Red with the base scripts for the first two: exit 1. The third was added after a changed line passed the other tests; it is red against that line (exit 1, 1 failed) and green on the tree |
| A Story in scope with no Story file and no plan is refused by name | `scripts/flag_gate_check.py:193`, `:774` | `tests/scripts/test_flag_gate_check.py:3245` | Red with the base scripts: exit 1. Green: exit 0 |
| Marshal's dispatch refuses the same Story by the gate's own answer | no change to marshal's source | `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_refuses_a_v7_story_with_no_flag_key_live_tree.py:89`, in `pyforge-marshal` | Red with the base scripts: exit 1, 1 failed, 1 passed, the verdict was `pass`. Green: exit 0, 2 passed |
| A spike, a bug and a Story minted before 2026-12-24 stay out of scope | `scripts/flag_rule.py:72`, `:183`; `scripts/flag_rule_baseline.py:60`, `:128`, `:148`; `docs/governance/flag-rule-baseline.json` | `tests/scripts/test_flag_gate_check.py:3173`; `tests/scripts/test_flag_rule.py:546`, `:779`, `:828`; `python scripts/flag_rule_baseline.py --stamp-v7` | Red with the base scripts: exit 1. Green: exit 0. The stamp: exit 0, 94 Stories at `c8d9f0e1`; a second run exits 1 and refuses |
| The mandates name the v7 Story | `_bmad/custom/bmad-agent-po.toml:13`, `_bmad/custom/bmad-agent-dev.toml:63` | `src/shared/packages/pyforge-marshal/tests/meta/test_flag_mandate_overrides.py:148`, in `pyforge-marshal` | Red: exit 1, 1 failed, 4 passed. Green: exit 0, 5 passed |
| The roster holds the sixth value and its meaning | `docs/governance/guild-roster.json:124`, `:136` | `tests/scripts/test_flag_rule.py:87`, `:107` | `:87` red with the base roster: exit 1. Green, both: exit 0. `:107` was not run against the base roster |
| `flag-gate-check` exits 0 on the live tree | 24 Story files carry a key | `python scripts/flag_gate_check.py` | **Not met.** Exit 1: 2397 judged, 4 fail, 0 warn. Before the keys: exit 1, 28 fail. The four are listed below |
| The inventory reports equal a fresh run | `docs/governance/flag-inventory/`, `scripts/flag_inventory.py:725` | `python scripts/flag_inventory.py --out-dir <scratch>`, then `diff -r -I '^- Read at SHA'` against the tracked folder; `tests/scripts/test_flag_inventory.py:690` | Exit 0 and exit 0. The line `Read at SHA` was left out of the comparison. The test: red with the base scripts, exit 1; green, exit 0 |
| The suites of each package touched exit 0 | | | **Not run.** See the last list |

The four Stories that carry no key, each with the fact that speaks against `no-new-user-surface`:

- herald 76.2: the Story asks for a new deck folder, `presentations/django-kedro/`, with a React deck, and names a title row of
  `PITCH_TITLES` in `scripts/fleet_scan.py`.
- steward 173.1: `steward provision --module` accepts `skf`, for which `docs/governance/bmad-module-set.toml` had no row
  at `c8d9f0e1` (`git show c8d9f0e1:docs/governance/bmad-module-set.toml | grep -c '^name = "skf"'` prints 0); the skill
  `skf-init-forge` is added and `skf-setup` is removed.
- steward 179.1: its Story says the fold tool gains an option.
- warden 40.1: `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py:313` names the setting
  `WARDEN_TEA_REVIEW_RUNNER`.

### Red runs

- The new tests of `test_flag_gate_check.py` and `test_flag_rule.py`, before the change: exit 1, 20 failed, 5 passed.
- The same two and `test_flag_inventory.py`, `-k "v7 or itself_out or stand_in or spike"`, with the four scripts of the
  base put back: exit 1, 21 failed, 3 passed.
- `test_a_feature_story_of_v6_keeps_its_scope_when_v7_builds_it`, before its change: exit 1, the gate answered `(0, [])`.
- Nine changed lines, one at a time, against the same selection: eight exit 1. The ninth, which reads the plan before
  the Story file, exited 0; with the test at `tests/scripts/test_flag_gate_check.py:3422` it exits 1.
- `test_flag_gate_check.py` after the first change: exit 1, 1 failed, 546 passed; the live-tree test did not know the new
  finding `flag-story-file-missing`.
- `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, in `pyforge-steward`: exit 1, 3
  failed, 69 passed; the new marshal test's inputs were not declared.
- `test_no_unheld_copy_of_a_roster_list.py`, `test_no_source_reads_a_retired_planning_path.py` and
  `test_flag_gate_stays_outside_every_station.py`, in `pyforge-doctor`: exit 1, 1 failed, 702 passed; `test_flag_rule.py`
  held a copy of a roster list.

### Green runs

- `test_flag_gate_check.py`, `test_flag_rule.py`, `test_flag_inventory.py`: exit 0, 550 passed, 1 skipped. At the base:
  exit 0, 523 passed, 1 skipped.
- Marshal's `test_dispatch_flag_gate.py`, the new live-tree test and `test_flag_mandate_overrides.py`: exit 0, 41 passed.
- Steward's `test_station_tests_trigger_map.py`: exit 0, 72 passed.
- The same three files of doctor: exit 0, 703 passed.
- `tests/scripts/test_v6_planning_path_check.py`: exit 0, 80 passed.
- `test_detectors_task_match.py` and `test_pyforge_ci_is_stdlib_only.py`: exit 0, 69 passed, 3 skipped.
- Core's `test_flag_gate_ci_trigger_companion.py`: exit 0, 7 passed. Core's `test_roster_matches_the_guild_roster.py`,
  `test_roster.py` and `test_flags.py`: exit 0, 9 passed. Both ran in `pyforge-guild`; `.pixi/envs/pyforge-core` does not
  exist here.
- Scribe's `test_team_memory_currency.py`, in `pyforge-scribe`: exit 0, 112 passed.
- `tests/scripts/test_bmad_agent_dev_override.py`: exit 0, 8 passed.

### Gates

- `flag-gate-check`: exit 1, the four Stories above.
- `docs-currency-check`: exit 2, five findings. Two pages are stale on `docs/governance/guild-roster.json`, which this
  Story changed: `docs/how-to/cut-over-to-bmad-v7.md` and `docs/explanation/herald-four-moments.md`. Three generated pages
  are stale: `docs/reference/roadmap.md`, `docs/reference/github-workflows.md`, `docs/reference/station-cheat-sheet.md`.
  For the last two, `git diff --name-only 3572711b HEAD -- .github pixi.toml pixi.lock 'src/shared/packages/*/src'
  'scripts/docs_*'` lists 0 files.
- `ticket-trace-check`: exit 2, steward's 7 ids that a plan does not name. `tickets.py trace` gives the same
  `plan_coverage` for steward's tree at `3572711b` and here.
- `v6-planning-path-check`: exit 1 on `docs/governance/flag-inventory/pyforge-mason.md:19`; exit 0 after the row for that
  report in `scripts/v6_planning_path_baseline.toml`.
- `lint-types`, `cap-citation-check`, `deferred-work-check`, `story-status-check`, `spec-lint-check`,
  `home-path-citations-check`, `chain-sprawl-check`, `chain-completeness-check`, `governance-currency`,
  `ad-citation-check`: exit 0 each.
- `git diff --check 3572711b HEAD`: exit 0.
- `tickets.py status` for doctor, marshal and steward: exit 0 each. On a scratch copy of the store, `tickets.py mark` of a
  Story that carries a key exits 0, and spec-lint on that copy after it exits 0.

### Flag inventory

Runtime capabilities with no flag, by `Runtime CAPs with no flag` in the eight reports. The scripts of the base, run on
this tree, also give 110.

| | atlas | doctor | herald | marshal | mason | scribe | steward | warden | sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Before, read at `812dd9ca` | 5 | 2 | 13 | 48 | 5 | 12 | 15 | 2 | 102 |
| After | 5 | 3 | 13 | 50 | 5 | 13 | 19 | 2 | 110 |

### Not run or not verified

- The whole suites of doctor, marshal, steward, core, herald and scribe.
- `pr-preflight`, `detectors-ci`, the spec surface check and its stamp, and the regeneration of
  `docs/reference/roadmap.md`.
- Marshal 142.3, marshal 142.5 and steward 179.1 were not built when their Story files were read. The two marshal
  Stories carry `no-new-user-surface`, to confirm when they are built.
- Marshal 142.4 was judged by `git diff 52a64752 w46b-marshal-4`, not by a merged change.
- Herald 76.1, 76.3, 76.4 and 76.5 were not built when their entries were read. Their values rest on the entry's text.

## Review
