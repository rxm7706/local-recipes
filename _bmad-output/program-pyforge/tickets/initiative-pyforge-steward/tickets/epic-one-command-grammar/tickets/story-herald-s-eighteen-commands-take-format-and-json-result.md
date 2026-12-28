---
title: "Herald's eighteen commands take --format and --json"
ticket: 8
status: done
baseline_revision: "920a0eb73"
---

# 22.8 result

UNIFY-CAP-5. `H` is `src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py`; `T` is
`src/shared/packages/pyforge-herald/tests/unit/test_cli_json_output.py`; `C` is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md`. Source commit `a41241d169`; the next
commit re-anchors the `pyforge-herald` 0.1.12 skill in place, as `main` and `dispatch` moved. Citations into `H`
are at `4cc3fd03a3`, the review fix, whose next commit re-anchors the skill again.

Each verb takes herald's own `--json`/`-j` flag, as `deck exports`, `hand-merge`, `currency` and `history` already
did, and herald's `align_json_options` call (`H:789`) gives it `--format text|json`; the Story's description names the
pair the other way round, and the end state is the same two spellings. The seven deck verbs declare the flag
(`H:270`, `H:312`, `H:324`, `H:364`, `H:438`, `H:461`, `H:478`). The eleven `success` and `notice` verbs take it from
one parent (`H:211`, attached from `H:579`) whose default is `SUPPRESS`, as `notice list` already does, so
`herald success --json list`, the group's own spelling, still reaches the verb. Each verb prints one JSON object of
the data its text prints, through `dispatch(…, json_output=args.json)`, so a failure is herald's one JSON error line
on stderr. Under JSON a confirmation or a missing-field prompt goes to stderr (`H:225`), so stdout holds the object;
a declined write prints the object with its verb's boolean false (`published`, `closed`, `authored`, `recorded`).

Two verbs already printed JSON: `deck qa` prints its report as one object in both modes (`H:1096`), and `deck
pptx-spec` without `-o` prints the spec in both (`H:1170`); with `-o` its JSON names the file written. `success list`
keeps the shape its group spelling has always had, one object per claim per line (`H:1533`): it is pinned by
`test_cli_success.py:192` and a how-to counts claims by line, so one `{"claims": [...]}` object would break a shipped
interface. `success get` and `notice get` already printed one object; they gain the verb-level spelling only.

The red: the 43 cases in `T` were written first and all failed on `920a0eb73`, a verb-level `--json` being an
unrecognised argument (exit 2); each also pins its verb's default text exactly against its JSON values.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| `deck publish` | `H:932` | `T:71` (slug, dry run, counts; the text line exact), `T:91` (a JSON failure: empty stdout, the JSON error line, exit 2) | passed |
| `deck sync-all` | `H:1003` | `T:112` (each deck's labels, published artifacts and error; the text lines exact), `T:140` (no deck) | passed |
| `deck record-publish` | `H:1077` | `T:153` (the record; the text line exact) | passed |
| `deck qa` | `H:1096` | `T:178` (the report; the text equals the JSON) | passed |
| `deck pptx-spec`, `pptx-fill`, `pptx-native` | `H:1170`, `H:1171`, `H:1189`, `H:1213` | `T:192`, `T:209`, `T:224` (the spec or the file written; each text line exact) | passed |
| `success create`, `review`, `publish` | `H:1452`, `H:1472`, `H:1507`, `H:1513` | `T:255`, `T:270` (the group's `--json` still reaches the verb), `T:278`, `T:303`, `T:324` (the prompt on stderr, a declined publish), `T:343` (a refusal: empty stdout, the JSON error line) | passed |
| `success list`, `get`, `validate` | `H:1533`, `H:1555`, `H:1594` | `T:357` (one object per claim per line), `T:370`, `T:385` (one claim and `--all`; each text line exact) | passed |
| `notice author`, `publish`, `get`, `close`, `archive` | `H:1685`, `H:1701`, `H:1719`, `H:1725`, `H:1754`, `H:1782`, `H:1793`, `H:1812`, `H:1818` | `T:408`, `T:430` (a missing field prompted on stderr), `T:451`, `T:470`, `T:492`, `T:511`, `T:534` (each declined write) | passed |
| Known gaps and the contract | `tests/scripts/fixtures/command_output/known-gaps.txt` (40 rows; no `herald`); `C:29`–`C:54` | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py tests/scripts/test_json_output_spellings.py`; herald's live half | 29 passed; passed |
| Herald's suites | — | `pyforge-herald-test`; `pyforge-herald-live-test`; `pyforge-herald-coverage-gate` | 1276 passed, 3 skipped (after the review fix); 932 and 5 passed; exit 0 |

Both spellings are held: each test above that takes `spelling` runs once with `--json` and once with `--format json`.
The live half first failed where the skill's citations into `cli.py` had moved; the skill is re-anchored in place at
0.1.12, with `main` and `dispatch` moved in its provenance map and each verb's cited parser block taking in its new
`--json` line. `dispatch`'s docstring no longer names `deck qa`, `success publish` and `notice author` as verbs
without `--json`, and after the review it names no exception.

## Review

Review 1, 2026-12-28, an independent session: PASS, no blocker or major finding. Without `--json` every converted verb's
text and exit code matched `920a0eb73`; under JSON each success and decline path printed one object and every prompt sat
inside the stderr redirect; the 43 cases all failed on the `920a0eb73` CLI; of 23 single-edit mutations of `H`, five were
caught and 18, each a dropped error-path `json_output` or a dropped prompt redirect, were not. Every finding is answered
in this pull request (`4cc3fd03a3`), test first: the nine new cases that cover a code change were red first, and each
pinning case went red when one verb's `json_output` or prompt redirect was edited out.

| Finding | Severity | Answer |
| --- | --- | --- |
| Error paths were untested for 16 verbs: dropping `json_output=args.json` from any verb but `deck publish` and `success publish` passed the suite | minor | Fixed: `T:581` runs each of 17 verbs (`T:558`, `deck exports` added) in both spellings with an operation that raises `HeraldError`, and asserts an empty stdout and the one JSON line; dropping `notice close`'s `json_output` turns its two cases red |
| The prompt redirect on `notice publish`, `close` and `archive` was untested, as `T:534` stubs `auth.confirm` | minor | Fixed: `T:644` declines each with a real `n` on stdin and asserts the prompt on stderr and the declined object alone on stdout; dropping `close`'s redirect turns its case red |
| A flag-off refusal under `--json` was a plain line, where the docs say every error is one JSON object | minor | Fixed: `_flag_off` (`H:882`) prints the refusal as `dispatch`'s JSON error object under `--json` and the same plain line without it; `deck publish`, `exports`, `hand-merge`, `record-publish`, `pptx-native` and `history` route through it; `T:613` holds both renderings for all six |
| The troubleshooting page said list-shaped output is NDJSON, but `deck sync-all` and `success validate --all` print one object, and `notice list` one array | minor | Fixed: the page says one object per command, except `progress --list` and `success list` (NDJSON) and `notice list` (one array), and that a flag-off refusal is JSON too |
| `progress <station> --update --json` printed its narrative prompt on stdout | minor | Fixed: the prompt sits inside `_prompts_to_stderr` (`H:1306`); `T:662` was red first |
| The docs' decline example named two objects only | nit | Fixed: the progress-claims page says a declined write prints an object whose verb flag (`published`, `authored`, `closed` or `recorded`) is false |
| `deck exports` errors stayed plain under `--json` | nit | Fixed: it passes `json_output=args.json` (`H:983`); its `T:581` cases were red first |
