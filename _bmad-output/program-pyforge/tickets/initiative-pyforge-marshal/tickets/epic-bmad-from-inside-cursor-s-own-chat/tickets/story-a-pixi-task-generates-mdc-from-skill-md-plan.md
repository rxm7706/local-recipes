---
title: '45.1: a pixi task generates .mdc from SKILL.md'
type: feature
ticket: 1
created: '2026-09-16'
status: done
baseline_revision: 'a799295fd6'
review_loop_iteration: 0
followup_review_recommended: false
context: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Cursor chat had no mechanical .mdc for the bmad-build / bmad-build-auto pilot.

**Approach:** scripts/bmad_cursor_mdc_check.py --write derives .cursor/rules/*.mdc from SKILL.md frontmatter plus the two-step trigger. Pixi task bmad-cursor-mdc-generate.

</intent-contract>

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `6d092e571c` (2026-09-05, "suite(pin): bmad-eval-quality >=0.2.0.dev0 in the unix target tables, WDS pin dropped; Story 45.1 done"). Ledger row `45-1-a-pixi-task-generates-mdc-from-skill-md: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/archive-v6/specs/spec-atlas-kedro-catalog-expansion/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/spec-pixi-candidate-currency/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-bmad-suite-install-class-wiring/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-bmad-suite-install-class-wiring/install-class-playbook.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-mcp-era-isolation/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-platform-image-one-pixi-env/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-python-agent-platform/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/sprint-status-ledger.yaml`, `docs/dreams/bmad-eval-quality.md`, `docs/reference/library-llms-full.md` (+6 more)
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 45.1)

As an operator working in Cursor chat,
I want `.cursor/rules` files for the BMAD pilot pair generated from each skill's
`SKILL.md`,
So that typing an equivalent request runs the same `render_skill.py → workflow.md` path
Claude Code runs, without a hand-maintained fork.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-bmad-cursor-interactive-routing CAP-2
**Surface:** a maintained pixi task (and its generator script under the three-place rule),
emitting `.mdc` for `bmad-build` and `bmad-build-auto` from `.claude/skills/bmad-*/SKILL.md`
frontmatter (`name`, `description`) plus the two-step trigger body.
**Given** either pilot `SKILL.md` exists
**When** the pixi task runs
**Then** the generated `.mdc` carries that skill's description and the same
`render_skill.py → workflow.md` trigger Claude Code uses
**And** generation is mechanical — no hand-edited body that can drift from `SKILL.md`
**And** day-one scope is the two-skill pilot, not the full BMAD skill set
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-47`. Restored: `MARSHL-CAP-47` from `archive-v6/epics.md` line 6134 (Story 45.1's `**FR/AD:**` line: `spec-bmad-cursor-interactive-routing CAP-2`).
