---
title: "113.3: dispatch runs the readiness stage before the dev session starts"
type: feature
ticket: 3
created: '2026-11-01'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag:
  key: pyforge.marshal.egm_dispatch_readiness
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "marshal factory dispatch launches the harness session with no pre-launch challenge; the launch is byte-identical to today's"
  cleanup: "90 days after ON in every environment (Q4); the date is set when the switch turns ON everywhere"
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - docs/reference/story-spec-flag-block.md
---

<intent-contract>

## Intent

**Problem:** a dispatched story bounces on a Spec gap or contradiction most weeks (a bmad-loop CRITICAL escalation, a review send-back, a post-merge fix story). The gap is in the story spec before the session starts; nobody reads it cold.

**Approach:**
- When the materialized `[challenge].stages` includes `readiness` and the key is on, `marshal factory dispatch` runs MARSHL-CAP-298's `readiness` stage — the `implementation-readiness` persona alone — on the story's spec before the harness launches.
- The hook is an intent/outcome pair on the dispatch run's journal (AD-5, AD-26, AD-28); the report path sits on the run record; a red report is visible in `marshal watch` and the journal.
- v1 reports only (operator-informed session default of 2026-11-01): the story spec's `status` is not moved and the ledger is never written. The automatic move to `draft` is wave 2 behind its own switch.
- With the key off the launch is byte-identical to today's.

Ledger key: `113-3-dispatch-runs-the-readiness-stage-before-the-dev-session-starts`.
Type / Effort / Deps: feature / M / 113.1, 113.2.

### Living CAP citations

- **`spec-pyforge-marshal` MARSHL-CAP-300** — the capability this story realizes.
- **MARSHL-CAP-298** / **MARSHL-CAP-299** — the verb and the block the hook reads (Stories 113.1, 113.2).
- **`spec-feature-flag-governance:FTFLAG-CAP-1`** — the flag block; Q3, Q4, Q6.

## Acceptance Criteria

- **AC1 — The key.** `pyforge.marshal.egm_dispatch_readiness` is in `flags.json` (`defaultVariant: off`) and `flag-overlays.json` (`off` everywhere) with the clock fields; `test_flags.py` and `flag-inventory` name it against MARSHL-CAP-300.
- **AC2 — ON.** With the key on and `readiness` in the materialized stages, dispatch runs the readiness stage on the story spec before the run is minted; the challenge run journals its own intent and outcome under `implementation-artifacts/egm/`; the dispatch-launch intent carries `readiness_challenge` (report path, counts, error); a red or refused review is `MRS-DISP-067` (WARN) in the dispatch envelope. `marshal watch` display is DW-marshal-113-3-1.
- **AC3 — Report only.** The story spec's `status` and every ledger are byte-identical before and after the hook, red or green; a test pins both.
- **AC4 — OFF.** With the key off, `egm_policy_block` off, or `readiness` absent from the stages, the hook returns nothing and writes nothing: the launch intent carries no `readiness_challenge` key and no challenge run exists.
- **AC5 — Both states.** One test runs the key ON and OFF (`src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py`, `test_pyforge_marshal_egm_dispatch_readiness`), with the harness session stubbed.
- **AC6 — The domain.** No new exit code; a hook refusal (plugin absent) is journaled and the dispatch proceeds as if the hook were off.

## Boundaries & Constraints

**Always:**
- Journal the intent before the spawn and the outcome after; keep the hook before launch and outside the landing surface.

**Never:**
- Never move a story spec's `status`, never write a ledger, never block or fail the dispatch on a red report in v1; never spawn more than the one persona.

</intent-contract>

## Binding

- Parent capability: `spec-pyforge-marshal` MARSHL-CAP-300.

Parent: `spec-pyforge-marshal` MARSHL-CAP-300

- Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-11-01 entry.
- Epic: Epic 113, minted with this story.
- Ledger key: `113-3-dispatch-runs-the-readiness-stage-before-the-dev-session-starts`.
- Deps: 113.1, 113.2.
- Surface: `marshal-policy.toml` `[epic_surfaces]."113"`.
- Minted 2026-11-01 in one chain commit.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass.

**Run before the push:**
- Two-state flag coverage: `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py` — `@flag_states("pyforge.marshal.egm_dispatch_readiness")`.
- `pixi run --frozen -e pyforge-guild flag-gate-check` — expected: exit 0.
- `pixi run --frozen -e pyforge-guild flag-inventory` — expected: exit 0; the row names this story's key.

## Auto Run Result

Status: done

Summary: built by hand in the single Epic 113 PR (2026-11-01, operator direction: one PR, the 113.1 dispatch stopped before any push); independently reviewed, review findings fixed.

## Spec Change Log

- 2026-11-01: minted from the station Dream's entry of 2026-11-01 (EGM challenger); session default 4 (report only in v1) binds here.
- 2026-11-01: built. Review S1 moved the hook ahead of the run mint (a review of up to an hour never leaves a half-launched run that reads as failed), so the intent/outcome pair is the challenge run's own and the launch intent carries the result; review S2 made the off paths write nothing; the hook body never raises. `marshal watch` display deferred as DW-marshal-113-3-1 (four readers to change).

## Review Triage Log

- 2026-11-01: independent review (fresh subagent, read the diff against this spec) returned FAIL with blockers B1 (two named test files absent) and B2 (the audit refused six stations with no glossary) and should-fix S1-S11; every finding was fixed in the same PR except S7 (`marshal watch` display), recorded as DW-marshal-113-3-1. See the Spec memlog's 2026-11-01 review entry.

## Criteria from v6 epics.md (Story 113.3)

As the dispatch supervisor,
I want the readiness stage to read a story spec cold before the harness launches, and to report only,
So that the gap a dev session would escalate on costs one read instead of an escalation and a human.

**Type:** feature • **Effort:** M • **Deps:** 113.1, 113.2 • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-300 (FR-242); AD-5, AD-26, AD-28
**Flag:** `pyforge.marshal.egm_dispatch_readiness` (default off; off, dispatch proceeds as if no hook existed)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` (the pre-launch hook), `core/findings.py` and `core/verdict.py` (`MRS-DISP-067`, WARN), `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py`, `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `src/shared/packages/pyforge-core/tests/unit/test_flags.py`, `docs/governance/flag-inventory/pyforge-marshal.md`
**Spec:** `planning-artifacts/specs/spec-113-3-dispatch-runs-the-readiness-stage-before-the-dev-session-starts.md`
**Given** `[challenge].stages` includes `readiness` and the switch is on
**When** `marshal factory dispatch` is about to launch a story's harness session
**Then** the `readiness` stage (the `implementation-readiness` persona alone) runs on the story spec before the run is minted, the challenge run journals its own intent/outcome pair, the dispatch-launch intent carries `readiness_challenge`, and a red report is `MRS-DISP-067` (WARN) in the dispatch envelope (`marshal watch` display: DW-marshal-113-3-1)
**And** the story spec's `status` is not moved and the ledger is never written; with the switch off the launch is byte-identical to today's; a test covers both states
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-242` (FR-242). Restored: `MARSHL-REQ-242` from `archive-v6/epics.md` line 11236 (Story 113.3's `**FR/AD:**` line: `FR-242`).
