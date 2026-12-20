---
title: "133.1: The policy rule names the four layers the code folds"
type: bugfix
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'easy'
story: 133-1-the-policy-rule-names-the-four-layers-the-code-folds
spec: spec-pyforge-marshal
surface:
  - docs/dreams/pyforge-marshal.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/.memlog.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/SPEC.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/prds/prd-pyforge-marshal-2026-07-25/prd.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/architecture/architecture-pyforge-marshal-2026-07-25/ARCHITECTURE-SPINE.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/sprint-status-ledger.yaml
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py
  - _bmad-output/policy-defaults.toml
  - scripts/.spec-surface-baseline.json
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-133-1-the-policy-rule-names-the-four-layers-the-code-folds.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py
  - _bmad-output/policy-defaults.toml
  - presentations/pyforge-marshal/project/PyForge Marshal Infographic standalone.html
warnings: []
deferred: []
declared_low_risk: true
---

<intent-contract>

## Intent

**Problem:** the Spec's Constraint on policy composition, AD-16, AD-44, FR-49 and Story 1.3's acceptance say precedence is Marshal defaults → project policy → invocation flags "with no fourth layer". `core/policy.py`'s `compose()` folds four layers: `DEFAULT_POLICY`, `repo_defaults` (read from `_bmad-output/policy-defaults.toml`), the station's `marshal-policy.toml`, and the `--set` flags. `marshal config` reports `repo_defaults` as its own winning layer (`PolicyLayer.REPO_DEFAULTS`), and `policy-defaults.toml` calls itself "layer 2 of 4 in AD-16". The rule and the code disagree.

**Approach:** the written rule follows the code (operator ruling 2026-11-28, "Four layers"). Text only; no behaviour moves.

- The Spec's Constraint (memlog constraint entry, then an anchored render of SPEC.md): four layers, no fifth, no per-key reordering; the 2026-07-31 amendment reads "four-layer".
- FR-49's layer list and Q-13's resolution in the PRD; AD-16 and AD-44 in the spine; each gains a dated amendment marker, and the PRD and the spine each gain a § Currency reconciliation — 2026-11-28 section and re-stamp `updated:`.
- Story 1.3's acceptance in `epics.md` keeps its text and gains a dated amendment note.
- `core/policy.py`'s module docstring says "all 4 layers"; `policy-defaults.toml`'s header comment stops saying `compose()` "will accept" the layer.

Ledger key: `133-1-the-policy-rule-names-the-four-layers-the-code-folds`. Type / Effort / Deps: fix / XS / none.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-7 (policy composition; shipped; no text moves). The Constraint on policy composition is amended 2026-11-28 by a memlog constraint entry, rendered.
- FR-49 (← MARSHL-CAP-7) amended in place; AD-16 and AD-44 amended in place.
- No flag: under `spec-feature-flag-governance` Q1 a `fix` needs none.

## Boundaries & Constraints

**Always:**
- Keep last wins, no per-key reordering, pure composition, per-key provenance and install-time materialization into the defaults layer; a fifth runtime layer stays forbidden.
- Render SPEC.md only by the anchored script under the operator's batched approval, each anchor asserted once, with the two self-validate events.
- Append the surface reconcile to the memlog of every Spec that governs a moved file, then stamp each scoped, from a clean tree, after `git add`.

**Never:**
- Never change `compose()`, its error codes or any test's expectation.
- Never rewrite a done story's text: Story 1.3 gains a note, and its done story specs keep their words.

</intent-contract>

## Tasks & Acceptance

**Acceptance Criteria:**
- Given the Spec, the PRD, the spine and `core/policy.py`, when each states the policy precedence, then each names Marshal defaults → repo-wide defaults → project policy → invocation flags, last wins, no per-key reordering and no fifth layer, and no live rule text says "no fourth layer" or "three layers" of policy composition.
- Given the change, when the marshal suite and the planning detectors run, then each exits 0.

## Binding

- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-28 entry "policy composes in the four layers the code folds"; operator rulings of 2026-11-28: "Four layers (Recommended)", "Ride the herald PR".
- Epic: Epic 133, minted with this story.

## Verification

**Commands:**
- `pixi run -e pyforge-marshal pyforge-marshal-test` -- expected: exit 0.
- `pixi run -e pyforge-guild chain-completeness-check`, `dream-chain-check`, `fr-without-cap-check`, `chain-currency-sweep-check`, `story-status-check`, `ledger-regression-check` -- expected: exit 0 each (chain-currency may name only herald's known retro staleness).
- `pixi run -e pyforge-guild spec-surface-check` -- expected: exit 0 after the reconciles and the scoped stamps.
- `git grep -n "no fourth layer" -- _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/prd-pyforge-marshal-2026-07-25/prd-pyforge-marshal-2026-07-25.md` -- expected: exit 1 (no match).

## Spec Change Log

- 2026-11-28: minted from the station Dream's entry "policy composes in the four layers the code folds" and the operator's rulings of the same date.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 133.1)

As an operator asking why a policy value is what it is,
I want the Spec, the requirement and the decisions to name the four layers marshal actually folds,
So that `marshal config`'s `repo_defaults` layer is the documented rule, not a contradiction of it.

**Type:** fix • **Effort:** XS • **Deps:** — • **FR/AD:** FR-49 (amended), AD-16 and AD-44 (amended); the Spec's policy-composition Constraint (amended 2026-11-28); MARSHL-CAP-7 (no text moves)
**Flag:** none (`spec-feature-flag-governance` Q1, a fix)
**Surface:** `docs/dreams/pyforge-marshal.md`, the Spec's `.memlog.md` and `SPEC.md` (rendered), `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/prd-pyforge-marshal-2026-07-25/prd-pyforge-marshal-2026-07-25.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md`, `epics.md`, `sprint-status-ledger.yaml` (through the feed), `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py` (a docstring), `_bmad-output/policy-defaults.toml` (a comment), `scripts/.spec-surface-baseline.json` (the scoped stamps), the story spec

**Acceptance Criteria:**

**Given** the Spec, the PRD, the spine and `core/policy.py`
**When** each states the policy precedence
**Then** each names Marshal defaults → repo-wide defaults → project policy → invocation flags, last wins, no per-key reordering and no fifth layer, and no live rule text says "no fourth layer" or "three layers" of policy composition

**Given** the change
**When** the marshal suites and the planning detectors run
**Then** `pixi run -e pyforge-marshal pyforge-marshal-test` exits 0, and chain-completeness-check, dream-chain-check, fr-without-cap-check, chain-currency-sweep-check and spec-surface-check exit 0

**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-78` (FR-49). Restored: `MARSHL-REQ-78` from `archive-v6/epics.md` line 12375 (Story 133.1's `**FR/AD:**` line: `FR-49`).
