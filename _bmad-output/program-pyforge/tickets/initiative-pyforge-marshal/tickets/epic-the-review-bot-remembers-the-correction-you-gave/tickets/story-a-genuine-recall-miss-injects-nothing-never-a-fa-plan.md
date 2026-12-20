---
title: '47.4: A genuine recall miss injects nothing, never a fabricated confidence claim'
type: feature
ticket: 4
created: '2026-09-18'
status: done
baseline_revision: 'e8d2da55642b04eefe38398166dbadd65bcb99d8'
review_loop_iteration: 0 # incremented by step-04 before each review loopback
followup_review_recommended: false # set by step-04 on status: done; step-01 READS this — false HALTs, true allows one follow-up then forces false
context: ['{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/specs/spec-marshal-recall-in-the-loop/SPEC.md']
deferred: [] # append-only machine-readable deferred review findings; each item carries summary/evidence and optional location/severity
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Scribe's `recall` never invents an uncited answer — a genuine miss is explicit. If
Story 47.1's formatting helper turns that grounded miss into any injected text at all (even a
well-meaning "no relevant corrections found" line), it manufactures a confidence claim scribe
itself never made, undermining the exact honesty property this whole capability depends on.

**Approach:** The formatting helper's empty-answer branch produces no output — not a placeholder
sentence, not a "checked, nothing found" note. Absence of a block is itself the signal.

## Boundaries & Constraints

**Always:**
- A grounded-miss `RecallAnswer` maps to zero injected text — no block, no placeholder.
- The distinction between "query didn't run" (Story 47.1's fail-open path) and "query ran,
  genuinely found nothing" (this story) is a distinction without a behavioral difference — both
  produce no injected block, by design.

**Never:**
- Never synthesize a "no relevant corrections found" sentence or any other confidence claim scribe
  did not itself assert.
- Never treat an empty result as an error condition — it's a valid, honest answer.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Grounded miss | `scribe recall` returns a `RecallAnswer` with no citable hit | Formatting helper produces zero injected text | No error expected |
| Grounded hit | `scribe recall` returns a citable hit | Formatting helper produces the labeled block (contrast case, proves the distinction is real) | No error expected |
| Fixture assertion | Unit test drives both cases through the same helper | Empty-hit and non-empty-hit cases produce distinguishably different (empty vs. non-empty) output | No error expected |

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-011 binding corrected 2026-09-19 — the `-k recall` scoping is a manual check below, not the declared command).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-011 binding corrected 2026-09-19 — the `-k recall` scoping is a manual check below, not the declared command).

**Manual checks:**
- `pixi run -e pyforge-marshal pyforge-marshal-test -k recall` -- expected: a fixture test feeds
  the formatting helper a grounded-miss `RecallAnswer` and asserts the injected text is empty/
  absent, contrasted against a grounded-hit case in the same test module

## Review Triage Log

### 2026-10-08 — Review pass
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings: (none — diff reviewed against intent-contract and matrix rows)

## Auto Run Result

Status: done

Summary: Added `format_recall_feedback_for_injection` in `core/recall_feedback.py` so the MARSHL-CAP-291 empty-answer branch is explicit (grounded miss and fail-open → `""`; grounded hit → labeled block). `inject_recall_feedback` delegates to it.

Files changed:
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/recall_feedback.py` — new formatter with empty miss branch
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py` — call site uses formatter
- `src/shared/packages/pyforge-marshal/tests/unit/test_recall_feedback.py` — Story 47.4 matrix tests
- `spec-marshal-recall-in-the-loop/.memlog.md` and `../../../.memlog.md` — surface reconcile entries

Review: no patches, deferrals, or rejections.

Verification:
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test -k recall` — 61 passed, 1 skipped
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — 130 passed, 3 skipped
- `python scripts/spec_surface_reconcile.py` — OK

Residual risk: none identified; harness integration for grounded miss remains covered by existing `test_harness_bmadloop_recall.py` rows.

## Criteria from v6 epics.md (Story 47.4)

As an operator relying on this layer's honesty,
I want a scoped recall query with no relevant hits to inject nothing into the session's context,
So that the dev/review pass never sees a synthesized "no relevant corrections found" line
presented as if it were a checked fact scribe actually confirmed.

**Type:** feature • **Effort:** S • **Deps:** S-47.1 • **FR/AD:** spec-marshal-recall-in-the-loop CAP-4
**Surface:** Story 47.1's result-formatting helper (the empty-answer branch), tests.
**Given** `scribe recall --scope <station-slug>` returns a grounded miss (`RecallAnswer` with no
citable hit — scribe's own "never invents an uncited answer" behavior, unchanged by this Spec)
**When** the formatting helper processes that result
**Then** the injected context block is empty/absent entirely — no block, no placeholder sentence,
no synthesized "nothing found" confidence claim
**And** a fixture test asserts the empty-hit case produces zero injected text, distinguishing it
from a non-empty hit's formatted block
**Status:** done
