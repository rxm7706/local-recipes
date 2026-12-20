---
title: '155.2: the preflight scratch lands on disk and the session hook fails closed on a bad interpreter'
type: bugfix
ticket: 2
created: '2026-11-29'
status: done
story: 155-2-the-preflight-scratch-lands-on-disk-and-the-session-hook-fails-closed-on-a-bad-interpreter
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'docs/governance/machine-readiness.yaml'
  - 'docs/governance/machine-readiness.schema.json'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/machine.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py'
  - '.claude/hooks/pre-shell.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_machine.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/'
  - 'docs/how-to/bootstrap-a-machine-with-steward.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-155-2-the-preflight-scratch-lands-on-disk-and-the-session-hook-fails-closed-on-a-bad-interpreter.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** One tmpfs `TMPDIR` was the root of the skip cascade of 2026-11-29: the first skip was herald's built-site lane failing with scratch on `/tmp`, and 60 of 72 pushes skipped after it (gap analysis sections 2 and 5, items 2 and 3). Nothing on the machine and no `steward init` row flags it. Separately, the hook's top-level `import tomllib` (`.claude/hooks/pre-shell.py:65`) runs before the `try` that maps a crash to exit 2 (`:2436-2444`), so an old `python3` stops every denial silently.

**Approach:** Rows: `tmpdir-on-disk` (desktop, configuration, required; reads the filesystem type of the directory `tempfile.gettempdir()` would use, through `/proc/self/mounts` or `os.statvfs` with a new probe kind if a `command` probe cannot read it; remedy `export TMPDIR=$HOME/.cache/pyforge-preflight-tmp`, who: agent) and `hook-python` (a `command` probe running `python3 -c "import tomllib"`; remedy names a Python 3.11 or newer on PATH, who: operator). `_mk_scratch_root`: when `TMPDIR` is unset or its mount is tmpfs, use `~/.cache/pyforge-preflight-tmp` (created), else keep `TMPDIR`. The hook: move the `tomllib` import (and any other non-trivial import) inside the guarded entry, or guard it, so a failed import exits 2 with one line naming the hook and the missing module. Tests first.

Ledger key: `155-2-the-preflight-scratch-lands-on-disk-and-the-session-hook-fails-closed-on-a-bad-interpreter`. Type / Effort / Deps: fix / M / —. Flag: none (`type: fix`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-183 (the two rows), STEWRD-CAP-159 (scratch on disk) and STEWRD-CAP-165 (the session hook fails closed on an import failure), each amended 2026-11-29; no AD moves.

## Boundaries & Constraints

**Always:**
- Keep `steward init` read-only: the rows probe, they never set `TMPDIR`.
- Keep the hook standard-library only and its matchers asserted against `session_denials`.
- Write each test first and record its failing exit code on the unchanged code.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never kill or clean another run's scratch.
- Never let a hook failure exit 0 or 1.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `_mk_scratch_root` (`preflight.py:890`) falls back to the system temp dir, which was tmpfs on 2026-11-29, and `pre-shell.py` imports `tomllib` at `:65`, outside the `try` at `:2438`, so an interpreter older than 3.11 exits 1, which Claude Code treats as non-blocking
**When** `docs/governance/machine-readiness.yaml` gains the rows `tmpdir-on-disk` and `hook-python` (a `command` probe, or a new probe kind for the tmpfs read), the scratch root defaults to `~/.cache/pyforge-preflight-tmp` when `TMPDIR` is unset or on tmpfs, and the hook exits 2 when an import fails
**Then** `steward init` on a tmpfs `TMPDIR` reports `tmpdir-on-disk` not ok with an agent remedy, and a unit test shows the hook exiting 2 when `tomllib` cannot be imported
**And** the scratch-root tests show tmpfs and unset `TMPDIR` choosing the on-disk default and an on-disk `TMPDIR` kept, and steward's suites and the hook's tests pass

- **AC1 — The rows are well formed.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward env PYTHONPATH=src/shared/packages/pyforge-steward/src:scripts pytest src/shared/packages/pyforge-steward/tests/unit/test_machine.py src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py -q
  ```

- **AC2 — The hook fails closed on an import failure.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs
  ```

- **AC2b (the denial forms, where CI runs them).** Expected: exit 0, and no `SKIPPED` line. The file skips whole under the stdlib-only `pyforge-ci` (its module-level `importorskip("yaml")`); CI's `scripts-lib-test` runs it in `pyforge-guild`.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_session_denial_forms.py -q -rs
  ```

- **AC3 — The rows are listed.** Expected: exit 0, listing tmpdir-on-disk and hook-python.

  ```bash
  pixi run -e pyforge-guild pyforge steward init --list
  ```

- **AC4 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC5 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

- **AC6 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

- **AC7 — The tmpfs and scratch-root cases are tested.** Expected: exit 0: with a faked mount table a tmpfs `TMPDIR` reports `tmpdir-on-disk` not ok with its agent remedy and an on-disk one ok; the scratch root picks `~/.cache/pyforge-preflight-tmp` for a tmpfs or unset `TMPDIR` and keeps an on-disk one.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit -q -k "tmpdir_on_disk or scratch_root"
  ```

- **AC8 — `steward init` names a tmpfs `TMPDIR` on a real machine (Linux, where `/dev/shm` is tmpfs).** Expected: exit 0 (the row reports a status other than ok).

  ```bash
  TMPDIR=/dev/shm pixi run --frozen -e pyforge-guild pyforge steward init --json --class configuration > /tmp/steward-init-tmpfs.json; python3 -c "import json,sys; c=[x for x in json.load(open('/tmp/steward-init-tmpfs.json'))['checks'] if x['id']=='tmpdir-on-disk']; sys.exit(0 if c and c[0]['status']!='ok' else 1)"
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-183, STEWRD-CAP-159 and STEWRD-CAP-165 (each amended 2026-11-29); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-29 entry "the gates bind every machine and every PR, and the Cursor pilot runs under them".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 155, minted with this story.
- Ledger key: `155-2-the-preflight-scratch-lands-on-disk-and-the-session-hook-fails-closed-on-a-bad-interpreter`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): AC2 split so `test_session_denial_forms.py` runs in `pyforge-guild`, where it does not skip; AC7 and AC8 added for the done-criterion "`steward init` on a tmpfs `TMPDIR` reports the row" and for the scratch-root default (D19).
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3). Red first, on the unchanged code: AC7 `-k "tmpdir_on_disk or scratch_root"` exit 1 (13 failed), the hook's new test exit 1 (the shadowed `tomllib` ended the hook with a traceback and exit 1, the non-blocking code this story closes), and `test_machine_readiness_data.py` exit 1 (5 failed). Green: AC1 exit 0 (225 passed), AC2 exit 0 (599 passed), AC2b exit 0 (17 passed, no `SKIPPED`), AC3 exit 0 (lists both rows), AC6 `lint-types` exit 0, AC7 exit 0 (15 passed), AC8 exit 0: with `TMPDIR=/dev/shm` the row reads `fail`, "the temporary directory /dev/shm is on tmpfs (/dev/shm), held in memory". Status `in-review` until the independent code review (Step 4).
  - `tmpdir-on-disk` is a new probe kind, as the Approach allows, because a `command` probe cannot read a mount type portably. It reads `TMPDIR`, then `TEMP`, then `TMP`, then `/tmp`, as `tempfile` does, and the longest matching mount point in `/proc/self/mounts`, with escaped spaces decoded. It is not applicable where there is no mount table. The scratch root uses the same reader (`machine.on_memory_filesystem`), so `steward init` and `pr-preflight` judge the same filesystem.
  - `hook-python` probes more than `import tomllib`: it also parses `.claude/hooks/pre-shell.py` with the `python3` on `PATH` (`ast.parse`). A syntax the interpreter cannot read would also end the hook before its guarded entry, so this catches the whole class the row names.
  - The hook guards every import, not only `tomllib`, and exits 2 with one line naming itself and the module. Only `from __future__` and `sys` stay outside the guard.
  - `contract.md` now lists `TMPDIR` as read (`test_public_contract.py` found the new read); the oracle map names `unit/test_preflight_scratch_root.py` under STEWRD-CAP-159; `docs/how-to/bootstrap-a-machine-with-steward.md` gains a tip for each row and is re-verified.
  - AC4 `pyforge-steward-test` exit 0. AC5 `pyforge-steward-live-test` exit 1, with three causes that later work in this PR closes:
    - The two chain findings named in Story 155.1's log.
    - `test_skf_steward_skill.py`: the compiled steward skill cites lines of `machine.py` that moved. It is re-anchored once, after the last steward story, as doctor's was in Story 77.2.
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.

## Criteria from v6 epics.md (Story 155.2)

As a developer on a second machine,
I want `steward init` to name a tmpfs temp dir and an interpreter the session hook cannot run on, and the preflight and the hook to fail safe on their own,
So that one machine setting never turns into 60 skipped pushes or 20 silent denials.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-183, STEWRD-CAP-159 and STEWRD-CAP-165 (each amended 2026-11-29); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `docs/governance/machine-readiness.yaml`, `docs/governance/machine-readiness.schema.json`, `src/shared/packages/pyforge-steward/src/pyforge/steward/machine.py`, `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py`, `.claude/hooks/pre-shell.py`, `tests/scripts/test_pre_shell_hook.py`, `src/shared/packages/pyforge-steward/tests/unit/test_machine.py`, `src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py`, `src/shared/packages/pyforge-steward/tests/unit/`, `docs/how-to/bootstrap-a-machine-with-steward.md`
**Spec:** `planning-artifacts/specs/spec-155-2-the-preflight-scratch-lands-on-disk-and-the-session-hook-fails-closed-on-a-bad-interpreter.md`
**Given** `_mk_scratch_root` (`preflight.py:890`) falls back to the system temp dir, which was tmpfs on 2026-11-29, and `pre-shell.py` imports `tomllib` at `:65`, outside the `try` at `:2438`, so an interpreter older than 3.11 exits 1, which Claude Code treats as non-blocking
**When** `docs/governance/machine-readiness.yaml` gains the rows `tmpdir-on-disk` and `hook-python` (a `command` probe, or a new probe kind for the tmpfs read), the scratch root defaults to `~/.cache/pyforge-preflight-tmp` when `TMPDIR` is unset or on tmpfs, and the hook exits 2 when an import fails
**Then** `steward init` on a tmpfs `TMPDIR` reports `tmpdir-on-disk` not ok with an agent remedy, and a unit test shows the hook exiting 2 when `tomllib` cannot be imported
**And** the scratch-root tests show tmpfs and unset `TMPDIR` choosing the on-disk default and an on-disk `TMPDIR` kept, and steward's suites and the hook's tests pass
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-CAP-165`. Restored on the evidence of `archive-v6/epics.md` line 11099, the archived Story 155.2's `**FR/AD:**` field: spec-pyforge-steward CAP-183, CAP-159 and CAP-165 (each amended 2026-11-29); no AD moves
