---
title: '45.2: a drift detector fails a stale generated .mdc'
type: feature
ticket: 2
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

**Problem:** A generated .mdc can rot the first time SKILL.md changes.

**Approach:** Same script without --write is a scope=repo detector (bmad-cursor-mdc-check) discovered by scripts/detectors.py.

</intent-contract>

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `8d84e2fdb4` (2026-09-07, "feat(steward):
Story 45.2 -- measure edge-case-hunter against a planted defect"). Ledger row
`45-2-a-drift-detector-fails-a-stale-generated-mdc: done`. **Verification:** the station's `verify_commands` ran in
the landing session; the durable record here is git only — see the landing commit(s) above. **Follow-up review
recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 45.2)

As an operator,
I want CI to fail when a generated Cursor rule no longer matches its `SKILL.md`,
So that a skill change cannot silently rot the Cursor-chat path.

**Type:** feature • **Effort:** S • **Deps:** S-45.1 • **FR/AD:** spec-bmad-cursor-interactive-routing CAP-2 (OQ-3)
**Surface:** a doctor-sourced or script detector plus pixi task, on the three-place rule,
wired into `detectors-ci`.
**Given** a pilot `SKILL.md` changes and the generated `.mdc` is not regenerated
**When** the detector runs
**Then** it fails (findings), never a silent green
**And** a matching pair is clean
**And** a one-time untracked generate is not the lasting shape — the task + detector stay
**Status:** done

## Covers

The entry covers `MARSHL-CAP-47`.
