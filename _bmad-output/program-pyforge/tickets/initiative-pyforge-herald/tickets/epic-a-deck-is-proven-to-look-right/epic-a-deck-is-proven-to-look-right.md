---
type: epic
title: "A deck is proven to look right"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-26, HERALD-CAP-27, HERALD-CAP-28]
sources: []
companions: []
after: []
status: done
risk: low
---

# A deck is proven to look right

## Description

**Value delivered.** Closes the recorded "render gates prove the page RUNS, never that it
LOOKS right" gap for Herald's entire deck pipeline: after this epic, one command against any
built deck yields a PNG per slide, a contact sheet, and a gate-id-keyed machine-readable
report — evidence a human or LLM reviewer actually looks at instead of trusting "the build
didn't crash." Decomposes `spec-deck-visual-qa`
(`planning-artifacts/specs/spec-deck-visual-qa/SPEC.md`).

**Decomposition choice: HERALD-CAP-28 stays its own story, first — not folded into HERALD-CAP-26.** The
report interface is the seam BOTH v1 gates and the three parked `.pptx`-contingent gates
(`check_xml`, `check_typst_safety`, `audit_overflow`) register into; folding it into the
render gate's story would make the placeholder scan (and every later gate) depend on that
gate's internals instead of an interface, and would leave HERALD-CAP-28's own success criterion — a
stub gate id added with zero schema change — unverifiable until story two. It is also where
the Spec's entrypoint-placement open question must be resolved before either gate has
anywhere to register. With the seam first, the two gate stories are independent (both dep
only S-14.1) and one-story-per-CAP holds cleanly.

**Spec constraints this epic must not lose:** report-only — the QA step never mutates deck
sources and never rebuilds; runs against Herald's EXISTING HTML/React pipeline with zero
dependency on the pptx Dreams (HERALD-CAP-28 only reserves the parked gates' slot in the report);
headless-only default; no new headless-browser dependency — playwright-python is already
pinned in the pixi envs.

## Outcome

Value delivered.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 14` (ledger key `epic-14`: done).
