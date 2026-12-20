---
type: epic
title: "Every planning tree tells the truth about itself (spec-bmad-output-hygiene CAP-1..12)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-67, MARSHL-CAP-68, MARSHL-CAP-71, MARSHL-CAP-69, MARSHL-CAP-70, MARSHL-CAP-72, MARSHL-CAP-73, MARSHL-CAP-74]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every planning tree tells the truth about itself (spec-bmad-output-hygiene CAP-1..12)

## Description

**Retroactive, and closing a hole the Spec opened deliberately.** All twelve CAPs shipped
as PR #227 (`b0039075f8`, 2026-08-02, 147 files) plus two post-reopening additions, and
every CAP carries a dated `verified:` line from the 2026-09-11 sweep (PR #1226). No story
was ever written — **and that was a recorded decision, not an oversight**: the Spec's own
non-goal reads *"No new PRD, architecture, or epics chain for this cleanup itself"*, with
the memlog deciding to *"go straight from Spec to execution."* This epic closes exactly
that gap retroactively; no new implementation. Stories group the twelve CAPs by failure
mode rather than one-per-CAP, following how they actually landed.

The Spec's premise: *"Every station's planning tree should tell the truth about itself —
real content or an honest placeholder, never a templated fiction that happens to compile."*

## Outcome

Retroactive, and closing a hole the Spec opened deliberately.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 41` (ledger key `epic-41`: done).
