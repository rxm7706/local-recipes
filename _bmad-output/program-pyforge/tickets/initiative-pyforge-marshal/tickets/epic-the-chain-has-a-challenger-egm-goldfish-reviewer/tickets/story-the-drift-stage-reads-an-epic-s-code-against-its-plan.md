---
title: "113.4: the drift stage reads an epic's code against its Spec at retro time"
type: feature
ticket: 4
created: '2026-11-01'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag:
  key: pyforge.marshal.egm_retro_drift
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "bmad-retrospective activates as before with no drift report; --stage drift refuses with the usage code"
  cleanup: "90 days after ON in every environment (Q4); the date is set when the switch turns ON everywhere"
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - .claude/skills/bmad-retrospective/customize.toml
  - docs/dreams/pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - docs/reference/story-spec-flag-block.md
---

<intent-contract>

## Intent

**Problem:** `spec-surface` sees path and hash drift; `bmad-drift` sees the marshal planning docs. Nothing reads an epic's code against its story specs and its Spec's success lines for drift of meaning, and a retro's drift findings come from the implementer's summary.

**Approach:**
- `marshal factory challenge --stage drift --epic <n>` runs the `codebase-details` and `zoom-out` personas over the epic's story specs and the `src/` paths they name (the story specs' `Surface:` lines and `[epic_surfaces]`), and writes the report under Tier 3.
- `.claude/skills/bmad-retrospective/customize.toml` gains an activation step naming that verb, so a retro on a marshal epic cites the report as an input; the skill is customized through `bmad-customize`, never edited in place.
- The report is advisory; `spec-surface` and `bmad-drift` are unchanged.

Ledger key: `113-4-the-drift-stage-reads-an-epic-s-code-against-its-spec-at-retro-time`.
Type / Effort / Deps: feature / M / 113.1, 113.2.

### Living CAP citations

- **`spec-pyforge-marshal` MARSHL-CAP-301** — the capability this story realizes.
- **MARSHL-CAP-298** / **MARSHL-CAP-299** — the verb and the block (Stories 113.1, 113.2).
- **`spec-feature-flag-governance:FTFLAG-CAP-1`** — the flag block; Q3, Q4, Q6.

## Acceptance Criteria

- **AC1 — The key.** `pyforge.marshal.egm_retro_drift` is in `flags.json` (`defaultVariant: off`) and `flag-overlays.json` (`off` everywhere) with the clock fields; `test_flags.py` and `flag-inventory` name it against MARSHL-CAP-301.
- **AC2 — ON.** With the key on, `--stage drift --epic <n>` resolves the epic's story specs and their named `src/` paths, spawns the two personas with those absolute paths, writes the report under Tier 3 and exits 0.
- **AC3 — The retro reads it.** `bmad-retrospective`'s customization names the verb as an activation step; a retro on a marshal epic cites the report path as an input.
- **AC4 — OFF.** With the key off `--stage drift` refuses with the usage code and the retro activation is unchanged.
- **AC5 — Both states.** One test runs the key ON and OFF (`src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py`), with the harness session stubbed.
- **AC6 — Unchanged detectors.** `spec-surface-check` and `bmad-drift-check` are byte-identical in behaviour; the report never enters a verdict.

## Boundaries & Constraints

**Always:**
- Resolve the epic's surface from the story specs and the policy, never from a guess; pass absolute paths.

**Never:**
- Never edit `bmad-retrospective`'s `SKILL.md` in place (the installer owns it); never make the report a gate; never write a ledger.

</intent-contract>

## Binding

- Parent capability: `spec-pyforge-marshal` MARSHL-CAP-301.

Parent: `spec-pyforge-marshal` MARSHL-CAP-301

- Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-11-01 entry.
- Epic: Epic 113, minted with this story.
- Ledger key: `113-4-the-drift-stage-reads-an-epic-s-code-against-its-spec-at-retro-time`.
- Deps: 113.1, 113.2.
- Surface: `marshal-policy.toml` `[epic_surfaces]."113"`.
- Minted 2026-11-01 in one chain commit.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass.

**Run before the push:**
- Two-state flag coverage: `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py` — `@flag_states("pyforge.marshal.egm_retro_drift")`.
- `pixi run --frozen -e pyforge-guild flag-gate-check` — expected: exit 0.
- `pixi run --frozen -e pyforge-guild flag-inventory` — expected: exit 0; the row names this story's key.

## Auto Run Result

Status: done

Summary: built by hand in the single Epic 113 PR (2026-11-01, operator direction: one PR, the 113.1 dispatch stopped before any push); independently reviewed, review findings fixed.

## Spec Change Log

- 2026-11-01: minted from the station Dream's entry of 2026-11-01 (EGM challenger); operator answer 3 (all five stages in v1) binds here.
- 2026-11-01: built. The retro override is `_bmad/custom/bmad-retrospective.toml` (`[workflow] activation_steps_append`), not the installer-owned `.claude/skills/bmad-retrospective/customize.toml`; the drift target is a Tier-3 file listing the epic's story specs and the `src/` paths its Surface lines name.
- 2026-11-05: dated note added (EGM audit MAR-D-F6, marshal Story 113.18): the verb also takes `--project`.

## Review Triage Log

- 2026-11-01: independent review (fresh subagent, read the diff against this spec) returned FAIL with blockers B1 (two named test files absent) and B2 (the audit refused six stations with no glossary) and should-fix S1-S11; every finding was fixed in the same PR except S7 (`marshal watch` display), recorded as DW-marshal-113-3-1. See the Spec memlog's 2026-11-01 review entry.

## Criteria from v6 epics.md (Story 113.4)

As a retro reader,
I want someone who has never seen the epic to read its code against its story specs and the Spec's success lines,
So that the retro's drift findings come from a cold read and not from the implementer's summary.

**Type:** feature • **Effort:** M • **Deps:** 113.1, 113.2 • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-301 (FR-243); AD-1, AD-5
**Flag:** `pyforge.marshal.egm_retro_drift` (default off; off, the retro runs as before)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py` (`--stage drift --epic <n>`), `_bmad/custom/bmad-retrospective.toml` (the team override naming the verb; the skill's own `customize.toml` is installer-owned), `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py`, `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `src/shared/packages/pyforge-core/tests/unit/test_flags.py`, `docs/governance/flag-inventory/pyforge-marshal.md`
**Spec:** `planning-artifacts/specs/spec-113-4-the-drift-stage-reads-an-epic-s-code-against-its-spec-at-retro-time.md`
**Given** an epic whose story specs name `src/` paths and the switch is on
**When** `marshal factory challenge --stage drift --epic <n>` runs, or `bmad-retrospective` activates on that epic
**Then** the `codebase-details` and `zoom-out` personas read the story specs and the named `src/` paths, the report lands under Tier 3, and the retro's customization names the verb as an activation step so the retro cites the report as an input
**And** `spec-surface` and `bmad-drift` are unchanged, the report is advisory, and with the switch off the retro activation is unchanged; a test covers both states
**Note 2026-11-05 (EGM audit MAR-D-F6):** the verb also takes `--project`: `marshal factory challenge --project <slug> --stage drift --epic <n>`.
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-243` (FR-243). Restored: `MARSHL-REQ-243` from `archive-v6/epics.md` line 11252 (Story 113.4's `**FR/AD:**` line: `FR-243`).
