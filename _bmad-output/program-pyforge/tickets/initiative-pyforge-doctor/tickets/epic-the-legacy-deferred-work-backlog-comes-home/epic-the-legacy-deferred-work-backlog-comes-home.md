---
type: epic
title: "The legacy deferred-work backlog comes home"
parent: initiative-pyforge-doctor
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The legacy deferred-work backlog comes home

## Description

> **CONFIRMED by the operator, 2026-08-15 (in-session)** — decomposes DOCTOR-CAP-38..7 of
> `spec-deferred-work-visibility`, added to that Spec the same day. Operator answered the
> Spec's Q5 (re-validate vs. decompose directly) with **decompose directly**: DOCTOR-CAP-35..3 are
> shipped and untouched, `ready` is already the status that means "decompose me", and
> flipping the whole Spec back to `draft` would assert the shipped half is unbuilt. Stories
> dispatch in order 8.1 → 8.2 → 8.3 → 8.4 on the next `marshal factory spin pyforge-doctor`.

**Value delivered.** Epic 7 stopped the bleeding — the emitter mints ids at defer time, the
detector sees anonymous entries, the pre-existing backlog is grandfathered. It did not clear
the backlog, and its own Story 7.2 said so ("Triage is explicitly a separate, later effort").
That backlog is still gitignored Tier-3, still one worktree teardown from gone. A 2026-08-15
by-hand fleet audit promoted 144 `tier3-only-deferral` findings plus ~72 more previously
invisible ones across 6 of 8 projects, shipped two real bugs doing it, and still left **72
entries** (`tier3-entry-unidentified`: marshal 30, steward 38, mason 2, herald 2). This epic
replaces that by-hand process with a tool that cannot ship those two bugs. Bounded and
shrinking, not an ongoing leak — everything still anonymous predates PR #396.

## Outcome

> CONFIRMED by the operator, 2026-08-15 (in-session) — decomposes DOCTOR-CAP-38..7 of > `spec-deferred-work-visibility`, added to that Spec the same day.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 8` (ledger key `epic-8`: done).
