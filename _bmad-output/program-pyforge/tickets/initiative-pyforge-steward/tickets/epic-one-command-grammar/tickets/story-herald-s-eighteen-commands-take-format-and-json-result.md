---
title: "Herald's eighteen commands take --format and --json"
ticket: 8
status: built
baseline_revision: "920a0eb73"
---

# 22.8 result

UNIFY-CAP-5. `H` is `src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py`; `T` is
`src/shared/packages/pyforge-herald/tests/unit/test_cli_json_output.py`; `C` is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md`. Source commit `a41241d169`; the next
commit re-anchors the `pyforge-herald` 0.1.12 skill in place, as `main` and `dispatch` moved.

Each verb takes herald's own `--json`/`-j` flag, as `deck exports`, `hand-merge`, `currency` and `history` already
did, and herald's `align_json_options` call (`H:789`) gives it `--format text|json`; the Story's description names the
pair the other way round, and the end state is the same two spellings. The seven deck verbs declare the flag
(`H:270`, `H:312`, `H:324`, `H:364`, `H:438`, `H:461`, `H:478`). The eleven `success` and `notice` verbs take it from
one parent (`H:211`, attached from `H:579`) whose default is `SUPPRESS`, as `notice list` already does, so
`herald success --json list`, the group's own spelling, still reaches the verb. Each verb prints one JSON object of
the data its text prints, through `dispatch(…, json_output=args.json)`, so a failure is herald's one JSON error line
on stderr. Under JSON a confirmation or a missing-field prompt goes to stderr (`H:225`), so stdout holds the object;
a declined write prints the object with its verb's boolean false (`published`, `closed`, `authored`, `recorded`).

Two verbs already printed JSON: `deck qa` prints its report as one object in both modes (`H:1089`), and `deck
pptx-spec` without `-o` prints the spec in both (`H:1164`); with `-o` its JSON names the file written. `success list`
keeps the shape its group spelling has always had, one object per claim per line (`H:1525`): it is pinned by
`test_cli_success.py:192` and a how-to counts claims by line, so one `{"claims": [...]}` object would break a shipped
interface. `success get` and `notice get` already printed one object; they gain the verb-level spelling only.

The red: the 43 cases in `T` were written first and all failed on `920a0eb73`, a verb-level `--json` being an
unrecognised argument (exit 2); each also pins its verb's default text exactly against its JSON values.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| `deck publish` | `H:924` | `T:71` (slug, dry run, counts; the text line exact), `T:91` (a JSON failure: empty stdout, the JSON error line, exit 2) | passed |
| `deck sync-all` | `H:995` | `T:112` (each deck's labels, published artifacts and error; the text lines exact), `T:140` (no deck) | passed |
| `deck record-publish` | `H:1070` | `T:153` (the record; the text line exact) | passed |
| `deck qa` | `H:1089` | `T:178` (the report; the text equals the JSON) | passed |
| `deck pptx-spec`, `pptx-fill`, `pptx-native` | `H:1164`, `H:1165`, `H:1183`, `H:1208` | `T:192`, `T:209`, `T:224` (the spec or the file written; each text line exact) | passed |
| `success create`, `review`, `publish` | `H:1444`, `H:1464`, `H:1499`, `H:1505` | `T:255`, `T:270` (the group's `--json` still reaches the verb), `T:278`, `T:303`, `T:324` (the prompt on stderr, a declined publish), `T:343` (a refusal: empty stdout, the JSON error line) | passed |
| `success list`, `get`, `validate` | `H:1525`, `H:1547`, `H:1586` | `T:357` (one object per claim per line), `T:370`, `T:385` (one claim and `--all`; each text line exact) | passed |
| `notice author`, `publish`, `get`, `close`, `archive` | `H:1677`, `H:1693`, `H:1711`, `H:1717`, `H:1746`, `H:1774`, `H:1785`, `H:1804`, `H:1810` | `T:408`, `T:430` (a missing field prompted on stderr), `T:451`, `T:470`, `T:492`, `T:511`, `T:534` (each declined write) | passed |
| Known gaps and the contract | `tests/scripts/fixtures/command_output/known-gaps.txt` (40 rows; no `herald`); `C:29`–`C:54` | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py tests/scripts/test_json_output_spellings.py`; herald's live half | 29 passed; passed |
| Herald's suites | — | `pyforge-herald-test`; `pyforge-herald-live-test`; `pyforge-herald-coverage-gate` | 1232 passed, 3 skipped; 932 and 5 passed; exit 0 |

Both spellings are held: each test above that takes `spelling` runs once with `--json` and once with `--format json`.
The live half first failed where the skill's citations into `cli.py` had moved; the skill is re-anchored in place at
0.1.12, with `main` and `dispatch` moved in its provenance map and each verb's cited parser block taking in its new
`--json` line. `dispatch`'s docstring no longer names `deck qa`, `success publish` and `notice author` as verbs
without `--json`.
