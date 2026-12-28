---
title: "Steward's thirty-nine commands take --format and --json"
ticket: 9
status: done
baseline_revision: "964ac0a1e"
---

# 22.9 result

UNIFY-CAP-5. `S` is `src/shared/packages/pyforge-steward/src/pyforge/steward/`; `U` is
`src/shared/packages/pyforge-steward/tests/unit/`; `T` is `U/test_cli_json_output.py`; `C` is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md`. Source commit `5668161ec0`;
the next commit, `e5fb3eb30`, re-anchors the `pyforge-steward` 0.1.9 skill in place, as 14 exports moved. The review
fix is `4f7bfb3fab`, and `f36d4b2e4` re-anchors the skill on it, as `main` moved; the citations below are at `4f7bfb3fab`.

Each leaf but `keys exec`, whose output is its child's, takes steward's own `--json` (`_json_flag`, `S/cli.py:511`),
and steward's `align_json_options` call (`S/cli.py:494`) gives it `--format text|json`; the Story's description names
the pair the other way round, and the end state is the same two spellings. A leaf under a parent that already takes
`--json` (`load`, `passport`, `glass`, `quarantine`) declares it with the default `SUPPRESS`, so the parent spelling
still reaches the verb (`S/cli.py:937`, `:954`, `:990`, `:1020`). `ledger-query --format` keeps its own choices and
takes `--json` as its `json` spelling (`S/cli.py:775`); `glass export --format` names csv or markdown, so it gets no
twin, and its JSON spelling is `--json`.

A verb prints, under JSON, one object of the data its text prints, through `render` or `json_result`
(`S/interfaces.py:77`). A failure is one line on stderr, `{"tool": "steward", "error": "DutyFailed", "message": …}`,
or the verb's own failure object compacted to that one line where it has one (`_failure_line`, `S/cli.py:2115`, used
at `:2151`); a kill switch that is off is `"FlagOff"` (`S/cli.py:2183`), and a flags tree that cannot be read is
`"FlagConfigError"` when the argv asks for JSON (`_json_in_tokens`, `S/cli.py:2123`, used at `:2190`). A verdict that
fails (audit findings, a restore-drill mismatch, a partial revoke, ungrounded text, a failed estate verify, a red
preflight, a failed watched pages run, a receipt not posted, a failed `deploy nic` or `sync reconcile` run) prints its
object on stdout with the failing exit code (`verdict_details`, `S/deploy_nic.py:689`, `S/sync.py:2107`). What a child
process prints goes to stderr under JSON (`stdout_to_stderr`, `S/interfaces.py:92`), so stdout holds the object. A
`deploy nic` object carries only the redacted journal line, never the child's raw output, which can hold credentials
(`S/deploy_nic.py:690`).

The red: the 96 cases below were run against the steward source at `964ac0a1e`, put first on `PYTHONPATH`, and all 96
failed: a leaf-level `--json` or `--format` was an unrecognised argument (exit 2). At `5668161ec0` all 96 pass; one
case is skipped by design (`T:754`, `glass export --format` names csv or markdown). Each case also pins its verb's
default text exactly against its JSON values.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| The shared rules | `S/cli.py:2110`, `:2115`, `:2123`, `:2151`, `:2183`, `:2190` | `T:47` (a failed command: empty stdout, the DutyFailed line; its text unchanged), `T:65` (a kill switch off: the FlagOff line), `T:82` (a bad flags tree: the FlagConfigError line in three spellings; its text unchanged), `T:98` (a failed `ledger-query --format json`: the DutyFailed line) | passed |
| `keys encrypt`, `decrypt`, `rotate`, `audit`, `revoke` | `S/cli.py:529`, `:535`, `:545`, `:574`, `:583`; `S/keys.py:1538`, `:1589`, `:1604`, `:1624` | `T:116`, `T:142` (no secret in the object), `T:160`, `T:185`, `T:206` (no scan named), `T:217` (findings on stdout, exit 1) | passed |
| `restore`, `revoke` | `S/cli.py:634`, `:656`; `S/restore.py:60`; `S/revoke.py:135` | `T:252` (a child writes to stderr), `T:267` (mismatch on stdout, exit 1), `T:278`, `T:298` (partial revoke, exit 1) | passed |
| `track assemble`, `guards catalog`, `lacking`, `source-ground`, `cutover flip` | `S/cli.py:1042`, `:1049`, `:1060`, `:1072`, `:703`; `S/track.py:312`; `S/guards.py:195`, `:216`, `:233`; `S/cutover.py:284` | `T:309`, `T:327`, `T:341`, `T:353`, `T:370` (ungrounded on stdout, exit 1), `T:384` | passed |
| `budget set`, `check` | `S/cli.py:1294`, `:1302`; `S/budget.py:304`, `:357` | `T:401`, `T:422` (not configured, exit 3) | passed |
| `deploy perimeter`, `static`, `nic up`, `down`, `validate`, `kubeconfig`, `outputs` | `S/cli.py:1162`, `:1194`, `:1214`; `S/deploy.py:641`, `:744`, `:1163`; `S/deploy_nic.py:689`, `:690` | `T:442`, `T:466` (the three files written), `T:511`, `T:563` (five actions; the redacted line only), `T:594` (a failed run: its object on stdout with nic's exit code; its text on stderr) | passed |
| `sync reconcile` | `S/cli.py:1338`; `S/sync.py:2107`, `:2108` | `T:650` (single), `T:670` (schedule), `T:693` (a failed run: its object on stdout, exit 1) | passed |
| `load inbound`, `outbound`, `passport mint`, `quarantine admit`, `shelf`, `glass export` | `S/cli.py:937`, `:954`, `:990`, `:1020` | `T:745` (the leaf spelling prints what the parent flag prints; glass export's `--format` skipped), `T:764` (`load inbound` and `outbound` failure objects on one stderr line), `T:875` (an admit crash is one DutyFailed line) | passed; 1 skipped by design |
| `estate refresh`, `reconcile`, `verify`, `realize` | `S/cli.py:1655`; `S/estate.py:754`–`:759` | `T:832` (each verb's record and its text, on stub deps), `T:850` (a failed verify on stdout with the failing exit), `T:860` (a refusal: one line on stderr, exit 3) | passed |
| `ci vars`, `pause`, `resume` | `S/cli.py:1456`; `S/ci.py:1412`, `:1422`, `:1429` | `U/test_ci_status.py:1572`, `U/test_ci_pause.py:530` (dry run: switch, surfaces, argv), `U/test_ci_pause.py:552` (`--yes`: what was applied) | passed |
| `pages deploy` | `S/cli.py:1483`; `S/pages_duty.py:552` | `U/test_pages_duty.py:737`, `:752`, `:776` (a failed watched run on stdout, exit 1) | passed |
| `preflight verify-deferred`, `receipt post` | `S/cli.py:1522`, `:1575`; `S/preflight_verify.py:285`, `:352` | `U/test_preflight_verify_deferred.py:274` (the listing and the child on stderr), `:303` (a red preflight on stdout, exit 1); `U/test_preflight_receipt.py:765` (three outcomes), `:795` (no record: the reason on stderr) | passed |
| `ledger-query` | `S/cli.py:775` | `U/test_sprint_ledger_query.py:838` (`--json` prints what `--format json` prints) | passed |
| Known gaps and the contract | `tests/scripts/fixtures/command_output/known-gaps.txt` (one row, `doctor flags kill-switch`); `C:61`–`C:69` and each of the 39 rows | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py tests/scripts/test_json_output_spellings.py`; steward's live half (contract and oracle-map tests) | 29 passed; passed |
| Steward's suites | — | `TMPDIR=~/.cache/pyforge-preflight-tmp pixi run --frozen -e pyforge-steward pyforge-steward-coverage-gate` (runs the unit and live halves first) | exit 0: 3171 passed, 4 skipped and 33 passed; live 2660 and 75 passed |
| Types | — | `pixi run --frozen -e pyforge-foundry-full mypy` | exit 0 |

Both spellings are held: each case above that takes `spelling` runs once with `--json` and once with `--format json`.
The live half first failed where the skill's citations into `cli.py`, `ci.py`, `estate.py`, `interfaces.py` and
`preflight_verify.py` had moved, and where the contract and oracle map did not yet name the new flags and test; the
skill is re-anchored in place at 0.1.9, its body states the JSON rule, and its CLI block lists `--json` on each
converted leaf.

## Review

Review 1, 2026-12-28, an independent session: PASS, no blocker or major finding. Without `--json` every converted
verb's text matched `964ac0a1e`; under JSON each success path printed one object, each child process was captured or
sat inside `stdout_to_stderr`, and no secret reached stdout; of 49 single-edit mutations of `S`, 46 were caught and
three were not: dropping `json_requested`'s `format == "json"` clause (`S/interfaces.py:61`), dropping `sync
reconcile`'s render (`S/sync.py:2107`) and dropping `keys audit`'s render when no scan is named (`S/keys.py:1491`).
Every finding is answered in this pull request (`4f7bfb3fab`), test first: 11 new cases failed against the source at
`bb914087e`, before the fix, and each of the three surviving mutations, and dropping `_json_in_tokens`, now turns a case
red (`T:98`, `T:693`, `T:206`, `T:82`).

| Finding | Severity | Answer |
| --- | --- | --- |
| A failed `deploy nic` or `sync reconcile` run, and a corridor verb's own failure object, went to stderr as an indented object over several lines, against the one-line rule | minor | Fixed: `deploy nic` and `sync reconcile` are verdicts, so `verdict_details` sends a failed run's object to stdout with its exit code (`S/deploy_nic.py:689`, `S/sync.py:2107`; `T:594`, `T:693`); a failure summary that is already an object is compacted to one stderr line (`_failure_line`, `S/cli.py:2115`; `T:764`); the contract (`C:61`–`C:69`) and the skill say so |
| A failed `sync reconcile` under JSON was untested | minor | Fixed: `T:693`, red first; dropping the sync render turns it red |
| The `load outbound` leaf spelling was untested | minor | Fixed: a `load outbound` row in the `_PARENT_AND_LEAF` table that `T:745` runs, and `T:764` covers its failure object |
| `json_requested`'s `format == "json"` clause was untested: every case that reached it also set `--json` | minor | Fixed: `T:98` fails `ledger-query --format json`, which sets only `format`; dropping the clause turns it red |
| `keys audit --json` with no scan flag was untested | nit | Fixed: `T:206`; dropping its render turns it red |
| A flags tree that cannot be read printed plain text under `--json` | nit | Fixed: `main` reads the raw argv (`_json_in_tokens`, `S/cli.py:2123`), as the error arrives before the parser runs, and prints the `FlagConfigError` object (`S/cli.py:2190`); `T:82` holds `--json`, `--format json` and `--format=json`, and the text unchanged |
| The contract said every leaf takes `--json`, but `keys exec` prints its child's output | nit | Fixed: the contract and the skill say every leaf but `keys exec`, whose output is its child's |
| `workspace archive`'s confirmation prompt is TTY-only and outside the 39 | info | Left as it is: the prompt never reaches a pipe, and the verb is not one of the 39 |

The steward coverage gate judges the modules a committed change touches; once `5668161ec0` was committed it judged
`S/track.py`, which the Story changed, at 73.9% under the 80% floor. `U/test_track_readers.py` covers its
malformed-file, state, journal and unwritable-output branches, and the gate exits 0.
