---
title: "The command tree walker lives in core and the parity matrix walks the live trees"
ticket: 3
status: in-review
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
| The walker walks argparse in a child | `W:80` (`walk_script`), `W:167` (`_walk_argparse`), `W:134` (`_intercept_help`), `W:215` (`main`) | `C/tests/unit/test_cli_tree.py:58`, `:115`, `:125`, `:172`, `:186` | passed in `-e pyforge-core` and `-e pyforge-guild` |
| click, and typer's vendored click | `W:36` (`_CLICK_CORES`), `W:193` (`_walk_click`) | `C/tests/unit/test_cli_tree.py:144`; scribe walked live in the guild (9 commands with no subcommand) | passed; typer 0.30 renders help through `typer._click`, which click's own patch never reached |
| A fixed-listing front through the hook | `W:28` (`VERB_TABLE_HOOK`), `W:203` (`walk_entry`); `src/shared/packages/pyforge-atlas/src/pyforge/atlas/__main__.py:14` | `C/tests/unit/test_cli_tree.py:79`; `src/shared/packages/pyforge-atlas/tests/unit/test_cli_front.py:259` | passed; red before the hook line |
| Refusals name the target | `W:39` (`CliTreeError`) | `C/tests/unit/test_cli_tree.py:87`, `:92`, `:99` | passed |
| The parity matrix walks all eight stations in the guild | `tests/scripts/test_station_command_trees.py:39`; listed in `tests/scripts/scripts-lib-test.txt` | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py` | 3 passed; 184 commands with no subcommand across the eight primary console scripts |
| No silent skip; the waiver is gone | `C/src/pyforge/core/dispatch.py` (the waiver removed); `C/tests/meta/test_cli_parity_matrix.py` removed | `tests/scripts/test_station_command_trees.py:53`, `:62` | passed |
| The guard against station logic in dispatch is kept | `C/tests/unit/test_dispatch.py:500` | the core package half | passed |
| The leaf's contract | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-core/contract.md:104` (the module), the dispatch names | `C/tests/meta/test_public_contract.py` | passed |
| Living citations | the foundry case list (`k-core-parity-verbs`), the steward capabilities page (UNIFY-CAP-5), the dossier's core note; `flag-inventory` regenerated | — | updated; dated records left as written |
| Suites | — | `pyforge-core-package-test`, `pyforge-core-live-test` in `-e pyforge-core`; `test_cli_front.py` in `-e pyforge-atlas` | exit 0 (671 and 2,310 passed); 17 passed |
| Coverage | — | `test_cli_tree.py` under `--cov` in `-e pyforge-guild` (no gate judges `pyforge-core`) | `W` 89% |
