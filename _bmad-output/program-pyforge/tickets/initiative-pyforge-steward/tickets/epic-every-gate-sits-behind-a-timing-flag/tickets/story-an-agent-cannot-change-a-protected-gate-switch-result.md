---
title: "an agent cannot change a protected gate switch"
ticket: 2
status: built
interactive: false
review: none
baseline_revision: "3f5a980efee089586830fcb40702e2c822c41fd7"
---

# 245.2 result

## Verification & AC Proof

The entry covers `STEWRD-CAP-222`. Runs below are of 2027-01-02 on branch `w4-245-2`. Independent review is a later session. Full `pr-preflight` was not run. The session hook, roster and registry marks were already on `origin/main` at `3f5a980ef` (PR #121). This Story adds the missing live tests and records the live hook check. STEWRD-CAP-222 stays unshipped.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-222 protected | `scripts/gate_flags.toml:9`; `scripts/gate_flags.toml:14`; `scripts/gate_flags.toml:19`; `scripts/gate_flags.toml:24`; `scripts/gate_flags.toml:29`; `scripts/gate_flags.toml:34`; `scripts/gate_flags.toml:39`; `scripts/gate_flags.toml:44`; `scripts/gate_flags.toml:49`; `scripts/gate_flags.toml:54`; `scripts/gate_flags.toml:59` | `src/shared/packages/pyforge-steward/tests/meta/test_remaining_gate_switches.py::test_each_named_protected_gate_is_marked` | exit 0 |
| STEWRD-CAP-222 refuse | `.agents/hooks/pre-shell.py:3714`; `docs/governance/guild-roster.json:635`; `tests/scripts/test_pre_shell_hook.py:4825` | `tests/scripts/test_pre_shell_hook.py::test_245_an_edit_that_flips_a_protected_gate_switch_is_denied`; `tests/scripts/test_pre_shell_hook.py::test_245_a_shell_write_to_a_protected_gate_file_is_denied` | exit 0 |
| STEWRD-CAP-222 operator | `docs/governance/guild-roster.json:643`; `tests/scripts/test_pre_shell_hook.py:5003` | `tests/scripts/test_pre_shell_hook.py::test_245_an_operator_change_to_a_protected_gate_switch_is_accepted`; `tests/scripts/test_pre_shell_hook.py::test_245_reads_of_the_gate_files_and_writes_on_a_scratch_clone_stay_allowed` | exit 0 |
| STEWRD-CAP-222 open | `tests/scripts/test_pre_shell_hook.py:4859` | `tests/scripts/test_pre_shell_hook.py::test_245_an_edit_that_flips_an_unprotected_gate_or_an_ordinary_flag_is_allowed`; `tests/scripts/test_pre_shell_hook.py::test_245_an_overlay_write_that_changes_an_unprotected_gate_key_is_allowed`; `tests/scripts/test_pre_shell_hook.py::test_245_changing_an_unprotected_registry_row_is_allowed` | exit 0 |
| STEWRD-CAP-222 hook | `.agents/hooks/pre-shell.py:3866`; `docs/governance/guild-roster.json:635` | live `python3 .agents/hooks/pre-shell.py` on this worktree: Cursor `beforeShellExecution` write of `src/platform/config/flags.json`; Claude `PreToolUse` Write of the same file | hook exit 0, `permission`/`permissionDecision` deny; live `pyforge.guild.gate.flag_gate` stayed `on` |
| STEWRD-CAP-222 flag states | `src/platform/config/flags.json:2163`; `src/shared/packages/pyforge-steward/tests/unit/test_gate_flags_flag.py:68` | `src/shared/packages/pyforge-steward/tests/unit/test_gate_flags_flag.py` | exit 0, on and off |

Red-then-green, Story 245.2:

- Protected-mark test: a scratch copy of the registry with `flag_gate_check` set to `protected = false` made `test_each_named_protected_gate_is_marked` raise `flag_gate_check: protected is False` (driver exit 1). The live registry run exited 0.
- Operator test: skipping the operator hand write left the switch `on` and the keep-write assertion failed (`assert 'on' == 'off'`, exit 1). Expecting the hook to deny the keep-write after the operator write also failed (exit 1). The live operator test exited 0.

Station gates, each read from its exit code:

- `pixi run --frozen -e pyforge-steward pyforge-steward-test` exit 0 (3369 passed, 4 skipped; 33 passed)
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` exit 0 (2740 passed, 4 skipped; 75 passed)
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` exit 0 (72 passed)
- `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_pre_shell_hook.py -q -k "test_245_"` exit 0 (21 passed)
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_gate_flags_flag.py -q` exit 0 (2 passed)

Ruling: the operator verification row had no dedicated live test, so this Story adds `test_245_an_operator_change_to_a_protected_gate_switch_is_accepted`. The operator writes the switch by hand; the hook then allows a rewrite that keeps that value and still refuses an agent undo. Cost if wrong: the row would rest only on the scratch-clone allow and the roster reason.

Ruling: independent review is a later session. This build started no reviewer. Cost if wrong: a defect in the two new tests would wait for that review.

`marshal context retrieve` returned `epic-context-fallback` with advisory `MRS-PLAN-001`. The Story ticket was read verbatim.
