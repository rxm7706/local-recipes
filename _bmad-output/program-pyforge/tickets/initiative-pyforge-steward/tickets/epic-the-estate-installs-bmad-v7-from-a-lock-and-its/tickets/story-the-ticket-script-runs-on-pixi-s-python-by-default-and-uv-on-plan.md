---
title: "the ticket script runs on pixi's Python by default, and `uv` on request"
type: chore
ticket: 17
created: '2026-12-21'
status: done
story: 164-17-the-ticket-script-runs-on-pixi-s-python-by-default-and-uv-on-request
spec: spec-pyforge-steward
difficulty: 'low'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-core/contract.md", "src/shared/packages/pyforge-core/tests/unit/test_ticket_tree.py", "src/shared/packages/pyforge-marshal/tests/unit/test_drain_reads_the_ticket_tree.py", "src/shared/packages/pyforge-marshal/tests/unit/test_mint_story.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed_v7_tree.py", "src/shared/packages/pyforge-steward/tests/meta/test_ticket_script_environments_carry_uv.py", "pixi.toml", "pixi.lock", "environment.yaml", ".github/workflows/pyforge-pip-install.yml", "docs/dreams/pyforge-steward.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
warnings: []
deferred:
  - summary: >-
      The guard that finds the environments running the ticket script misses a caller that imports `ticket_tree` under
      another name.
    evidence: |-
      2026-12-21. Found by the review of Story 164.17 and measured again at its close: `_refers_to_a_verb` answers
      `False` for `import pyforge.core.ticket_tree as tt` and for `from pyforge.core import ticket_tree as tt`, each
      followed by `tt.status()`, and `True` for the plain name. No station source imports it under another name today.
      Closes when the guard follows an import's own name, as doctor's `test_source_independence.py` does, shown red on
      a planted aliased caller.
    location: src/shared/packages/pyforge-steward/tests/meta/test_ticket_script_environments_carry_uv.py:53
    severity: low
  - summary: >-
      On the default runner, an environment without PyYAML gets the script's bare `ModuleNotFoundError`, with no word of
      the `uv` runner.
    evidence: |-
      2026-12-21. Found by the review of Story 164.17. `_run` raises `TicketTreeError` with the script's own stderr, and
      nothing names PyYAML's place in the environment or `PYFORGE_TICKETS_RUNNER=uv`, the way out. Closes when that
      error names both, shown red on a runner whose script cannot import `yaml`.
    location: src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:398
    severity: low
---

<intent-contract>

## Intent

**Problem:** `pyforge.core.ticket_tree` runs `_bmad/method/scripts/tickets.py` only as `uv run <script>`. `uv run` reads the script's inline header and fetches PyYAML from PyPI into its own cache, outside `pixi.lock`, while the operator's packages come from conda-forge through pixi. Story 164.16's guard also holds a hand list of four environments, so a fifth caller without the tools is not caught (`DW-steward-164-16-2`).

**Approach:** The operator's rulings of 2026-12-21 (docs/dreams/pyforge-steward.md, the entry of that day): pixi is the default and `uv` stays the BMAD-native way. The reader runs the script with `sys.executable` unless `PYFORGE_TICKETS_RUNNER` is `uv`; any other value is refused before a process starts. Each environment that runs the script declares `pyyaml` beside `uv`. The guard finds those environments from the station packages that refer to a script-running verb.

## Boundaries & Constraints

- The leaf gains no third-party import (CORE-CAP-1): PyYAML is the environment's, not `pyforge-core`'s.
- What the script judges stays the script's; only the argv head changes.
- No `postgresql` or `libpq` pin moves (fnd:CAP-12).
- `uv` stays declared in the four environments, so the switch always works.

## Acceptance Criteria

1. The reader shall run the ticket script with the running interpreter when `PYFORGE_TICKETS_RUNNER` is unset, empty or `python`.
2. The reader shall run the ticket script as `uv run <script>` when `PYFORGE_TICKETS_RUNNER` is `uv`.
3. IF `PYFORGE_TICKETS_RUNNER` holds any other value, THEN the reader shall raise `TicketTreeError` naming both values before any process starts.
4. The guard shall derive its environments from the station packages that refer to a script-running verb of `ticket_tree`.
5. IF a planted caller sits in an environment that declares neither `pyyaml` nor `uv`, THEN the guard shall report both.
6. Each environment the guard finds shall declare `pyyaml` and `uv`, and lock one of each on linux-64.

</intent-contract>

## Verification

- `pyforge-core/tests/unit/test_ticket_tree.py`: red with `ticket_tree.py` reverted (11 failed, 48 passed, 2026-12-21), green with the change (59 passed).
- `pyforge-core/tests/unit/test_ticket_tree_reads_the_tracked_store.py` on the default runner, the real script on the tracked store: 37 passed.
- The guard, `test_ticket_script_environments_carry_uv.py`: the planted-caller cases pass; with marshal's `uv` declaration removed it is red ("pyforge-marshal: runs the ticket tree's script but none of its features declares uv"), the mutant `DW-steward-164-16-2` names.
- Marshal's `test_drain_reads_the_ticket_tree.py`, `test_mint_story.py`, `test_dispatch_project_root.py`: 77 passed. Steward's `test_upgrade_prove_landed_v7_tree.py`: 7 passed.
- `pyforge-core/tests/meta/test_public_contract.py` held the contract to the new names: red until `contract.md` listed `RUNNER_ENV`, `runner_argv` and `PYFORGE_TICKETS_RUNNER`, then green. The whole core suite: 2945 passed, 2 failed; one of the two is this contract case, fixed since, and the other, `test_hooks.py::test_load_entry_points_registers_the_installed_dummy`, fails on `main` too in a scratch Python with no installed package.
- CI's `pip-install` job (a venv, not pixi) went red on the default runner, `ModuleNotFoundError: No module named 'yaml'`; reproduced in a scratch venv (red), green once PyYAML is installed, so the job's core venv installs `pyyaml` beside `uv`.
- Owed on the operator's machine (pixi): `pixi lock`, `environment.yaml` regenerated, the guard's `pyyaml` lock case green (red today: `pyforge-core` and `pyforge-testing-kit` lock no PyYAML), both halves of steward's suite in `pyforge-steward`, and `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight`.

These runs used a scratch Python 3.14 with the station sources on `sys.path`, not the pixi environments; the pixi runs above are the merge bar.

## Result

Landed on `main` as PR #4 (merge commit `0a09172eb0`, 2026-12-21). The reader, the guard and their tests are `572d5aaaee`;
the re-solved lock, in which `pyforge-core` and `pyforge-testing-kit` lock PyYAML, is `727697022e`.

- The runs the Verification section owed: a full `pr-preflight` on the operator's machine at `422e11882b`, the pull
  request's head, exited 0 over 53 lanes, both halves of steward's suite among them (3084 passed and 3 skipped, then 33
  passed; 2600 passed, then 75 passed). Its receipt is the `pyforge/preflight-full` status on that commit.
  Two earlier runs that day were red.
- The pull request's CI: 52 checks passed, 11 skipped, none failed.
- The review was a separate session's. It reported no blocker and the two low findings under `deferred` above. The
  repository holds no review record of its own; this line is the lead's report of it.
- `DW-steward-164-16-2` is closed by this Story: the guard finds its environments from the code.

## Covers (v7 ids)

The entry covers `STEWRD-CAP-151` (a station's own environment carries what its code wields), and the plan names it here so the ticket trace finds it.
