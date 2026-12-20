---
title: 'The layers are enabled on factory dispatch'
type: feature
ticket: 2
created: '2026-09-09'
status: done
review_loop_iteration: 0
followup_review_recommended: false
difficulty: medium
baseline_revision: '78fc2be72b980c64725efdb6764e1f74e57d7e32'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/specs/spec-marshal-token-economy/SPEC.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/specs/spec-marshal-token-economy/integration-layers.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/reviews/token-economy-benchmark-2026-09-09.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-token-economy-in-effect/tickets/story-measurement-first-the-benchmark-artifact-with-re-plan.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Epic 28 built the token-economy layer plumbing (MARSHL-CAP-174 composition site,
MARSHL-CAP-175 wire wrap, Genesis kit seeding), and Story 33.1 wired real savings getters plus an
off-leg benchmark — but no `[context]` block exists anywhere, so every layer stays off on
`factory dispatch` and the on-leg comparison against 33.1's artifact cannot run.

**Approach:** Declare all five layers enabled in `marshal-policy.toml`, prove
`resolve_context_layers` and `factory dispatch` resolve them from that single composition
site, extend the committed benchmark artifact with the on-leg (layers-on) record against
33.1's off-leg baseline, and add regression tests on the real tracked policy file.

## Boundaries & Constraints

**Always:** The on-leg is recorded against 33.1's artifact — not asserted without reference.
Any layer that degrades reports a named reason via `resolve_wire_wrap`'s existing degrade
path, never silent skip. Savings getters return 33.1's real shapes (measured int or named
unavailable reason, never `None`). Write under `_bmad-output/projects/pyforge-marshal/`
literally; `BMAD_ACTIVE_PROJECT=pyforge-marshal` only.

**Never:** Do not enable layers on `factory spin` (Story 33.3). Do not fold
`read_repo_policy_defaults()` into spin (33.3). Do not run a live fan-out wave (33.8). Do
not change verdict/gate/reviewer behavior — layers-on must be equivalence-safe with the
off-leg contract.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| All layers declared on | `[context]` block with five layers `enabled = true` in marshal-policy.toml | `resolve_context_layers` returns all five enabled; dispatch journals the same payload | No error expected |
| Wire store uncreatable | wire layer on but store dir not writable | `resolve_wire_wrap` returns `applied=False` with named reason; dispatch still launches unwrapped | Degrade path, never silent skip |
| Kit items for enabled layers | structure-graph and output layers on | `marshal seed kit` gates caveman-skill and codegraph-index items on those layers | Missing kit surfaces as seed check finding, not crash |
| Benchmark on-leg | layers-on dispatch context matches off-leg equivalence preconditions | benchmark artifact gains an on-leg section referencing 33.1 off-leg rows | void if equivalence fails |

</intent-contract>

## Code Map

- `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml` — add `[context]` tables for all five layers (before `model_tier_map`; TOML table-scoping rule)
- `core/policy.py:1845-1877` — `resolve_context_layers` single composition site both engines call
- `cli/dispatch.py:310-332` — `_compose_policy` reads marshal-policy.toml; `:1416` resolves context payload
- `adapters/harness_bmadbuild.py:235` — `_resolve_wire_wrap` consumes wire layer from same payload
- `cli/seed.py:224-253` — `resolve_context_layers` at seed boundary; kit verb uses it
- `seed/verbs/kit.py` — provisions caveman-skill (output) and codegraph-index (structure-graph) when layers on
- `core/token_economy_benchmark.py` — on-leg artifact shaping; equivalence gate vs off-leg
- `planning-artifacts/reviews/token-economy-benchmark-2026-09-09.md` — 33.1 off-leg baseline to extend with on-leg
- `tests/unit/test_dispatch.py` — existing MARSHL-CAP-174/MARSHL-CAP-175 dispatch context tests; add real-policy regression
- `tests/unit/test_policy.py` — compose/render regression on tracked marshal-policy.toml

## Tasks & Acceptance

**Execution:**
- `planning-artifacts/marshal-policy.toml` — declare `[context."wire"|"output"|"structure-graph"|"derived-context"|"planning-graph"]` each with `enabled = true`; place before `model_tier_map` with Story 33.2 comment
- `tests/unit/test_policy.py` — regression: real marshal-policy.toml composes cleanly and `resolve_context_layers` enables all five layers
- `tests/unit/test_dispatch.py` — regression: `_compose_policy("pyforge-marshal")` on real repo resolves all five layers enabled in dispatch context payload
- `planning-artifacts/reviews/token-economy-benchmark-2026-09-09.md` — append on-leg section (layers on, references off-leg per-layer rows from 33.1)
- `planning-artifacts/sprint-status-ledger.yaml` — flip `33-2-the-layers-are-enabled-on-factory-dispatch` to `done` via sprint-ledger-sync

**Acceptance Criteria:**
- Given no `[context]` block existed and MARSHL-CAP-174's absent-block contract held, when the block is declared in marshal-policy.toml and a story dispatches, then all five layers resolve enabled on the factory dispatch path via `resolve_context_layers`
- Given Story 33.1's off-leg artifact, when the on-leg is recorded, then the benchmark review names layers mode `on`, references the off-leg rows, and documents per-layer on-leg state
- Given output and structure-graph layers are on, when `resolve_context_layers` is read at the seed boundary, then kit gating sees those layers enabled (caveman-skill and codegraph-index eligible)
- Given wire layer is on but its store is uncreatable, when dispatch launches, then `resolve_wire_wrap` degrades with a named reason rather than silently skipping

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test -k "context_layers or marshal_policy_declares"` — expected: pass (new regression tests)
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: full suite green
- `pixi run -e local-recipes sprint-ledger-sync -- --project pyforge-marshal --repair-feed` — expected: 33-2 status synced

**Manual checks:**
- `planning-artifacts/reviews/token-economy-benchmark-2026-09-09.md` contains both off-leg (33.1) and on-leg (33.2) sections

## Spec Change Log

## Review Triage Log

### 2026-09-09 — Review pass
- verdicts: 1 finding — high 0, medium 0, low 1, false 0, maybe-false 0
- findings:
  - `[low]` `[patch]` `test_run_dispatch_surfaces_the_context_payload` read tracked marshal-policy.toml after Story 33.2 enablement — monkeypatched layers-off composition to preserve Story 28.1 absent-block regression

## Auto Run Result

**Summary:** Enabled all five token-economy `[context]` layers in tracked
`marshal-policy.toml` for factory dispatch (Story 33.2 / MARSHL-CAP-174). Added regression tests on
the real policy file and dispatch composition site; extended the token-economy benchmark
artifact with the on-leg (layers-on) section referencing 33.1's off-leg baseline; fixed
Story 28.1 dispatch context test to pin layers-off explicitly.

**Files changed:**
- `planning-artifacts/marshal-policy.toml` — `[context]` tables for wire, output, structure-graph, derived-context, planning-graph
- `planning-artifacts/reviews/token-economy-benchmark-2026-09-09.md` — on-leg section vs 33.1 off-leg
- `planning-artifacts/specs/spec-33-2-the-layers-are-enabled-on-factory-dispatch.md` — story spec (this file)
- `planning-artifacts/sprint-status-ledger.yaml` — 33-2 → done
- `tests/unit/test_policy.py` — real-policy all-layers-enabled regression
- `tests/unit/test_dispatch.py` — real `_compose_policy` regression + Story 28.1 test fix

**Review:** 1 patch applied (low). 0 deferred.

**followup_review_recommended:** false

**Verification:**
- `pixi run -e pyforge-marshal pyforge-marshal-test` — PASS (7563 tests)
- `pixi run -e local-recipes sprint-ledger-sync -- --project marshal` — skipped (no Tier-3 feed in dispatch worktree); ledger updated directly

**Residual risks:** Measured token delta still requires `marshal seed kit` deployment plus a completed `1-1-marshal-conformance-smoke` harness run; per-layer rows remain named unavailable reasons until kit artifacts exist in a loop home.

## Criteria from v6 epics.md (Story 33.2)

**Type:** feature • **Effort:** S • **Deps:** S-33.1 • **FR/AD:** spec-marshal-token-economy CAP-1, CAP-2, CAP-5, CAP-6
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml` (the `[context]` block), `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/harness_profile.py`, `adapters/harness_bmadbuild.py`, `cli/dispatch.py`, `seed/verbs/kit.py`, `tests/unit/**`
**Given** `resolve_context_layers` is the single composition site both adapters call, `resolve_wire_wrap` is imported in exactly one place (`adapters/harness_bmadbuild.py:50`, used at `:235`), and MARSHL-CAP-174's contract makes an absent `[context]` block mean every layer off — and no block exists anywhere **When** the block is declared in **`marshal-policy.toml`** (the per-project file both engines read, per `DW-FU-28-2-3`), `marshal seed kit` runs to deploy the caveman skill and the codegraph index, and a dispatched story launches under it **Then** all five layers act on the `factory dispatch` path — output, structure-graph, wire, derived-context and planning-graph — the journal's savings block carries 33.1's real numbers, and the story's verdict, gate results and reviewer engagement are unchanged from the off-leg
**And** the on-leg is recorded against 33.1's artifact rather than asserted, and any layer that degrades is reported with a named reason (`resolve_wire_wrap`'s existing degrade path), never silently skipped

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-175`. Restored: `MARSHL-CAP-175` from `archive-v6/epics.md` line 5242 (Story 33.2's `**FR/AD:**` line: `CAP-2`).
