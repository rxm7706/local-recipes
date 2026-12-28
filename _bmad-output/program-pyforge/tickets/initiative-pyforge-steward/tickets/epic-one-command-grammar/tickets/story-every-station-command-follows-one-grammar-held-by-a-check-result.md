---
title: "Every station command follows one grammar, held by a check"
ticket: 4
status: done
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
| At most three levels below the station | `T:72` (`GRAMMAR_MAX_DEPTH`), `T:87` in `T:76` (`grammar_findings`) | `T:107` (a fourth level is named) | passed |
| Kebab-case names | `T:73` (`_KEBAB`), `T:91` (a full match) | `T:107` (`rotate_all`, `Status`, `3d`, `rotate--all`, `rotate-` and a trailing newline are named) | passed |
| A help line on every command | `T:93` | `T:107` (an empty and a blank help line are named) | passed |
| Today's trees follow it | — | `T:98` over the eight stations' walked trees | passed: 227 commands (75 at one level, 145 at two, 7 at three), no finding |
| Suite | — | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py` | 8 passed with Story 22.5's two; in `-e pyforge-ci` the module skips on its guard (`T:23`) |

The seven commands at the third level are `marshal factory challenge resolve`, `steward preflight receipt post` and the
five `steward deploy nic` commands (`validate`, `up`, `kubeconfig`, `outputs`, `down`): a noun with its own noun. The
Story allows them; the Dream's entry says two shapes, and this Story's limit of three is the one the check holds.

## Review

Review 1, 2026-12-28, an independent session: FAIL. Every cited line read as cited at `787b17a85`, the live count
reproduced, the six mutations of each rule failed a test, and the regex accepted and rejected the names it should, with
one exception. The live tests failed in a lane that runs them.

| Finding | Severity | Answer |
| --- | --- | --- |
| `pyforge-doctor-scripts-test` runs all of `tests/scripts` in `pyforge-ci`, which carries no station, so the live walks failed there (the Detectors job and a full preflight run it) | high | Fixed: the module skips on `pytest.importorskip("pyforge.steward")` (`T:23`), as every guild-only module there does; in `-e pyforge-ci` 4 failed before, 1 skipped after; `tests/scripts/test_pyforge_ci_is_stdlib_only.py` passes |
| The regex accepted a name ending in a newline | low | Fixed: `T:91` matches the whole name; the newline case in `T:107` failed before |
| A leading digit, a double or trailing hyphen and a blank help line survived as mutations | low | Fixed: `T:107` names each |
| The seven commands at three levels went unnamed, against the Dream's two shapes | low | Named above |
| Aliases, suppressed and hidden commands, and the root, go unjudged without a word | low | `T:76`'s docstring says so |
| The capabilities page and the module docstring named only the parity matrix | low | Both now name the grammar check and the output check |
| The epic reads `status: done` while its Stories are open | info | Outside this Story; it predates the mint |
