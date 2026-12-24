---
title: "the upstream to-do check reports a malformed field as a finding, and its rule covers an item either fix would clear"
ticket: 19
status: in-progress
---

# 164.19 result

## Verification & AC Proof

The Story is not done, and its status stays `in-progress`. Two things its `verify` line asks are not met: exit 2, and
the `fix_kind` rule. The entry covers `STEWRD-CAP-167`. All runs below are of 2026-12-24.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| a list in `state`, `decided_by` or `target.kind` gives a finding | `scripts/upstream_todos_check.py:29`, `:31`, `:32` are tuples, compared at `:144`, `:149`, `:185` | `tests/scripts/test_upstream_todos_check.py:154`, through `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_upstream_todos_check.py -q -p no:cacheprovider` | with the script as at `d0845972`: exit 1, `6 failed, 40 passed`, six `TypeError` lines (`cannot use 'list' as a set element`, or `'dict'`). With the change: exit 0, `46 passed` |
| exit 2 for that finding: NOT met | `scripts/upstream_todos_check.py:279` returns 1 for findings; `:270` and `:273` return 2 when the check could not run | the script with `--registry` on a scratch file: `state: bogus` with the script as at `d0845972`, then `state: [word]` with the change | both runs exit 1. `docs/reference/judgement-vocabulary.md` gives 2 to "could not run" for script detectors |
| each of the three untested findings has a test that fails with it removed | `scripts/upstream_todos_check.py:112`, `:124`, `:128`; tests at `tests/scripts/test_upstream_todos_check.py:173`, `:178`, `:185` | `mutate.py` in the lane's scratch folder replaces one `findings.append` with `pass` on a copy and runs the three tests | `7 passed` with the script as written; `3 failed`, `1 failed` and `3 failed` with the findings at `:112`, `:124` and `:128` removed. `mutate_base.py` runs the test file as at `d0845972` the same way: `33 passed` with each one removed |
| the how-to says which `fix_kind` an item takes when either fix would clear it, and the two named items follow it: NOT met | `docs/how-to/track-upstream-todos.md:26`; `docs/foundry/upstream-todos.yaml:267`, `:336` | `git diff --stat d0845972 -- docs/` and `grep -n fix_kind docs/foundry/upstream-todos.yaml` | the diff prints nothing: no rule is written and no label is changed. `node26-pymupdf-macos` reads `feedstock`; `refresh-langchainhub-packaging` reads `source`. For the second, the how-to's copied-cap sentence points to `source` (the `packaging` cap is langchainhub's own), and its `feedstock` row ("the project needs no change") fits the other route, where the langflow recipe drops the dependency. The choice is left to the lead |
| `upstream-todos-check` exits 0 | `pixi.toml:1878` | `pixi run --frozen -e pyforge-guild upstream-todos-check` | exit 0, `OK: upstream-todos.yaml matches sbom-gaps upstream rows and draft rules` |

`probe_fields.py` in the scratch folder puts a list, then a mapping, in each of 18 fields of one item, with `state`
`proposed`, `tracking` or `retired`, and calls the check: `108 runs, 0 raised`. It did not try the states `drafted`,
`filed` or `resolved`, or a value nested inside `evidence` or `history`.

### Gates

Each ran with `pixi run --frozen` on the code of `0295bb78`, red ones first.

- `detectors-ci` (`pyforge-guild`), exit 1: `docs-currency` fails on seven pages. 57 of the 59 selected detectors passed, and
  `platform-policy-suite` measured nothing, as this worktree has no `platform-ci-test` environment. The seven pages are
  `docs/explanation/the-tier-model-and-data-flow.md`, `docs/how-to/driving-a-pyforge-station-backlog.md`,
  `docs/how-to/presentation-deck.md`, `docs/how-to/track-upstream-todos.md`, `docs/reference/story-spec-flag-block.md`,
  `docs/explanation/one-chain-lock-and-mop.md` and `docs/explanation/pyforge-estate-overview.md`. For the six besides
  `track-upstream-todos.md`, a `git diff --quiet d0845972 -- <source>` loop over each page's `sources:` list found no
  difference.
- `pyforge-steward-live-test`, exit 1: 1 failed, 2655 passed, 4 skipped.
  `test_the_guild_covers_name_their_enforcing_work` names one entry in each of three guild epics, and
  `git diff --stat d0845972` lists no guild file. It was not run on `d0845972`.
- `pyforge-steward-test`, exit 1 then exit 0: the first run failed
  `test_three_sleeping_lanes_finish_under_two_seconds_with_overlapping_offsets`, a timing test, on a loaded machine
  (`uptime` read a load average near 38). The re-run gave 3093 passed, 3 skipped, and 33 passed.
- `upstream-todos-check`, exit 0.
- `lint-types` (`pyforge-guild`), exit 0.
- `scripts-lib-test` (`pyforge-guild`), exit 0: 1767 passed, 3 skipped.
- `pyforge-doctor-scripts-test` (`pyforge-ci`), exit 0: 2637 passed, 134 skipped. The check's test file skips there,
  as `pyforge-ci` has no PyYAML; `scripts-lib-test` runs it.
- `test_station_tests_trigger_map.py` (`pyforge-steward`), exit 0: 69 passed.

`docs-currency` page this change made stale: `docs/how-to/track-upstream-todos.md`, which lists
`scripts/upstream_todos_check.py` under `sources:`. Not run: the full `pr-preflight`, and `spec_surface_check.py` on
its own.

## Review
