---
type: epic
title: "Tracked deferred-work entries get periodically re-verified against live code"
parent: initiative-pyforge-doctor
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Tracked deferred-work entries get periodically re-verified against live code

## Description

Decomposes `spec-deferred-work-resolution-sweep` CAP-1..8. A tracked ledger entry is a claim
about code truth *at authoring time* — nobody re-checks it once it lands. Proven valuable to
fix, exactly once, by hand, never made repeatable: PR #147 (2026-07-30) individually
re-verified 145 entries and found 12 already-resolved-but-still-open, 2 that got *worse*, 5
that understated scope, and 1 only verifiable by reading a different project's code. That gap
has since grown, not shrunk — three stations have never been verified once, and every entry
promoted since (including this session's) is unverified from day one. Full precedent evidence
in the Spec's own `precedent-2026-07-30-campaign.md` companion.

**Value delivered.** The fleet stops carrying stale `status: open` lines that actively hide
drift (in either direction) and cross-project fixes a per-project sweep structurally cannot
see, without requiring a human to re-run a six-week-old manual campaign by hand again.

## Outcome

Decomposes `spec-deferred-work-resolution-sweep` CAP-1..8.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 11` (ledger key `epic-11`: done).
