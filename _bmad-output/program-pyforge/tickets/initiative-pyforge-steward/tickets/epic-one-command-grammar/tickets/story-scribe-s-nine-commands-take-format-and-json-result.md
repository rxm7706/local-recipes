---
title: "Scribe's nine commands take --format and --json"
ticket: 7
status: done
baseline_revision: "357b67228"
---

# 22.7 result

UNIFY-CAP-5. `S` is `src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py`; `U` is
`src/shared/packages/pyforge-scribe/tests/unit`; `C` is `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md`.
Source commit `eba288f491`; the next commit re-anchors the `pyforge-scribe` 0.1.4 skill in place, as its citations moved.

Scribe is a typer CLI, so `align_json_options` cannot reach it: each command declares both options, `--format` with
the choices `text` and `json` (`S:119`, `S:124`) and `--json` (`S:125`); either one asks for JSON (`S:128`). Each
command prints one object, `json.dumps(…, sort_keys=True)` (`S:138`), of the data its text prints; its text, stderr and
exit codes do not change. `capture --promote` and `capture --transcripts` print a proposal and ask before they write, so
with JSON they refuse with exit 2 (`S:203`). A refusal or failure stays on stderr with its exit code in both modes, as
in text.

The red: the 23 JSON cases in `U` were written first and failed with `No such option: --format` or `--json`. Each one
also pins its command's default text byte for byte against its JSON values, and those halves pass on the old code by
design. `U/test_cli.py:2042` (incremental `index refresh`) was added after the change, and fails on the old code for the
same missing option.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| `capture` | `S:203`, `S:258` | `U/test_cli.py:1853` (`{"captured"}`, the record written; the text line exact), `:1876` (JSON refuses `--promote` and `--transcripts`, exit 2) | passed |
| `promotion-lag` | `S:332`, `S:342`, `S:978` (`_lag_payload`) | `U/test_promotion_lag.py:310` (source, counts, median, the notes `--limit` keeps; the text equals `render(…) + "\n"`), `:347` (no private folder) | passed |
| `graph compile` | `S:478`, `S:486`, `S:1004` (`_compile_payload`) | `U/test_cli.py:1905` (counts, store, warnings; the text line exact), `:1926` (an overlapping run is `skipped`) | passed |
| `recall` | `S:555` | `U/test_cli.py:1941` (`grounded`, `answer`, `citation`, null when not grounded; the two text lines exact) | passed |
| `index build`, `report`, `move-list` | `S:619`, `S:642`, `S:656` | `U/test_cli.py:1963`, `:1976`, `:1992` (each object's keys; each text line exact) | passed |
| `index refresh` | `S:741`, `S:789`, `S:868`, `S:1016` (`_refresh_payload`) | `U/test_cli.py:2005` (full rebuild), `:2029` (`--declare`), `:2042` (incremental); each text exact | passed |
| `catalog bmad-estate` | `S:946`, `S:959`, `S:965` | `U/test_catalog_bmad_estate.py:1079` (render, write, check current and drifted, exit 1 kept; the drift lines exact) | passed |
| Known gaps and the contract | `tests/scripts/fixtures/command_output/known-gaps.txt` (58 rows; no `scribe`); `C:28`–`C:36` | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py`; scribe's `test_public_contract.py` | 8 passed; passed |
| Scribe's suites | — | `pyforge-scribe-test`; `pyforge-scribe-live-test`; `pyforge-scribe-coverage-gate` | 762 passed, 5 skipped; 723 passed, 1 skipped; exit 0 |

Both spellings are held: each test above that takes `spelling` runs once with `--format json` and once with `--json`.
The live half first failed in two places: `C` lacked the eighteen new flags, and the skill's citations into `cli.py` had
moved. Both are fixed; the skill is re-anchored in place at 0.1.4, with 10 `source_line` values in its provenance map,
four of them `def` lines found by name and one cited range extended to the command's new last line.

## Review

Review 1, 2026-12-28, an independent session: FAIL on one medium finding. Text output, stderr and exit codes matched
`357b67228` in 30 cases across the nine commands, error and refusal paths included; each of the 24 JSON cases failed
on the old CLI; the suites, the guild check, spec-surface and `detectors-ci` exited 0.

| Finding | Severity | Answer |
| --- | --- | --- |
| With the real graphify, `index build`, `report` and `refresh`, and `graph compile` with `SCRIBE_GRAPHIFY_EXTRA=1`, printed graphify's `AST cache:` line on stdout before the JSON object; the tests' fake graphify printed nothing | medium | Fixed: under JSON that work runs with stdout sent to stderr (`S:132`, used at `S:470`, `S:611`, `S:634`, `S:731`, `S:781`, `S:855`); the text is unchanged. `U/test_cli.py:2080`, whose fake graphify prints as the real one does, failed on all four commands before the fix (`JSONDecodeError`). Rerun as a subprocess with the real graphify: each stdout parses and the line is on stderr, while the text still prints it on stdout |
| `tests/scripts/test_json_output_spellings.py` still exempted scribe as "a typer app with no JSON option" | low | Fixed: the reason now says each command declares `--format` and `--json` itself |
| The skill's API reference said `index_move_list` takes no option; the provenance `params` left out the two options | low | Fixed: the entry names `--format` and `--json`; the eight converted commands' provenance entries name `output_format` and `as_json` (`promotion_lag_cmd` has no entry) |
| The capture refusal test did not check stdout or that nothing was written; no JSON failure had a test | low | Fixed: `U/test_cli.py:1876` asserts an empty stdout and an unchanged tree; `:1892` holds a JSON failure (`index refresh --declare missing.json`) to exit 2 and an empty stdout |
| The capture text check built its expected line from the output itself | low | Fixed: `U/test_cli.py:1853` pins `captured: .agents/memory/project/<the record's name>` |
| The contract's `capture` row did not mention the JSON refusal | info | Fixed: `C:28` says `--promote` and `--transcripts` exit 2 under JSON and write nothing |
| The hand-written reconcile lines left `cli.py` out of their paths | info | This answer's scribe memlog line names it |
