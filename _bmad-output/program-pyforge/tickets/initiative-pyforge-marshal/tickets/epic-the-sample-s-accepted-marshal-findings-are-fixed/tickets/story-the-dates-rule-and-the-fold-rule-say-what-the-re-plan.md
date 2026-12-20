---
title: "130.3: The dates rule and the fold rule say what the repository holds"
type: chore
ticket: 3
created: '2026-11-28'
status: done
difficulty: 'small'
story: 130-3-the-dates-rule-and-the-fold-rule-say-what-the-repository-holds
spec: spec-pyforge-marshal
surface:
  - AGENTS.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-130-3-the-dates-rule-and-the-fold-rule-say-what-the-repository-holds.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** EGM sample finding(s) S26, S34 (2026-11-28, accepted by the operator the same day): AGENTS.md and CHAIN-STANDARD say versions are CalVer in pyproject.toml, package metadata and git tags where packages declare 0.1.x and skills are semver, and CHAIN-STANDARD says a fold writes "never a new file" where it permits the rekey map, `addendum.md` and companions.

**Approach:** both rules are scoped to what the repository holds. Each finding is re-verified against the tree before it is fixed.

Ledger key: `130-3-the-dates-rule-and-the-fold-rule-say-what-the-repository-holds`. Type / Effort / Deps: chore / S / none.

### Living CAP citations

- spec-one-chain-per-station (realized, no text change); spec-pyforge-scribe:SCRIBE-CAP-27 (AGENTS.md).

## Boundaries & Constraints

**Never:** fix a finding this story does not name; weaken a test to pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — The findings are fixed.** The instruction-surface parity test and governance-currency pass.
- **AC2 — The station's suites pass.** `pixi run -e pyforge-marshal pyforge-marshal-test` and `pixi run -e pyforge-marshal pyforge-marshal-live-test` exit 0; `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-28 entry on the sample's accepted findings.
- Epic: Epic 130. Ledger key `130-3-the-dates-rule-and-the-fold-rule-say-what-the-repository-holds`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted on the operator's "accept all 18 and fix them in a single pr".

## Criteria from v6 epics.md (Story 130.3)

As an agent or operator relying on this station's contract,
I want EGM sample finding(s) S26, S34 fixed,
So that the text and the code say what is true.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station (realized, no text change); spec-pyforge-scribe:SCRIBE-CAP-27 (AGENTS.md); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `AGENTS.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`
**Spec:** `planning-artifacts/specs/spec-130-3-the-dates-rule-and-the-fold-rule-say-what-the-repository-holds.md`
**Given** AGENTS.md and CHAIN-STANDARD say versions are CalVer in pyproject.toml, package metadata and git tags where packages declare 0.1.x and skills are semver, and CHAIN-STANDARD says a fold writes "never a new file" where it permits the rekey map, `addendum.md` and companions
**When** both rules are scoped to what the repository holds
**Then** the instruction-surface parity test and governance-currency pass
**And** each finding is recorded fixed in the story spec with its sample id
**Status:** done
