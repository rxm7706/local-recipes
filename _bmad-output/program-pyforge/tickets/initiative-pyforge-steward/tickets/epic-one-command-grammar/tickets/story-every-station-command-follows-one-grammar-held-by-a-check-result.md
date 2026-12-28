---
title: "Every station command follows one grammar, held by a check"
ticket: 4
status: in-review
baseline_revision: "ecb02809f17de64c21b8d74a1b4d145b9d44e137"
---

# 22.4 result

UNIFY-CAP-5. Minted 2026-12-28 on the operator's rulings of 2026-12-27 and 2026-12-28 (the steward Dream's entry of
2026-12-28). It codifies what the commands already follow; no command is renamed. `T` is
`tests/scripts/test_station_command_trees.py`, run in `pyforge-guild` (the `scripts-lib-test` lane), on the trees
Story 22.3 walks.

The red: with `grammar_findings` a stub returning nothing, the fixture case failed (1 failed, 1 passed).

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| At most three levels below the station | `T:67` (`GRAMMAR_MAX_DEPTH`), `T:71` (`grammar_findings`) | `T:98` (a fourth level is named) | passed |
| Kebab-case names | `T:71` | `T:98` (`rotate_all` and `Status` are named) | passed |
| A help line on every command | `T:71` | `T:98` (an empty help line is named) | passed |
| Today's trees follow it | — | `T:89` over the eight stations' walked trees | passed: 227 commands (75 at one level, 145 at two, 7 at three), no finding |
| Suite | — | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py` | 5 passed |
