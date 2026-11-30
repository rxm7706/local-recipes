---
title: '135.1: an unattended dispatch runs only on a harness whose deny hook is live-verified'
type: 'feature'
created: '2026-11-29'
status: 'ready-for-dev'
story: 135-1-an-unattended-dispatch-runs-only-on-a-harness-whose-deny-hook-is-live-verified
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadbuild.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/harness_profile.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/'
  - 'src/shared/packages/pyforge-marshal/tests/meta/'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/contract.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-135-1-an-unattended-dispatch-runs-only-on-a-harness-whose-deny-hook-is-live-verified.md'
context:
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/SPEC.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Ruling D9: only after the hook is live-verified. Marshal refuses `--harness X` until X's hook is recorded as live-verified in readiness data; Cursor stays allowed; Codex gets a profile once its hook lands (gap analysis section 1; section 4's table: dispatch profile vs live-verified).

**Approach:** Add `hook_live_verified` (an ISO date) and `hook_live_verified_evidence` (a string) to `HarnessProfile` (`core/harness_profile.py`), parsed by `load_profiles`; an overlay value that sets the field where the packaged profile has none is a load error, and an overlay may clear it (AD-27). In the walk, filter the preference before the binary check; each filtered harness emits a finding (a new `MRS-DISP-0xx` code registered in `core/findings.py`) and an empty result is the existing `MRS-DISP-003` refusal. The same filter in the planning copy. Fixture rosters in the unit tests first.

Ledger key: `135-1-an-unattended-dispatch-runs-only-on-a-harness-whose-deny-hook-is-live-verified`. Type / Effort / Deps: feature / M / — (steward Story 156.5 then writes the Claude and Cursor records; same PR, hand order). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-marshal CAP-306, minted 2026-11-29 (revised the same day: the record is a profile field); CAP-165 and CAP-246, realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Fail closed on a malformed record.
- Keep the binary and authcheck walk unchanged after the filter.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never gate an interactive session.
- Never write `hook_live_verified` into a packaged profile in this Story: the live-verification step (steward Story 156.5) writes it.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** every station's `harness_preference` is `["cursor"]`, marshal holds profiles for Claude, Cursor, Copilot, Gemini and Devin, and on four of the six first-class harnesses the hook fails open or is not registered
**When** each dispatch profile may carry `hook_live_verified` (a date) and `hook_live_verified_evidence`, a repo overlay may clear them but never set them, and the harness walk (`cli/dispatch.py`, before `build_harness.binary_present`, and its planning copy in `cli/drain_plan.py`) skips a profile with no `hook_live_verified` with a structured finding
**Then** with fixture profiles, `--harness copilot` refuses with `MRS-DISP-003` naming the missing record, `--harness cursor` and `--harness claude` proceed to the existing walk, a preference `[copilot, cursor]` skips copilot with its finding and resolves cursor, an overlay that sets the field is rejected, and an unparseable date refuses
**And** a test holds that every packaged profile parses with or without the field; the packaged Claude and Cursor records, and the live-tree test that holds them (CAP-306's success), are steward Story 156.5's to write; and marshal's suites pass

- **AC1 — The walk refuses and allows as the CAP says.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit -q -k hook_live_verified
  ```

- **AC2 — The finding code is registered.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta -q -k findings
  ```

- **AC3 — Marshal's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-test
  ```

- **AC4 — Marshal's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC5 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal CAP-306 (minted 2026-11-29); CAP-165 and CAP-246 (realized); no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-29 entry "an unattended dispatch waits for a live-verified hook".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 135, minted with this story.
- Ledger key: `135-1-an-unattended-dispatch-runs-only-on-a-harness-whose-deny-hook-is-live-verified`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): the live-tree test that CAP-306's success names (the packaged Claude and Cursor profiles carry the field with its evidence) is steward Story 156.5's, which writes those records; this Story's own test holds that every profile parses with or without the field.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
