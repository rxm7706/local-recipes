---
title: '69.1: The switch script runs where it is documented to run'
type: bugfix
ticket: 1
created: '2026-09-28'
status: done
baseline_revision: '7b9b194f93a0cfb905998c960c57518cfc3b4e64'
followup_review_recommended: false
review_loop_iteration: 0
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - docs/dreams/pyforge-marshal.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

The script's shebang is `#!/usr/bin/env python3`, which on this machine is the system Python 3.12.3. There `--current` crashes with a chained traceback:
- The fallback puts `src/shared/packages/pyforge-marshal/src` on `sys.path` (`:54-60`) and imports again (`:61`). `scope.py:60` reads `except OSError, UnicodeDecodeError:` — the parenthesis-less form valid only from Python 3.14, written by `ruff format` under the package's py314 target in `6352cc067e` (2026-09-20) — so the import raises `SyntaxError: multiple exception types must be parenthesized`.

`--list` crashes the same way once a marker exists (`:207`). The switch (`cmd_switch`) and `--clear` never load the primitive and still run.

**Approach:**
- `_load_verify_scope` reports a load failure instead of raising it: an `ImportError` or `SyntaxError` from both the installed import and the source-tree fallback is caught and returned as "not loadable" (the fallback order, and the Story 20.7 fixture fallback to the checkout the script sits in, are unchanged).
- `main()`, after parsing arguments and before any output, checks that the primitive loads for `--current` and `--list`. `<slug>` and `--clear` skip the check.
- When it does not load and the guard variable (for example `PYFORGE_BMAD_SWITCH_REEXEC`) is unset, the script re-executes itself exactly once: `pixi run --manifest-path <repo>/pixi.toml --frozen -e pyforge-guild python <this script> <original argv>`, with the guard set in the child's environment, and exits with the child's exit code. The child's stdout and stderr reach the caller unchanged.
- The module docstring's Usage names the requirement and the re-execution.

Ledger key: `69-1-the-switch-script-runs-where-it-is-documented-to-run`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: fix / S / —.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-278 (FR-224).

## Acceptance Criteria

- Given the script loaded with `SourceFileLoader` and `_load_verify_scope`'s imports forced to fail, a fake `pixi` on `PATH` that records its argv and exits 0, and the guard unset When `main()` runs with `--current` Then the fake `pixi` is called once with `run --manifest-path <repo>/pixi.toml --frozen -e pyforge-guild python <script path> --current`, the child environment carries the guard, nothing was printed before the call, and `main()` returns the fake's exit code
- Given the same setup with the fake exiting 2 When `main()` runs with `--list` Then it returns 2 and the project table is not printed by the parent
- Given the imports forced to fail and the guard already set When `main()` runs with `--current` Then it returns 8 without calling `pixi`
- Given the imports forced to fail When `main()` runs with `<slug>` or `--clear` against a fixture tree Then `pixi` is never called and the verb behaves as today
- Given the primitive loads When `--current` runs Then no re-execution happens and the Story 20.7 behaviour is unchanged (`tests/scripts/test_bmad_switch_hard_fail.py` passes unchanged)
- Given the load-check removed from `main()` When the forced-failure `--current` case runs Then it raises instead of re-executing and the test fails (mutation)

## Boundaries & Constraints

**Always:** Implement only the Surface named in `tickets.toml` Story 69.1. Keep `pyforge.marshal.scope` the sole implementation of the scope check (MARSHL-CAP-76): the re-executed run calls the same `verify_scope`. Check the primitive before any output. Re-execute at most once.

**Never:**
- Do not rewrite `scope.py` into a Python 3.12-parseable form, or copy its check into the script.
- Do not change `cmd_switch`, `cmd_clear`, `repoint_links`, `ensure_tier3_backlink` or the marker-last ordering.
- Do not re-execute on any failure other than the primitive failing to load (a scope drift is exit 2, as today).
- Do not hand-edit `sprint-status-ledger.yaml` or the initiative ticket.


## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Guild env | primitive loads | runs as today | as today (drift → exit 2) |
| system Python 3.12, `pixi` present | `--current` or `--list` | one re-execution under `-e pyforge-guild`; child's exit code | none |
| no `pixi` | `--current` or `--list` | exit 8, one stderr line naming the command | no traceback |
| re-executed run still fails | guard set | exit 8, one stderr line | never a second re-execution |
| switch or clear | `<slug>` / `--clear` under 3.12 | unchanged; no re-execution | as today |
| scope drift under the Guild env | desynced triangle | exit 2 naming the drift, as today | no re-execution |

</intent-contract>

## Source


## Binding

Parent Spec capability: `spec-pyforge-marshal` MARSHL-CAP-278 (FR-224). Ledger key:
`69-1-the-switch-script-runs-where-it-is-documented-to-run`. Ledger status at mint: `backlog`.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).

**Manual checks:**
- `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` — expected: pass (`tests/scripts/test_bmad_switch_hard_fail.py` unchanged).

## Review Triage Log

### 2026-10-08 — Review pass
- verdicts: 2 findings — high 0, medium 0, low 1, false 1, maybe-false 0
- findings:
  - `[low]` `[reject]` Unused test helpers and import in new test module — removed during review; not worth a separate patch cycle.
  - `[false]` `[reject]` Re-exec does not inherit stdout/stderr from child — `subprocess.run` is called without capture_output, so streams pass through unchanged.

## Auto Run Result

Status: done

Switch and clear are unchanged.

Files changed:
- `tests/scripts/test_bmad_switch_reexec.py` — Story 69.1 acceptance tests including mutation guard

Review: 0 patches applied; 2 findings rejected (see triage log).

Follow-up review recommended: false (0 patched high/medium).

Verification:
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — 11967 passed, 6 skipped
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — 130 passed, 3 skipped
- `pixi run --frozen -e pyforge-ci pytest tests/scripts/test_bmad_switch_reexec.py tests/scripts/test_bmad_switch_hard_fail.py` — 10 passed
- `python scripts/spec_surface_reconcile.py` — OK


## Criteria (Story 69.1)


**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-278 (FR-224); AD-8 • MARSHL-CAP-75..77 (Stories 20.6 / 20.7), MARSHL-CAP-201
**Surface:**
- Tests: `src/shared/packages/pyforge-marshal/tests/unit/test_bmad_switch_interpreter.py` (new; loads the script with
  `SourceFileLoader` as `tests/scripts/test_bmad_switch_hard_fail.py` does, forces the import to fail, and runs `main()` with a
  recording fake `pixi` on `PATH`).


## Covers

The entry covers `MARSHL-CAP-76`, `MARSHL-CAP-77` and `MARSHL-REQ-224` (FR-224).
