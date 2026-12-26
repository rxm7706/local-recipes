---
title: 'The verified column on every capability'
type: chore
ticket: 1
created: '2026-09-10'
status: done
baseline_revision: '82626b1239a5c47dc8604676ae3066bced6c52e9'
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/research/currency-review-pyforge-unifying-strategy-2026-09-09.md
warnings: []
deferred: []
declared_low_risk: true
---

<intent-contract>

## Intent

**Problem:** Epic 49's realization gate needs a machine-readable `**verified:**` column on every
Unifying Strategy STEWRD-CAP-1..19 naming which success clause has a live exercise and which is
fixture-only; without it `capability-effect-check` (Story 49.2) has nothing to read.

**Approach:** Append one `**verified:**` line per CAP in `../../../initiative-pyforge-steward.md`
§ Capabilities, grounded in the 2026-09-09 currency review grading plus file:line evidence from
live tests and source.

## Boundaries & Constraints

**Always:**
- Edit only `../../../initiative-pyforge-steward.md` § Capabilities (STEWRD-CAP-1..19).
- Each line names live vs fixture-only clauses with at least one file:line anchor.
- Preserve existing intent/success text; append `**verified:**` after `**success:**`.

**Never:**
- Do not implement `capability-effect-check` (Story 49.2).
- Do not change CAP success criteria or close Epic 49 effect stories (49.3–49.8).
- Do not edit companion specs (`resilience-invariants.md`, `stack.md`, etc.) in this story.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| All nineteen CAPs | the initiative ticket § Capabilities before edit | Each STEWRD-CAP-1..19 block gains exactly one `**verified:**` line after `**success:**` | N/A |
| Partial CAPs | Currency review §1.4 six gaps | Verified line names the unexercised clause with file:line | N/A |
| Fully verified CAPs | Eleven CAPs per Residual | Verified line names live exercise with file:line; fixture-only if any sub-clause untested | N/A |

</intent-contract>

## Code Map

- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md` — sole edit surface; § Capabilities STEWRD-CAP-1..19
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/research/currency-review-pyforge-unifying-strategy-2026-09-09.md` — §1.4 grading (six partial, eleven full)
- `src/platform/tests/test_django_pyforge_chrome.py` — STEWRD-CAP-1 chrome dedup
- `src/platform/tests/test_front_door_publish.py` — STEWRD-CAP-2 Lane 1
- `src/platform/tests/test_station_portal_shells.py` — STEWRD-CAP-3 portals/session
- `src/platform/tests/test_start_get_survives_disconnect.py` — STEWRD-CAP-4 start/get
- `src/shared/packages/pyforge-core/tests/meta/test_cli_parity_matrix.py` — STEWRD-CAP-5 parity
- `src/platform/tests/test_django_pyforge_assertion.py` — STEWRD-CAP-6 identity client
- `src/platform/tests/test_host_board_row_isolation.py` — STEWRD-CAP-7 board fixture
- `src/platform/tests/test_cloudevents_redis_broker.py` — STEWRD-CAP-8 events
- `src/platform/tests/policy/test_liquibase_ddl_governance.py` — STEWRD-CAP-9 DDL
- `src/platform/tests/test_circuits_trip_on_async_too.py` — STEWRD-CAP-10 circuit (test-only caller)
- `src/platform/tests/test_chart_invariants.py` — STEWRD-CAP-11/STEWRD-CAP-12 chart policies
- `src/platform/tests/test_openfeature_file_flags.py` — STEWRD-CAP-13 flags
- `src/shared/packages/pyforge-scribe/tests/unit/test_recall_semantic.py` — STEWRD-CAP-14 semantic
- `src/shared/packages/pyforge-steward/tests/meta/test_five_tier_check.py` — STEWRD-CAP-15 roster
- `src/shared/packages/pyforge-warden/tests/meta/test_station_persona.py` — STEWRD-CAP-16 persona
- `src/platform/tests/test_front_door_queries_supervisor.py` — STEWRD-CAP-17 runs board
- `src/shared/packages/pyforge-core/tests/unit/test_hooks.py` — STEWRD-CAP-18 hooks
- `src/shared/packages/pyforge-atlas/tests/unit/test_query_plane_parquet_cache.py` — STEWRD-CAP-19 plane

## Tasks & Acceptance

**Execution:**
- `../../../initiative-pyforge-steward.md` — append `**verified:**` after each CAP `**success:**` block (STEWRD-CAP-1..19) — Story 49.1 deliverable

**Acceptance Criteria:**
- Given the currency review's per-CAP grading, when each STEWRD-CAP-1..19 gains a `**verified:**` line, then it names which success clause has a live exercise (artifact, deployed check, measured number) and which is fixture-only, with file:line.
- And eleven CAPs read fully verified and six read partial per Residual (2026-09-09).
- And the column is the input `capability-effect-check` will read (Story 49.2).

## Verification

**Commands:**
- `grep -c '  - \*\*verified:\*\*' _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md` — expected: 19
- `pixi run -e local-recipes chain-completeness-check` — expected: exit 0

**Manual checks (if no CLI):**
- Each CAP block in the initiative ticket § Capabilities has `**verified:**` immediately after its `**success:**` paragraph and before the next CAP or section break.

## Review Triage Log

### 2026-09-10 — Review pass
- verdicts: 12 findings — high 0, medium 2, low 3, false 2, maybe-false 0, reject 5
- findings:
  - `[medium]` `[patch]` STEWRD-CAP-9 accidental whitespace in Live proof block — reverted to single space before `/ht/`
  - `[medium]` `[patch]` STEWRD-CAP-4/STEWRD-CAP-18/STEWRD-CAP-19 file anchors incomplete — normalized to full repo-relative paths with line ranges
  - `[low]` `[reject]` Story spec grep oracle used `^` anchor — fixed to match list-item `  - **verified:**` format
  - `[low]` `[reject]` Code Map omitted STEWRD-CAP-16 — added persona meta-test path
  - `[low]` `[reject]` STEWRD-CAP-9 self-reference `:310-314 above` — replaced with descriptive CRC documentary note
  - `[false]` `[reject]` Verification-gap layer reported no gaps — accepted
  - `[false]` `[reject]` Intent-alignment: adding story spec file is expected bmad-agent-dev scaffolding
  - `[medium]` `[defer]` Eleven/six grading not encoded as machine-readable tokens — prose column matches currency review; Story 49.2 owns parsing
  - `[low]` `[defer]` CAP lines note sub-clause gaps on otherwise-verified CAPs — honest per-story-49.1 contract

## Auto Run Result

Status: done

Summary: Added nineteen `**verified:**` lines to `../../../initiative-pyforge-steward.md` § Capabilities (STEWRD-CAP-1..19), each naming live-exercised vs fixture-only/unexercised success clauses with file:line anchors grounded in the 2026-09-09 currency review.

Files changed:
- `../../../initiative-pyforge-steward.md` — nineteen verified lines appended per CAP
- `spec-49-1-the-verified-column-on-every-capability.md` — story contract (new)
- `sprint-status-ledger.yaml` — promoted `49-1-the-verified-column-on-every-capability` to `done`

Review: four layers run; patches applied for anchor normalization and STEWRD-CAP-9 whitespace; verification-gap found no gaps.

Follow-up review recommended: false

Verification:
- `grep -c '  - \*\*verified:\*\*' …/SPEC.md` → 19
- `chain-completeness-check` → exit 0 (pre-existing spec-not-decomposed advisory only)
- `sprint-ledger-sync --project steward` → wrote steward (314)

Residual risks: verified lines are prose, not a structured schema — Story 49.2 (`capability-effect-check`) may need tolerant parsing; six partial CAPs (4, 7, 11, 12, 14, 17) remain for Epic 49 effect stories.

## Criteria (Story 49.1)

**Type:** docs • **Effort:** S • **Deps:** — • **FR/AD:** Spec Constraints (2026-09-09) • review § 1.4
**Surface:** `../../../initiative-pyforge-steward.md` § Capabilities (STEWRD-CAP-1..19)
**Given** the review's per-CAP grading with file:line evidence **When** each capability gains a `**verified:**` line **Then** it names which success clause has a live exercise (artifact, deployed check, measured number) and which is fixture-only, with file:line; eleven read fully verified today and six read partial, and the line is the input `capability-effect-check` reads
