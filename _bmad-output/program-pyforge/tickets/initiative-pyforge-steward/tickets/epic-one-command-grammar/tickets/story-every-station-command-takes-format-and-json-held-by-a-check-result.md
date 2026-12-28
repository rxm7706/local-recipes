---
title: "Every station command takes --format and --json, held by a check that starts from the commands that lack them"
ticket: 5
status: done
baseline_revision: "a817724bec4d5531c3915178aa7b0da1016d1182"
---

# 22.5 result

UNIFY-CAP-5. Minted 2026-12-28 on the operator's rulings of 2026-12-27 and 2026-12-28 (the steward Dream's entry of
2026-12-28). No command changes here: the check starts from today's trees, and each station's conversion Story removes
its own rows from the known gaps. `T` is `tests/scripts/test_station_command_trees.py`, run in `pyforge-guild` (the
`scripts-lib-test` lane); `G` is `tests/scripts/fixtures/command_output/known-gaps.txt`.

The red: both tests were written first and failed with `NameError: name 'output_findings' is not defined`.

Of the 184 leaves the walker finds, 105 take both flags, 7 are exempt and 72 are known gaps. Two of the gaps,
`steward ledger-query` and `steward glass export`, take `--format` but not `--json`. The exempt row for `marshal-mcp` in
`.cursor/plans/cli-mcp-cheat-sheet-overview.md` is not here: the walk reads each station's primary console script, so a
server script never appears, and an exemption for a command no station has would itself be a finding. That plan's row
for `steward deploy nic kubeconfig` is not here either: the command captures `nic`'s output and reports one summary
line, as its four siblings do, so it is a known gap.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| Today's trees pass | `T:215` (`OUTPUT_FLAGS`), `T:222` (`OUTPUT_EXEMPT`), `T:238` (`output_findings`); `G` | `T:300` over the eight stations' walked trees | passed |
| A leaf neither conforming, exempt nor listed fails | `T:238` | `T:306` (`demo bare`, and `demo half` with `--format` alone) | passed |
| A listed leaf that now conforms fails | `T:238` | `T:306` (`demo fixed`) | passed |
| An exempt entry with no reason fails | `T:222`, `T:238` | `T:306` (`demo login`, a blank reason) | passed |
| Stale and malformed entries fail too | `T:238` | `T:306`: an exemption on a leaf that takes both flags, an entry both exempt and listed, a name no station has, a group named as a leaf, a repeated row, rows out of order | passed |
| Suite | — | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py` | 8 passed; in `-e pyforge-ci` the module skips on its guard |

The walker records option names, not their choices, so the check holds that `--format` exists, not that it offers
`text` and `json`; a station's conversion Story proves its own choices. The check cannot tell a new row in `G` from an
old one, so a row added for a new command is the reviewer's to refuse; `G`'s header says so.

## Review

Review 1, 2026-12-28, an independent session: FAIL. The check met the Verify line, every cited line read as cited at
`aee0cfe81`, every mutation of `output_findings` failed the synthetic test, and `G` matched the walk exactly. The data
was wrong in two places.

| Finding | Severity | Answer |
| --- | --- | --- |
| The `steward deploy nic kubeconfig` exemption said it prints a kubeconfig; it captures `nic`'s output and reports one summary line, as its siblings do | medium | Fixed: it is a known gap in `G` |
| `marshal factory attach` execs `bmad-loop attach` on the terminal and `marshal factory dispatch-attach` execs `tail` on the session log: another program's output, not gaps | medium | Fixed: both are exempt at `T:222` with their reasons, and leave `G` |
| `marshal login`'s reason held only under `--pkce` | low | Fixed: the reason says it prints only the bearer file's path |
| A repeated row, or rows out of order, passed | low | Fixed: `T:238` names both; `T:306` holds it, red before the fix |
| "Only shrinks" is held in one direction only | low | Kept as the Verify line asks; `G`'s header and this result say a new row is the reviewer's to refuse |
| A group named as a gap or exemption read "no station has that command" | low | Fixed: it reads "it is a group, not a leaf" |
| The station-contracts hub says nothing of the two checks | low | Captured at the session's close (`scribe capture --hub station-contracts`) |
| The plan the result named was not given a path | info | Named above |
| Atlas's verb table records no options | info | Said beside `OUTPUT_EXEMPT` (`T:222`) |
| A one-character reason passes | info | Kept: the Verify line asks for a reason, and review reads it |
