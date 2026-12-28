---
title: "Marshal's five remaining commands take --format and --json"
ticket: 6
status: done
baseline_revision: "60107bd5c"
---

# 22.6 result

UNIFY-CAP-5. `M` is `src/shared/packages/pyforge-marshal`; `C` is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md`. Source commit
`dee5fe9a25`; `241d6b58e` re-anchors the `pyforge-marshal` 0.1.5 skill in place, as its citations moved.

The red: the JSON tests were written first. The preserve ones failed with `unrecognized arguments: --format json`,
checkpoint's with `unexpected keyword argument 'fmt'` and `SystemExit: 2`, and resolve's JSON test with a
`JSONDecodeError` on its text output. The default-output tests (`test_preserve_cli.py:514`, and after review
`test_factory_challenge.py:1883` and the exact-line assertion at `test_preserve_cli.py:463`) pass on the old code too:
they guard text that must not change, so they are regression guards, not red-first tests.

Each command's default output is the one it printed before. The three preserve verbs already printed one JSON line;
`--format json` wraps the same data in marshal's envelope, as `preserve list` does. `factory checkpoint` prints the
envelope too, with its precondition findings (`MRS-CHK-001` to `003`) in it, and a skipped commit that exits 1 reads
`unevaluable`, the verdict whose code is 1; its skipped line still goes to stderr in
both modes, and its exit codes do not change. `factory challenge resolve` prints one object, as `factory challenge`
does: the accepted lines, the two counts, the report written and the hand-off to `bmad-agent-po` (null when nothing was
accepted). Its `--format` defaults to `SUPPRESS`, so a value given before `resolve` survives.

Under `--format json` a preserve or git failure of `preserve tag` or `preserve push` is the envelope's `MRS-PRESERVE-001`
finding, and its message stays on stderr. A usage error (exit 2: not a worktree, no tags, a malformed tag, a refused
`resolve`) prints only to stderr in both modes, as marshal's usage errors do everywhere.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| `preserve tag` | `M/src/pyforge/marshal/cli/preserve.py:71`, `:138`, `:142` (`_print_result`) | `M/tests/unit/test_preserve_cli.py:452`, both spellings: the default output is byte-for-byte `json.dumps(…, sort_keys=True)` (`:463`) with `refname`, `commit`, `noop`; the envelope's `data` is the same | passed |
| `preserve retire` | `preserve.py:95`, `:339` | `test_preserve_cli.py:474`, both spellings: the default output is byte-for-byte `json.dumps(…, sort_keys=True)`; the envelope names `tag`, `evidence`, `retired_at` | passed |
| `preserve push` | `preserve.py:89`, `:316` | `test_preserve_cli.py:497`: a refused tag is `gate-failed` with `MRS-PRESERVE-002` and `{"pushed": [], "refused": [ref]}`; `:514`: the default output is unchanged | passed |
| `factory checkpoint` | `M/src/pyforge/marshal/cli/loop_run.py:1281`; `M/src/pyforge/marshal/cli/checkpoint.py:29`, `:101`, `:108`, `:116` | `M/tests/unit/test_checkpoint_cli.py:185` (committed), `:204` (skipped, exit 1), `:219` (`MRS-CHK-003`), `:232` (both spellings parse to `json`, none to `text`), `:152` (the entry passes `format`); the text tests above them unchanged | passed |
| `factory challenge resolve` | `M/src/pyforge/marshal/cli/challenge.py:204`, `:1116` | `M/tests/unit/test_factory_challenge.py:1844` (the object's five keys), `:1870` (both spellings, before or after `resolve`; neither is `text`), `:1883` (with neither flag, through the real parser, stdout is exactly the old text); `:1126` and the other resolve tests pin `format="text"`, the real default, and pass unchanged | passed |
| Known gaps and the contract | `tests/scripts/fixtures/command_output/known-gaps.txt` (67 rows; no `marshal`); `C:64`, `:65`, `:81`–`:83` | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py`; marshal's `test_public_contract.py` | 8 passed; passed |
| Marshal's suites | — | `pyforge-marshal-test`; `pyforge-marshal-live-test`; `pyforge-marshal-coverage-gate` | 14593 passed, 17 skipped, and 31 passed; 1056 passed; exit 0 |

The live half first failed in two places: `C` lacked the ten new flags, and the skill's citations into
`cli/challenge.py`, `cli/loop_run.py` and `cli/checkpoint.py` had moved. Both are fixed: `C` names the flags, and the
skill is re-anchored in place at 0.1.5, with 46 `source_line` values in its provenance map.

## Review

Review 1, 2026-12-28, an independent session: FAIL on one medium finding. Text output, stderr and exit codes matched
`60107bd5c` byte for byte in seven cases run through the real `main`; both spellings worked; each JSON test failed with
its fix reverted; the contract, `known-gaps.txt` and the 70 re-anchored skill citations checked out.

| Finding | Severity | Answer |
| --- | --- | --- |
| No test pinned the default text of `preserve tag` or `challenge resolve`: an indented tag line and a JSON resolve line both passed | medium | Fixed: `test_preserve_cli.py:463` asserts the exact line; `test_factory_challenge.py:1883` pins resolve's stdout through the parser |
| Under `--format json`, error paths printed nothing to stdout | low | Fixed for failures: `preserve.py:156` (`_print_error`), called at `:135`, `:280`, `:300`, puts `MRS-PRESERVE-001` in the envelope; held by `test_preserve_cli.py:533`, `:553`. Usage errors stay on stderr, as said above |
| A skipped commit's JSON said `error` (exit 4) while the command exits 1 | low | Fixed: `checkpoint.py:126` says `unevaluable`; `test_checkpoint_cli.py:204` |
| `preserve tag --from <missing folder>` crashed | low | Fixed: `preserve.py:237`; `test_preserve_cli.py:524` |
| The stamp took in bug 71.3's `test_dispatch.py` drift silently, and the reconcile line left out `challenge.py` and `loop_run.py` | low | Fixed: the marshal memlog's line names both, and the absorbed path with its commit |
| The resolve JSON test's docstring claimed the report but nothing asserted it | info | Fixed: `test_factory_challenge.py:1844` asserts F1 accepted and F3 rejected in the written report |
| The result miscounted the red tests and called the push-default test red | info | Fixed in the paragraph above |
