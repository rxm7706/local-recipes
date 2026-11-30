---
title: '156.5: the session hook covers Cursor''s before-tool events and fails closed on a payload it does not know'
type: 'feature'
created: '2026-11-29'
status: 'draft'
story: 156-5-the-session-hook-covers-cursor-s-before-tool-events-and-fails-closed-on-a-payload-it-does-not-know
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.cursor/hooks.json'
  - '.claude/hooks/pre-shell.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'tests/scripts/test_session_denial_forms.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/claude.toml'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/cursor.toml'
  - 'AGENTS.md'
  - 'src/shared/packages/pyforge-steward/tests/meta/'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-156-5-the-session-hook-covers-cursor-s-before-tool-events-and-fails-closed-on-a-payload-it-does-not-know.md'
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

**Problem:** Cursor's `preToolUse` covers `Write`, so an edit can be denied before it lands (gap analysis section 4); `.cursor/hooks.json`'s "no before-edit event" is stale. Cursor also auto-imports `.claude/settings.json` hooks with a Cursor-shaped payload (`Shell`, a lower-case event name), which the hook fails open on, so in Cursor it runs twice, once as a silent no-op. Rulings D8 and D21: staged, fail closed, Cursor first, live-verified once and recorded in readiness data; the corrections D28 put that record in marshal's dispatch profile for the harness.

**Approach:** Capture Cursor's `preToolUse` and imported-hook payload shapes from Cursor's documentation and one live session's hook input (logged to a scratch file by a throwaway probe, never committed), write them as test fixtures, then teach `detect()` both. In `main()`, a payload on a gated tool whose harness or event the hook does not recognise is denied with a message naming `.claude/hooks/pre-shell.py`; a non-gated tool is still allowed. Tests first; the live verification last: after marshal Story 135.1 has added the profile field, write `hook_live_verified` (the session's date) and `hook_live_verified_evidence` (the transcript or log path and the denied command) into the packaged Claude and Cursor profiles, each from an observed denial.

Ledger key: `156-5-the-session-hook-covers-cursor-s-before-tool-events-and-fails-closed-on-a-payload-it-does-not-know`. Type / Effort / Deps: feature / L / 155.2, 155.5, marshal 135.1 (the profile field; same PR, hand order). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-29 (Cursor's coverage, the fail-closed payload rule, the live-verification record); spec-pyforge-marshal:CAP-306 (the profile field), realized; no AD moves.

## Boundaries & Constraints

**Always:**
- Record a live verification only from a live denial, with the session's date and the evidence path.
- Keep one script for every harness.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never record a harness as verified from documentation alone.
- Never deny a non-gated tool for an unknown payload.
- Never land marshal's gate (Story 135.1) without Claude's and Cursor's records: if a live Cursor session cannot be run, stop and ask the operator.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `.cursor/hooks.json` registers `beforeShellExecution` and a post-edit `afterFileEdit` warn only, `detect()` (`pre-shell.py:90-113`) returns `unknown` for Cursor's shape of an imported Claude hook, and `main()` then allows the call
**When** `.cursor/hooks.json` registers `preToolUse` for `Write`, `StrReplace`, `Delete` and MCP in place of the `afterFileEdit` warn, `detect()` learns Cursor's `preToolUse` payload and its shape for imported Claude hooks, and an unrecognised payload on a gated tool is denied with a message naming the hook
**Then** the hook's tests deny a Cursor `preToolUse` Write, StrReplace or Delete on a governed path, a Cursor-shaped imported-hook payload on a gated tool and an unknown payload on a gated tool, each naming the hook, and allow the same tools on an ungoverned path
**And** one live Cursor session (headless `cursor-agent -p`, or the operator's IDE) is denied a governed write and a gated shell command, and only then are the date and the evidence written as `hook_live_verified` and `hook_live_verified_evidence` into marshal's packaged Cursor profile; Claude's are written the same way from a live denial in the implementing session; no other profile gains the field
**And** `AGENTS.md` § Session guardrails no longer says Cursor has no before-edit deny, and its counts match the roster

- **AC1 — Cursor's events and unknown payloads are denied.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py tests/scripts/test_session_denial_forms.py -q
  ```

- **AC2 — Cursor and Claude are recorded live.** Expected: exit 0.

  ```bash
  python3 -c "import tomllib,sys; d='src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/'; p=[tomllib.load(open(d+n+'.toml','rb')) for n in ('claude','cursor')]; sys.exit(0 if all(x.get('hook_live_verified') and x.get('hook_live_verified_evidence') for x in p) else 1)"
  ```

- **AC3 — Marshal's live-tree half holds the records.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC4 — The instruction surface still holds.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC5 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC6 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-29); spec-pyforge-marshal:CAP-306 (the field it writes); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-29 entry "the gates bind every machine and every PR, and the Cursor pilot runs under them".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 156, minted with this story.
- Ledger key: `156-5-the-session-hook-covers-cursor-s-before-tool-events-and-fails-closed-on-a-payload-it-does-not-know`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
