---
title: '117.47: The golden-path promotion builds its three images at once'
type: chore
ticket: 47
created: '2026-11-28'
status: done
story: 117-47-the-golden-path-promotion-builds-its-three-images-at-once
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.github/workflows/platform-ci.yml'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `golden-path-promotion`'s build step runs three `docker build`s one after another: the platform image, the DB-GPT sidecar and the MCP-host sidecar. The step took 283 s on the push of `9e877bf7f5` and 359 s on the push of `b6572a4655`, and it is the promotion's longest step by far.

**Approach:** start the three builds at once, each writing its own log, then wait for each. Print every log in its own group, and exit non-zero if any build failed. The images are built from the same Containerfiles, under the same names, exactly as before, so their IDs and the record are unchanged; BuildKit runs concurrent builds side by side.

Ledger key: `117-47-the-golden-path-promotion-builds-its-three-images-at-once`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- A failed build reds the step, and its log is printed.

**Never:**
- Never change what is built, how it is tagged, or how its layers are stored.

## Acceptance Criteria

**Given** the promotion's build step
**When** it runs
**Then** the three images are built at once under their names, and the step ends when the longest build ends
**And** the record step after it finds all three

- **AC1 — A dispatched run.** The build step takes less than its 283 to 359 s, and the record and the gate pass.

</intent-contract>

## Criteria from v6 epics.md (Story 117.47)

As the operator waiting for `main` to go green after a merge,
I want the promotion's three docker builds to run side by side,
So that its 283 to 359 s of serial builds take about as long as the longest one.

**Type:** chore • **Effort:** S • **Deps:** 117.46 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.github/workflows/platform-ci.yml` (`golden-path-promotion`'s build step)
**Spec:** `planning-artifacts/specs/spec-117-47-the-golden-path-promotion-builds-its-three-images-at-once.md`
**Given** the step builds the platform, DB-GPT sidecar and MCP-host images one after another, 283 s and 359 s on the last two pushes
**When** it starts the three `docker build`s at once, waits for each, prints each build's log, and fails if any failed
**Then** the images, their names and their IDs are built exactly as before, and the step ends when the longest build ends
**And** a failed build still reds the step, with its log
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8588, the archived Story 117.47's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); no AD moves
