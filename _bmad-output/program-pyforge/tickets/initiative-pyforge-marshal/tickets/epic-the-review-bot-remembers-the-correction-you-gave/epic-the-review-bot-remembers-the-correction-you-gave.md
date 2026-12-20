---
type: epic
title: "The review bot remembers the correction you gave two weeks ago (spec-marshal-recall-in-the-loop CAP-1..4)"
parent: initiative-pyforge-marshal
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The review bot remembers the correction you gave two weeks ago (spec-marshal-recall-in-the-loop CAP-1..4)

## Description

Minted 2026-09-18 from `spec-marshal-recall-in-the-loop` (`fold-exemption: cross-station-seam` —
sits at the marshal loop-orchestration / scribe memory-ownership seam by design, mirroring
`spec-pyforge-core`'s own precedent; not folded into this station's own `spec-pyforge-marshal`
chain). Named directly from "Towards Self-Driving Codebases" (blog.detail.dev): "the code review
bot needs to be aware of the correction you issued to the agent... two weeks ago." Scribe's
`recall`/`capture` primitive is real and shipped; the gap is propagation, not capture — neither
`bmad-loop`'s dev pass nor its review pass currently queries it before starting.

**Story-minting resolves three of the Spec's four Open Questions, each named below where it
applies** (the fourth — reverse-direction auto-capture from a review finding back into scribe —
stays explicitly out of scope, a separate future capability if pursued, per the Spec's own note).

**Folded 2026-10-11** (operator ruling "Fold into pyforge-marshal (Recommended)"): `spec-pyforge-marshal`
MARSHL-CAP-288..MARSHL-CAP-291 carry this epic's four capabilities in order, and the satellite Spec is a pointer. The operator's
2026-10-11 ruling "Mint a wiring story (Recommended)" replaces Story 47.1's answer to Open Question 2: the single-story
dispatch session runs the recall fold too. The live wiring these four stories left open (`DW-marshal-47-2`,
`DW-marshal-47-3`) is Epic 93.

## Outcome

Minted 2026-09-18 from `spec-marshal-recall-in-the-loop` (`fold-exemption: cross-station-seam` — sits at the marshal loop-orchestration / scribe memory-ownership seam by design, mirroring `spec-pyforge-core`'s own precedent; not folded into this station's own `spec-pyforge-marshal` chain).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 47` (ledger key `epic-47`: done).
