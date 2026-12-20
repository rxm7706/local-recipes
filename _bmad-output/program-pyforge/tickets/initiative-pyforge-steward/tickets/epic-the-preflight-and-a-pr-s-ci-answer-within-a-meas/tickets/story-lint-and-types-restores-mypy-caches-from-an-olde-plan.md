---
title: '117.29: Lint and types restores mypy caches from an older lock'
type: chore
ticket: 29
created: '2026-11-27'
status: done
story: 117-29-lint-and-types-restores-mypy-caches-from-an-older-lock
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.github/workflows/lint-types.yml'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - scripts/lint_types.py
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Lint and types restores per-package mypy caches with a key and one restore key that both carry `pixi.lock`'s hash. A PR that moves the lock therefore finds no cache and runs mypy cold: 58 s for `pyforge-foundry-full`. The workflow took 157 to 178 s on PRs #2415 and #2417, against 77 to 102 s on runs that kept the lock.

**Approach:** A last restore key, `mypy-<os>-`, takes main's newest cache whatever its lock. mypy re-checks every cached module against its source's hash and drops an entry its version or options no longer match, so a cache from an older lock is safe to start from. Main still saves only under the full key.

Ledger key: `117-29-lint-and-types-restores-mypy-caches-from-an-older-lock`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- mypy's verdict is the same with or without a restored cache.

**Never:**
- Never save a cache from a pull request (Story 117.18).

## Acceptance Criteria

**Given** a PR that moves `pixi.lock`
**When** Lint and types runs
**Then** its cache step restores main's newest mypy cache, and mypy passes as it does cold

- **AC1 — The workflow names the fallback.** Expected: one line.

  ```bash
  grep -c '            mypy-${{ runner.os }}-$' .github/workflows/lint-types.yml
  ```

- **AC2 — On the next lock-moving PR, the restore step reports a hit on a restore key.**

</intent-contract>

## Result (2026-11-27)

- The restore step's keys are now the full key, the same-lock prefix, and `mypy-${{ runner.os }}-`. AC1: one line.
- AC2 is read from the next PR that moves the lock; this PR leaves the lock as it is.

## Criteria from v6 epics.md (Story 117.29)

As the operator whose PR moves `pixi.lock`,
I want Lint and types to start mypy from main's cache even when the lock changed,
So that a lock change does not cost a cold mypy run.

**Type:** chore • **Effort:** S • **Deps:** 117.24 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.github/workflows/lint-types.yml`
**Spec:** `planning-artifacts/specs/spec-117-29-lint-and-types-restores-mypy-caches-from-an-older-lock.md`
**Given** the mypy cache's key and its one restore key both carry `pixi.lock`'s hash, so a PR that moves the lock runs mypy cold (58 s for `pyforge-foundry-full`; the workflow took 157 to 178 s on PRs #2415 and #2417 against 77 to 102 s otherwise)
**When** a last restore key takes main's newest cache whatever its lock
**Then** such a PR's mypy starts warm, and mypy re-checks every module against its source's hash
**And** main still saves a cache only under the full key
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8299, the archived Story 117.29's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); no AD moves
