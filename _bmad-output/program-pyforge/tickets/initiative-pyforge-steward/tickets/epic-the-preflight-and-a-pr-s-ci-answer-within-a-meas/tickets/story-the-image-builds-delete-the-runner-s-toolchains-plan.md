---
title: '117.39: The image builds delete the runner''s toolchains only when the disk is short'
type: chore
ticket: 39
created: '2026-11-27'
status: done
story: 117-39-the-image-builds-delete-the-runner-s-toolchains-only-when-the-disk-is-short
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.github/workflows/pyforge-station-tests.yml'
  - '.github/workflows/platform-ci.yml'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** the guild image build (`guild-container`, on a push to `main`) and the platform image build (Platform CI's `container`) each start by deleting the runner's preinstalled toolchains. They were written for runners with about 14 GB free, where deleting left about 39 to 45 GB. On 2026-11-27 the runner had 87 GB free before the step, which deleted 31 GB more in 136 to 163 s.

**Approach:** read the free space first (`df --output=avail -BG /`) and delete only when less than 50 GB is free. 50 GB is more than the step ever left on the short runners, so a build never has less room than before.

Ledger key: `117-39-the-image-builds-delete-the-runner-s-toolchains-only-when-the-disk-is-short`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); works with STEWRD-CAP-131 (the image proves itself at build time).
- No AD moves.

## Boundaries & Constraints

**Always:**
- A runner with less than 50 GB free deletes exactly what it deleted before.

**Never:**
- Never drop the step or change what it deletes.

## Acceptance Criteria

**Given** a runner with 50 GB or more free
**When** an image build runs
**Then** the step deletes nothing and the build passes
**And** a runner with less deletes as before

- **AC1 — A dispatched run.** Expected: both `guild-container` jobs pass, and the disk step prints that nothing was deleted.

</intent-contract>

## Criteria from v6 epics.md (Story 117.39)

As the operator waiting for `main` to go green after a merge,
I want the guild and platform image builds to skip deleting the runner's toolchains when the disk already has room,
So that each build stops spending 136 to 163 s on space it does not need.

**Type:** chore • **Effort:** S • **Deps:** none • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); works with STEWRD-CAP-131; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.github/workflows/pyforge-station-tests.yml` (`guild-container`), `.github/workflows/platform-ci.yml` (`container`)
**Spec:** `planning-artifacts/specs/spec-117-39-the-image-builds-delete-the-runner-s-toolchains-only-when-the-disk-is-short.md`
**Given** the runner's root disk now has 87 GB free, the step deletes 31 GB of toolchains in 136 to 163 s, and on the ~14 GB runners it was written for it left about 39 to 45 GB
**When** the step deletes them only when less than 50 GB is free
**Then** a runner with room skips the deletion, and a short one deletes as before and never has less space than the step gave
**And** both builds pass on a dispatched run
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8460, the archived Story 117.39's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); works with CAP-131; no AD moves
