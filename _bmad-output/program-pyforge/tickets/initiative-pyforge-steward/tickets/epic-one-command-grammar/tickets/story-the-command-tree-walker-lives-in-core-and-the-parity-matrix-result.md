---
title: "The command tree walker lives in core and the parity matrix walks the live trees"
ticket: 3
status: done
baseline_revision: "2e19cb00c7599660a1dfa5c5cb752863a09e9938"
---

# 22.3 result

UNIFY-CAP-5. Minted 2026-12-28 on the operator's rulings of 2026-12-27 (the design) and 2026-12-28 (a guild-env test
module, an explicit hook for a fixed-listing front, three Stories); the steward Dream's entry of 2026-12-28. `C` is
`src/shared/packages/pyforge-core`, `W` is `C/src/pyforge/core/cli_tree.py`.

The red: the guild test with atlas's hook taken out failed the walk ("pyforge-atlas: --help reached no parser") and
found `PREPARATORY_UNINTROSPECTABLE` still on the front door (2 failed, 1 passed); the core unit tests failed to
collect before `W` existed.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| The walker walks argparse in a child | `W:80` (`walk_script`), `W:169` (`_walk_argparse`), `W:134` (`_intercept_help`), `W:217` (`main`) | `C/tests/unit/test_cli_tree.py:59`, `:116`, `:126`, `:173`, `:187` | passed in `-e pyforge-core` and `-e pyforge-guild` |
| click, and typer's vendored click | `W:36` (`_CLICK_CORES`), `W:195` (`_walk_click`) | `C/tests/unit/test_cli_tree.py:145`; `tests/scripts/test_station_command_trees.py:197` (a real click group and typer app, walked in a child); scribe walked live in the guild (9 commands with no subcommand) | passed; typer 0.30 renders help through `typer._click`, which click's own patch never reached |
| A fixed-listing front through the hook | `W:28` (`VERB_TABLE_HOOK`), `W:205` (`walk_entry`); `src/shared/packages/pyforge-atlas/src/pyforge/atlas/__main__.py:14` | `C/tests/unit/test_cli_tree.py:80`; `src/shared/packages/pyforge-atlas/tests/unit/test_cli_front.py:259` | passed; red before the hook line |
| Refusals name the target | `W:39` (`CliTreeError`) | `C/tests/unit/test_cli_tree.py:88`, `:93`, `:100` | passed |
| The parity matrix walks all eight stations in the guild | `tests/scripts/test_station_command_trees.py:44`; listed in `tests/scripts/scripts-lib-test.txt` | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py` | 3 passed; 184 commands with no subcommand across the eight primary console scripts |
| No silent skip; the waiver is gone | `C/src/pyforge/core/dispatch.py` (the waiver removed); `C/tests/meta/test_cli_parity_matrix.py` removed | `tests/scripts/test_station_command_trees.py:58`, `:67` | passed |
| The guard against station logic in dispatch is kept | `C/tests/unit/test_dispatch.py:500` | the core package half | passed |
| The leaf's contract | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-core/contract.md:104` (the module), the dispatch names | `C/tests/meta/test_public_contract.py` | passed |
| Living citations | the foundry case list (`k-core-parity-verbs` now cites core's walker test, `C/tests/unit/test_cli_tree.py:59`, since a case row names a package test), the steward capabilities page (UNIFY-CAP-5), the dossier's core note; `flag-inventory` regenerated | — | updated; dated records left as written |
| Suites | — | `pyforge-core-package-test`, `pyforge-core-live-test` in `-e pyforge-core`; `test_cli_front.py` in `-e pyforge-atlas` | exit 0 (671 and 2,310 passed); 17 passed |
| Coverage | — | `test_cli_tree.py` under `--cov` in `-e pyforge-guild` (no gate judges `pyforge-core`) | `W` 89% |

## Review

Review 1, 2026-12-28, an independent session: FAIL. The walker, the hook and the tests held: every acceptance row read
as cited at `ecb02809f`, the three suites passed (75 in `-e pyforge-core`, 14 in `-e pyforge-guild`, 17 in
`-e pyforge-atlas`), six mutations of the source each failed a test, and a live walk left the worktree unchanged. One
living file still ran the deleted test.

| Finding | Severity | Answer |
| --- | --- | --- |
| `.github/workflows/pyforge-pip-install.yml` passed the deleted `tests/meta/test_cli_parity_matrix.py` to pytest, so the pip-install lane would stop at exit 4; its header still said three `tests/meta` files | high | Fixed: the path is gone, the step is named for what it runs, and the header says two files |
| `_invoke` set `sys.argv` and never restored it, so an in-process walk left it changed for the rest of the session | low | Fixed: `W:151` restores it in a `finally`; `C/tests/unit/test_cli_tree.py:187` asserts `sys.argv` is unchanged, red before the fix |
| The click path was read only from stand-in objects; the intercept was held only by the live scribe walk | low | Fixed: `tests/scripts/test_station_command_trees.py:197` walks a real click group and a typer app through `walk_script`; with `typer._click.core` dropped from `_CLICK_CORES` the typer walk failed, and with both dropped the click walk failed |
| The reachability assertion nearly always passes, since `dispatch_argv` forwards any verb | info | Kept as written: the old matrix had the same reach, and the capabilities page already says per-verb dispatch is not exercised |

After the fixes: `pyforge-core-test` in `-e pyforge-core` exit 0 (2,310 passed); the guild module exit 0 (6 passed).
