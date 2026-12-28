---
title: "Scribe's nine commands take --format and --json"
ticket: 7
status: built
baseline_revision: "357b67228"
---

# 22.7 result

UNIFY-CAP-5. `S` is `src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py`; `U` is
`src/shared/packages/pyforge-scribe/tests/unit`; `C` is `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md`.
Source commit `eba288f491`; the next commit re-anchors the `pyforge-scribe` 0.1.4 skill in place, as its citations moved.

Scribe is a typer CLI, so `align_json_options` cannot reach it: each command declares both options, `--format` with
the choices `text` and `json` (`S:118`, `S:123`) and `--json` (`S:124`); either one asks for JSON (`S:127`). Each
command prints one object, `json.dumps(…, sort_keys=True)` (`S:131`), of the data its text prints; its text, stderr and
exit codes do not change. `capture --promote` and `capture --transcripts` print a proposal and ask before they write, so
with JSON they refuse with exit 2 (`S:196`). A refusal or failure stays on stderr with its exit code in both modes, as
in text.

The red: the 23 JSON cases in `U` were written first and failed with `No such option: --format` or `--json`. Each one
also pins its command's default text byte for byte against its JSON values, and those halves pass on the old code by
design. `U/test_cli.py:2025` (incremental `index refresh`) was added after the change, and fails on the old code for the
same missing option.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| `capture` | `S:196`, `S:251` | `U/test_cli.py:1853` (`{"captured"}`, the record written; the text line exact), `:1875` (JSON refuses `--promote` and `--transcripts`, exit 2) | passed |
| `promotion-lag` | `S:325`, `S:335`, `S:965` (`_lag_payload`) | `U/test_promotion_lag.py:310` (source, counts, median, the notes `--limit` keeps; the text equals `render(…) + "\n"`), `:347` (no private folder) | passed |
| `graph compile` | `S:470`, `S:478`, `S:991` (`_compile_payload`) | `U/test_cli.py:1888` (counts, store, warnings; the text line exact), `:1909` (an overlapping run is `skipped`) | passed |
| `recall` | `S:547` | `U/test_cli.py:1924` (`grounded`, `answer`, `citation`, null when not grounded; the two text lines exact) | passed |
| `index build`, `report`, `move-list` | `S:610`, `S:632`, `S:646` | `U/test_cli.py:1946`, `:1959`, `:1975` (each object's keys; each text line exact) | passed |
| `index refresh` | `S:730`, `S:777`, `S:855`, `S:1003` (`_refresh_payload`) | `U/test_cli.py:1988` (full rebuild), `:2012` (`--declare`), `:2025` (incremental); each text exact | passed |
| `catalog bmad-estate` | `S:933`, `S:946`, `S:952` | `U/test_catalog_bmad_estate.py:1079` (render, write, check current and drifted, exit 1 kept; the drift lines exact) | passed |
| Known gaps and the contract | `tests/scripts/fixtures/command_output/known-gaps.txt` (58 rows; no `scribe`); `C:28`–`C:36` | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py`; scribe's `test_public_contract.py` | 8 passed; passed |
| Scribe's suites | — | `pyforge-scribe-test`; `pyforge-scribe-live-test`; `pyforge-scribe-coverage-gate` | 762 passed, 5 skipped; 723 passed, 1 skipped; exit 0 |

Both spellings are held: each test above that takes `spelling` runs once with `--format json` and once with `--json`.
The live half first failed in two places: `C` lacked the eighteen new flags, and the skill's citations into `cli.py` had
moved. Both are fixed; the skill is re-anchored in place at 0.1.4, with 10 `source_line` values in its provenance map,
four of them `def` lines found by name and one cited range extended to the command's new last line.
