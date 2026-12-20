---
title: 'Wave probe A (baseline drift script surface)'
status: done
surface: ["scripts/bmad_loop_baseline_drift_check.py"]
type: chore
ticket: 8
---

Minimal wave-probe spec for Story 33.8 — disjoint surface declaration only.

## Criteria from v6 epics.md (Story 33.8)

**Type:** feature • **Effort:** M • **Deps:** S-33.2 • **FR/AD:** spec-marshal-parallel-dispatch-fanout **CAP-6** (new) + CAP-1..5 (Story 28.16) • `DW-FU-28-2-2` • batch rows **C6**, **C10**
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py` (the new `dispatch.max_parallel` key; `:513`, `:1537-1551`), `cli/dispatch.py` (`:1010-1027` `resolve_max_parallel` — named "_resolve_parallel_cap" at draft time, shipped under this name), `core/dispatch_fleet.py` (`:750-790`), `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml`, the marshal story specs that must declare a `surface:`, `tests/unit/test_wave_scheduler.py`
**Given** the wave scheduler, the narrowed conflict guard and the wave journal are all `done` and `max_parallel = 1` on all eight rendered loop homes, so **no live wave has ever run**; the cap falls back to bmad-loop's `scm.max_parallel`, so raising it also fires `_max_parallel_clamp_finding` whose text names *bmad_loop 0.9.0* — wrong context on the dispatch path; and MARSHL-CAP-16 auto-derives `policy_surface` to the whole station package tree when no `[epic_surfaces]` entry exists, so two same-station stories overlap **by construction** and `core/dispatch_fleet.py:786` refuses **When** `dispatch.max_parallel` is minted as its own policy key, the clamp advisory is scoped to the spin engine, and two `pyforge-marshal` story specs declare disjoint `surface:` fields **Then** those two stories land in **one live wave**, the wave journal records it, and the Dream's own § *Live proof required* gate is met by a real run rather than a fixture
**And** `DW-FU-28-2-2` is closed in the same story — `headroom wrap` defaults to proxy port 8787 and attaches to a running proxy instead of starting a second, so two concurrent wrapped dispatches share the first launcher's CCR store; the station-in-flight guard made this rare per station and does nothing for exactly the fleet-parallel case this story creates

## Prior builds

### spec-33-8-the-first-live-fan-out-wave-on-a-real-dispatch-max-parallel-key.md

Minimal wave-probe spec for Story 33.8 — disjoint surface declaration only.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `052d259a51` (2026-09-10, "Merge pull request #1107 from rxm7706/dispatch/pyforge-marshal/33.8"). Ledger row `33-8-the-first-live-fan-out-wave-on-a-real-dispatch-max-parallel-key: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/specs/spec-33-8-the-first-live-fan-out-wave-on-a-real-dispatch-max_parallel-key.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-token-economy-in-effect/tickets/story-the-first-live-fan-out-wave-on-a-real-dispatch-m-plan.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/specs/spec-33-9-wave-probe-b.md`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadbuild.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/config.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/harness_profile.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/claude.toml`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/schemas/policy.json`, `src/shared/packages/pyforge-marshal/tests/unit/test_cli.py` (+4 more)
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `backlog` → `done` (ledger row `33-8-the-first-live-fan-out-wave-on-a-real-dispatch-max-parallel-key: done`).
- `## Auto Run Result` reconstructed from git (none survived).
