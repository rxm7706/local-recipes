---
title: "Every station command takes --format and --json, held by a check that starts from the commands that lack them"
ticket: 5
status: in-review
baseline_revision: "a817724bec4d5531c3915178aa7b0da1016d1182"
---

# 22.5 result

UNIFY-CAP-5. Minted 2026-12-28 on the operator's rulings of 2026-12-27 and 2026-12-28 (the steward Dream's entry of
2026-12-28). No command changes here: the check starts from today's trees, and each station's conversion Story removes
its own rows from the known gaps. `T` is `tests/scripts/test_station_command_trees.py`, run in `pyforge-guild` (the
`scripts-lib-test` lane); `G` is `tests/scripts/fixtures/command_output/known-gaps.txt`.

The red: both tests were written first and failed with `NameError: name 'output_findings' is not defined`.

Of the 184 leaves the walker finds, 105 take both flags, 6 are exempt and 73 are known gaps. Two of the gaps,
`steward ledger-query` and `steward glass export`, take `--format` but not `--json`. The plan's exempt row for
`marshal-mcp` is not here: the walk reads each station's primary console script, so a server script never appears, and
an exemption for a command no station has would itself be a finding.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| Today's trees pass | `T:215` (`OUTPUT_FLAGS`), `T:221` (`OUTPUT_EXEMPT`), `T:236` (`output_findings`); `G` | `T:278` over the eight stations' walked trees | passed |
| A leaf neither conforming, exempt nor listed fails | `T:236` | `T:284` (`demo bare`, and `demo half` with `--format` alone) | passed |
| A listed leaf that now conforms fails, so the list only shrinks | `T:236` | `T:284` (`demo fixed`) | passed |
| An exempt entry with no reason fails | `T:221`, `T:236` | `T:284` (`demo login`, a blank reason) | passed |
| Stale entries fail too | `T:236` | `T:284`: an exemption on a leaf that takes both flags, an entry both exempt and listed, and an exempt or listed name no station has | passed |
| Suite | — | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py` | 8 passed |

The walker records option names, not their choices, so the check holds that `--format` exists, not that it offers
`text` and `json`; a station's conversion Story proves its own choices.
