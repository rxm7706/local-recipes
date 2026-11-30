---
title: '155.2: the preflight scratch lands on disk and the session hook fails closed on a bad interpreter'
type: 'fix'
created: '2026-11-29'
status: 'ready-for-dev'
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
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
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

- spec-pyforge-steward CAP-183 (the two rows), CAP-159 (scratch on disk) and CAP-165 (the session hook fails closed on an import failure), each amended 2026-11-29; no AD moves.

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

- Capabilities: spec-pyforge-steward CAP-183, CAP-159 and CAP-165 (each amended 2026-11-29); no AD moves.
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
