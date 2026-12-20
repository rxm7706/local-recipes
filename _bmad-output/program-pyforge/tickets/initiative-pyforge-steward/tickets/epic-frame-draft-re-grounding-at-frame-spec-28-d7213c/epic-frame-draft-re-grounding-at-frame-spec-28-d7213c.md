---
type: epic
title: "Frame draft re-grounding at frame-spec#28 `d7213c1` / #29 `4596579` (spec-pyforge-steward CAP-6)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-6]
sources: []
companions: []
after: []
status: done
risk: low
---

# Frame draft re-grounding at frame-spec#28 `d7213c1` / #29 `4596579` (spec-pyforge-steward STEWRD-CAP-6)

## Description

Minted 2026-09-16 Dream-append-first from `docs/dreams/pyforge-steward.md` § *2026-09-16 — Frame
draft re-grounding*; Frames remain `spec-intelligence-hub` CAP-2's subject (Epic 53 shipped the
adoption 09-13/14). What changed upstream since our grounding, measured read-only: #28's 09-14
commit removes the draft's version number (examples read bare `type: frame`); #29 (81 commits)
adds the reference validator, composition fixtures, `--self-check`, and conformance profiles,
which §7 makes a MUST for every implementation. Upstream's own `validate_frame.py` at #29's head
passes our nine Frames 9/9. **No commits or comments to ot-ai repositories** — the
validator is fetched to a temp dir at a pinned SHA, never vendored. Not a gate: `frame-preflight`
and `frame-upstream-check` never join `detectors-ci`; Warden stays the sole PR verdict.

## Outcome

Minted 2026-09-16 Dream-append-first from `docs/dreams/pyforge-steward.md` § *2026-09-16 — Frame draft re-grounding*; Frames remain `spec-intelligence-hub` CAP-2's subject (Epic 53 shipped the adoption 09-13/14).

## Requirements

- STEWRD-CAP-6: Frame draft re-grounding: the estate claims conformance the way the draft now asks

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-6 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 64` (ledger key `epic-64`: done).
