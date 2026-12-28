---
title: "Marshal's five remaining commands take --format and --json"
ticket: 6
status: built
baseline_revision: "60107bd5c"
---

# 22.6 result

UNIFY-CAP-5. `M` is `src/shared/packages/pyforge-marshal`; `C` is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md`. Source commit
`dee5fe9a25`; `241d6b58e` re-anchors the `pyforge-marshal` 0.1.5 skill in place, as its citations moved.

The red: the eight new tests were written first. The preserve ones failed with `unrecognized arguments: --format json`,
checkpoint's with `unexpected keyword argument 'fmt'` and `SystemExit: 2`, and resolve's JSON test with a
`JSONDecodeError` on its text output.

Each command's default output is the one it printed before. The three preserve verbs already printed one JSON line;
`--format json` wraps the same data in marshal's envelope, as `preserve list` does. `factory checkpoint` prints the
envelope too, with its precondition findings (`MRS-CHK-001` to `003`) in it; its skipped line still goes to stderr in
both modes, and its exit codes do not change. `factory challenge resolve` prints one object, as `factory challenge`
does: the accepted lines, the two counts, the report written and the hand-off to `bmad-agent-po` (null when nothing was
accepted). Its `--format` defaults to `SUPPRESS`, so a value given before `resolve` survives.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| `preserve tag` | `M/src/pyforge/marshal/cli/preserve.py:71`, `:137`, `:141` (`_print_result`) | `M/tests/unit/test_preserve_cli.py:452`, both spellings: the default line parses to `refname`, `commit`, `noop`; the envelope's `data` is the same | passed |
| `preserve retire` | `preserve.py:95`, `:326` | `test_preserve_cli.py:472`, both spellings: the default output is byte-for-byte `json.dumps(…, sort_keys=True)`; the envelope names `tag`, `evidence`, `retired_at` | passed |
| `preserve push` | `preserve.py:89`, `:303` | `test_preserve_cli.py:495`: a refused tag is `gate-failed` with `MRS-PRESERVE-002` and `{"pushed": [], "refused": [ref]}`; `:512`: the default output is unchanged | passed |
| `factory checkpoint` | `M/src/pyforge/marshal/cli/loop_run.py:1281`; `M/src/pyforge/marshal/cli/checkpoint.py:29`, `:101`, `:108`, `:116` | `M/tests/unit/test_checkpoint_cli.py:185` (committed), `:204` (skipped, exit 1), `:219` (`MRS-CHK-003`), `:232` (both spellings parse to `json`, none to `text`), `:152` (the entry passes `format`); the text tests above them unchanged | passed |
| `factory challenge resolve` | `M/src/pyforge/marshal/cli/challenge.py:204`, `:1116` | `M/tests/unit/test_factory_challenge.py:1844` (the object's five keys), `:1867` (both spellings, before or after `resolve`; neither is `text`); `:1126` and the other resolve tests pin `format="text"`, the real default, and pass unchanged | passed |
| Known gaps and the contract | `tests/scripts/fixtures/command_output/known-gaps.txt` (67 rows; no `marshal`); `C:64`, `:65`, `:81`–`:83` | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py`; marshal's `test_public_contract.py` | 8 passed; passed |
| Marshal's suites | — | `pyforge-marshal-test`; `pyforge-marshal-live-test`; `pyforge-marshal-coverage-gate` | 14593 passed, 17 skipped, and 31 passed; 1056 passed; exit 0 |

The live half first failed in two places: `C` lacked the ten new flags, and the skill's citations into
`cli/challenge.py`, `cli/loop_run.py` and `cli/checkpoint.py` had moved. Both are fixed: `C` names the flags, and the
skill is re-anchored in place at 0.1.5, with 46 `source_line` values in its provenance map.
