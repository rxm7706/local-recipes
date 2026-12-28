---
title: "Steward's thirty-nine commands take --format and --json"
ticket: 9
status: built
baseline_revision: "964ac0a1e"
---

# 22.9 result

UNIFY-CAP-5. `S` is `src/shared/packages/pyforge-steward/src/pyforge/steward/`; `U` is
`src/shared/packages/pyforge-steward/tests/unit/`; `T` is `U/test_cli_json_output.py`; `C` is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md`. Source commit `5668161ec0`;
the next commit, `e5fb3eb30`, re-anchors the `pyforge-steward` 0.1.9 skill in place, as 14 exports moved.

Each leaf takes steward's own `--json` (`_json_flag`, `S/cli.py:511`), and steward's `align_json_options` call
(`S/cli.py:494`) gives it `--format text|json`; the Story's description names the pair the other way round, and the end
state is the same two spellings. A leaf under a parent that already takes `--json` (`load`, `passport`, `glass`,
`quarantine`) declares it with the default `SUPPRESS`, so the parent spelling still reaches the verb (`S/cli.py:937`,
`:954`, `:990`, `:1020`). `ledger-query --format` keeps its own choices and takes `--json` as its `json` spelling
(`S/cli.py:775`); `glass export --format` names csv or markdown, so it gets no twin, and its JSON spelling is `--json`.

A verb prints, under JSON, one object of the data its text prints, through `render` or `json_result`
(`S/interfaces.py:77`). A failure is one line on stderr, `{"tool": "steward", "error": "DutyFailed", "message": …}`, and
a kill switch that is off is `"FlagOff"` (`S/cli.py:2110`, `:2145`, `:2176`). A verdict that fails (audit findings, a
restore-drill mismatch, a partial revoke, ungrounded text, a failed estate verify, a red preflight, a failed watched
pages run, a receipt not posted) prints its object on stdout with the failing exit code. What a child process prints
goes to stderr under JSON (`stdout_to_stderr`, `S/interfaces.py:92`), so stdout holds the object. A `deploy nic` object
carries only the redacted journal line, never the child's raw output, which can hold credentials
(`S/deploy_nic.py:689`).

The red: the 96 cases below were run against the steward source at `964ac0a1e`, put first on `PYTHONPATH`, and all 96
failed: a leaf-level `--json` or `--format` was an unrecognised argument (exit 2). At `5668161ec0` all 96 pass; one
case is skipped by design (`T:676`, `glass export --format` names csv or markdown). Each case also pins its verb's
default text exactly against its JSON values.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| The shared rules | `S/cli.py:2110`, `:2145`, `:2176` | `T:47` (a failed command: empty stdout, the DutyFailed line; its text unchanged), `T:65` (a kill switch off: the FlagOff line) | passed |
| `keys encrypt`, `decrypt`, `rotate`, `audit`, `revoke` | `S/cli.py:529`, `:535`, `:545`, `:574`, `:583`; `S/keys.py:1538`, `:1589`, `:1604`, `:1624` | `T:86`, `T:112` (no secret in the object), `T:130`, `T:155`, `T:175` (findings on stdout, exit 1) | passed |
| `restore`, `revoke` | `S/cli.py:634`, `:656`; `S/restore.py:60`; `S/revoke.py:135` | `T:210` (a child writes to stderr), `T:225` (mismatch on stdout, exit 1), `T:236`, `T:256` (partial revoke, exit 1) | passed |
| `track assemble`, `guards catalog`, `lacking`, `source-ground`, `cutover flip` | `S/cli.py:1042`, `:1049`, `:1060`, `:1072`, `:703`; `S/track.py:312`; `S/guards.py:195`, `:216`, `:233`; `S/cutover.py:284` | `T:267`, `T:285`, `T:299`, `T:311`, `T:328` (ungrounded on stdout, exit 1), `T:342` | passed |
| `budget set`, `check` | `S/cli.py:1294`, `:1302`; `S/budget.py:304`, `:357` | `T:359`, `T:380` (not configured, exit 3) | passed |
| `deploy perimeter`, `static`, `nic up`, `down`, `validate`, `kubeconfig`, `outputs` | `S/cli.py:1162`, `:1194`, `:1214`; `S/deploy.py:641`, `:744`, `:1163`; `S/deploy_nic.py:689` | `T:400`, `T:424` (the three files written), `T:469`, `T:521` (five actions; the redacted line only), `T:551` (a failed run: its object on stderr with nic's exit code) | passed |
| `sync reconcile` | `S/cli.py:1338`; `S/sync.py:2107` | `T:603` (single), `T:623` (schedule) | passed |
| `load inbound`, `outbound`, `passport mint`, `quarantine admit`, `shelf`, `glass export` | `S/cli.py:937`, `:954`, `:990`, `:1020` | `T:667` (the leaf spelling prints what the parent flag prints; glass export's `--format` skipped), `T:780` (an admit crash is one DutyFailed line) | passed; 1 skipped by design |
| `estate refresh`, `reconcile`, `verify`, `realize` | `S/cli.py:1655`; `S/estate.py:754`–`:759` | `T:737` (each verb's record and its text, on stub deps), `T:755` (a failed verify on stdout with the failing exit), `T:765` (a refusal: one line on stderr, exit 3) | passed |
| `ci vars`, `pause`, `resume` | `S/cli.py:1456`; `S/ci.py:1412`, `:1422`, `:1429` | `U/test_ci_status.py:1572`, `U/test_ci_pause.py:530` (dry run: switch, surfaces, argv), `U/test_ci_pause.py:552` (`--yes`: what was applied) | passed |
| `pages deploy` | `S/cli.py:1483`; `S/pages_duty.py:552` | `U/test_pages_duty.py:737`, `:752`, `:776` (a failed watched run on stdout, exit 1) | passed |
| `preflight verify-deferred`, `receipt post` | `S/cli.py:1522`, `:1575`; `S/preflight_verify.py:285`, `:352` | `U/test_preflight_verify_deferred.py:274` (the listing and the child on stderr), `:303` (a red preflight on stdout, exit 1); `U/test_preflight_receipt.py:765` (three outcomes), `:795` (no record: the reason on stderr) | passed |
| `ledger-query` | `S/cli.py:775` | `U/test_sprint_ledger_query.py:838` (`--json` prints what `--format json` prints) | passed |
| Known gaps and the contract | `tests/scripts/fixtures/command_output/known-gaps.txt` (one row, `doctor flags kill-switch`); `C:61`–`C:67` and each of the 39 rows | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py tests/scripts/test_json_output_spellings.py`; steward's live half (contract and oracle-map tests) | 29 passed; passed |
| Steward's suites | — | `TMPDIR=~/.cache/pyforge-preflight-tmp pixi run --frozen -e pyforge-steward pyforge-steward-coverage-gate` (runs the unit and live halves first) | exit 0: 3150 passed, 4 skipped and 33 passed; live 2660 and 75 passed |
| Types | — | `pixi run --frozen -e pyforge-foundry-full mypy` | exit 0 |

Both spellings are held: each case above that takes `spelling` runs once with `--json` and once with `--format json`.
The live half first failed where the skill's citations into `cli.py`, `ci.py`, `estate.py`, `interfaces.py` and
`preflight_verify.py` had moved, and where the contract and oracle map did not yet name the new flags and test; the
skill is re-anchored in place at 0.1.9, its body states the JSON rule, and its CLI block lists `--json` on each
converted leaf.
