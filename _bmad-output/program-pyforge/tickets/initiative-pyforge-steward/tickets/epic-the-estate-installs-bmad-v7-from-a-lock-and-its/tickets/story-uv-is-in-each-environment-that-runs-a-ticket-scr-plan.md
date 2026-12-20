---
title: "164.16: `uv` is in each environment that runs a ticket script"
type: chore
ticket: 16
created: '2026-12-17'
status: done
story: 164-16-uv-is-in-each-environment-that-runs-a-ticket-script
spec: spec-pyforge-steward
difficulty: 'low'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["pixi.toml", "pixi.lock", "environment.yaml", ".github/workflows/pyforge-pip-install.yml", "src/shared/packages/pyforge-steward/tests/meta/test_ticket_script_environments_carry_uv.py", "docs/dreams/pyforge-steward.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
warnings: []
deferred:
  - summary: >-
      STEWRD-CAP-151's text still carries the two clauses tagged `(unbuilt; Story 164.16)` now that the Story is built.
    evidence: |-
      2026-12-17. Found by the one full review of Story 164.16 (operator ruling (bx)), on the lane at `14f4f44999`.
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md:284` holds the
      sentence and the success clause the memlog decision of 2026-12-12 added, each still tagged unbuilt. The text is
      not hand-edited; no detector flags the tag. Closes when a re-derive through `bmad-spec` drops the two tags.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md:284
    severity: low
  - summary: >-
      The guard's `ENVIRONMENTS` is a hand list, so a fifth environment that comes to run the ticket script through
      `uv` without declaring it is not caught.
    evidence: |-
      2026-12-17. Found by the one full review of Story 164.16: a mutant that drops marshal from the list and its
      declaration from `pixi.toml` survives. The Story's Then asks only for the listed environments. Closes when the
      guard derives the list from the callers of `pyforge.core.ticket_tree`'s script-running calls, shown red on a
      planted caller in an environment with no `uv`.
    location: src/shared/packages/pyforge-steward/tests/meta/test_ticket_script_environments_carry_uv.py:34
    severity: low
  - summary: >-
      The re-solved lock was written by pixi 0.87.0 while CI pins 0.85.0, so it carries `__unix=0=0` and 15 purl
      `source=` flips that a 0.85.0 lock would not.
    evidence: |-
      2026-12-17. Found by the one full review of Story 164.16, on `pixi.lock` at `14f4f44999`: no locked version
      moves and no CI job runs `pixi lock --check` or `--locked` (every job installs `--frozen`). Closes when the
      pull request's CI installs each changed environment green on 0.85.0, or when the estate's pixi floor moves to
      the version that writes the lock.
    location: pixi.lock:5
    severity: low
---

## Intent

`pyforge.core.ticket_tree` runs v7's `_bmad/method/scripts/tickets.py` as `uv run <script>`. CI runners carry only an
environment's own tools, so every environment that runs the script needs `uv` of its own. PR #2553 (wave 2) merged under
ruling (ck), 'Merge now, 164.16 next (Recommended)', with four jobs red for that one cause: `pip-install`, `core-live-test`,
`testing-kit-live-test` and `marshal-live-test`, each with `executable not found: 'uv'`.

### Measured at build (2026-12-17, on `c28d62d156`)

Callers of the script-running calls (`status`, `next_tickets`, `find`, `trace`, `mark`, `program_status`,
`install_tickets_script`), by environment:

| Environment | Who runs the script through `uv` | `uv` before |
|---|---|---|
| `pyforge-core` | live half: `tests/unit/test_ticket_tree_reads_the_tracked_store.py` | no |
| `pyforge-testing-kit` | live half: `tests/unit/test_ticket_store_runs_the_script.py` | no |
| `pyforge-marshal` | code: `dispatch land` marks a plan through `ticket_tree.mark` | no |
| `pyforge-steward` | code: `upgrade.py`'s landed-tree proof calls `ticket_tree.program_status` and `ticket_tree.status` | no |
| `pyforge-doctor` | none: `sources/ticket_trace.py` runs the script with its own interpreter (PyYAML declared) | no, not needed |
| `pyforge-guild`, `pyforge-herald`, `cfe`, `site`, `pyforge-ci`, `pyforge-foundry-full` | `scripts/bmad_drift_check.py` and others | yes, already |

CI's `pip-install` job runs core's `tests/unit` in a pip venv, which holds the same live-tree module.

## Boundaries & Constraints

- Built alone on `bmad-v7-uv-in-ticket-envs-2026-12-17`, cut from `c28d62d156`; its PR goes into
  `bmad-v7-execution-2026-12-11`.
- No `postgresql` or `libpq` pin moves (fnd:CUTOVR-CAP-12). No other locked version moves.
- `uv` is declared at the floor the estate's other declarations carry, `>=0.13.9`, in each feature, not in `host-tools`: that
  feature also composes atlas, mason, scribe and warden, which do not run the script.

## Acceptance Criteria

- **Given** the four environments above lock no `uv`, **when** each of their features declares `uv` and the lock is re-solved,
  **then** `.pixi/envs/<env>/bin/uv` exists for each after `pixi install --frozen`, and `pixi lock --check` exits 0.
- **Given** `PATH` reduced to the environment's own `bin` and the system directories, **when** `pyforge-core-live-test` and
  `pyforge-testing-kit-live-test` run, **then** no case fails with `executable not found: 'uv'`.
- **Given** one of the four environments loses `uv` (its declaration or its linux-64 lock record), **then**
  `test_ticket_script_environments_carry_uv.py` fails.
- **Given** the `pip-install` job, **then** its core venv carries `uv` and its core test step finds it first on `PATH`.
- `environment.yaml` is regenerated in the same change.
- By ruling (p), the Story is done when both halves of steward's suite pass in `pyforge-steward`.

## Verification

Logs under `~/.cache/pyforge-wave2-work/s164-16/`.

- `pixi lock` exit 0 (`lock.log`); the lock diff adds `uv` 0.13.10 (linux-64, win-64) and 0.13.9 (osx-arm64) to the four
  environments; its other lines are purl-mapping metadata (`hash-mapping` and `compressed-mapping`) and `__unix=0=0`, no
  version.
- `pixi install --frozen -e <env>` exit 0 and `bin/uv` present for all four (`install-*.log`); `pixi lock --check` exit 0.
- Reduced `PATH` (`env -i HOME=$HOME PATH=/usr/bin:/bin pixi run --frozen -e ...`; no `uv` in `/usr/bin` or `/bin`):
  `pyforge-core-live-test` 2276 passed (`green-live-core.log`); `pyforge-testing-kit-live-test` 58 passed
  (`green-live-testing-kit.log`). Red: the core module with the environment's python but without its `bin` on `PATH`,
  27 failed, 54 `executable not found: 'uv'` lines (`red-core-no-env-bin.log`).
- The guard: 8 failed on the tree before the change (`red-guard.log`); 1 failed with the marshal declaration planted away
  (`red-planted-marshal.log`); 8 passed after (`green-guard.log`).
- `environment.yaml`: `pixi project export conda-environment -e build` gives the tracked file byte for byte; the `build`
  environment already carried `uv`, so the file does not change.
- Not verified locally: the `pip-install` job. The session hook refuses the package-install command it runs
  (`adhoc-package-install`), so CI proves it.

## Result

Built by the lead session. Its review is a separate session's.

### Reviews and `done`, 2026-12-17 (the lead session)

- One full review, by a separate session (operator ruling (bx)): PASS, no send-back, three low deferrals (above;
  `DW-steward-164-16`, `-2`, `-3`). As the reviewer measured: the guard 8 passed; core's tracked-store module 28 passed
  with the environment's `bin` on `PATH` and 27 failed with 54 `executable not found: 'uv'` lines without it; the kit's
  module 18 passed and 18 failed; marshal's two landing modules 5 passed and 3 failed; 16 mutants, 11 killed, 5 survived
  (none changes a Then on the real tree); both cross-station ratchets 0 failures.
- Full local `pr-preflight`: exit 0 on `14f4f44999` (run 2) and on `24552af4b7` (run 3, after the review's fixes). Run 1
  was red only in scribe's live half, whose local PostgreSQL was down after the restart.
- Merged into the execution branch as PR #2555 (`e2a7e8870a`) once CI was green, `pip-install`, `core-live-test`,
  `testing-kit-live-test` and `marshal-live-test` among it.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): `pyforge-steward` joins the list; the `pip-install` job gets its own `uv` rather than
  deselecting the live-tree module; the guard is a steward live-tree meta-test. The close renders STEWRD-CAP-151's two
  `(unbuilt; Story 164.16)` tags as built.
- Open: `DW-steward-164-16-2` (low). `DW-steward-164-16` is resolved by this close's render and `DW-steward-164-16-3`
  by PR #2555's CI, which installed the four environments green on pixi 0.85.0.

## Covers (v7 ids)

Named 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-CAP-189`, and the plan names them here so the ticket trace finds them. The entry's `covers` carries it since the conversion.
