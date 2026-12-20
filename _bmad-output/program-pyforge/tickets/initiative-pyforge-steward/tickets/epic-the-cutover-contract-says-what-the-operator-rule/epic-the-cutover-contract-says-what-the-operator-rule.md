---
type: epic
title: "The cutover contract says what the operator ruled on 2026-11-10 (spec-python-foundry-cutover fnd:CAP-2..5 fnd:CAP-8 fnd:CAP-9 fnd:CAP-11 fnd:CAP-14 / spec-foundry-regenerate-not-fold fnr:CAP-1..5 / spec-foundry-capability-ledger fcl:CAP-1..3)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-6, STEWRD-CAP-53, CAPBLT-CAP-1, CAPBLT-CAP-3, REGEN-CAP-1, REGEN-CAP-2, REGEN-CAP-3, REGEN-CAP-4, CUTOVR-CAP-11]
sources: []
companions: []
after: []
status: done
risk: low
---

# The cutover contract says what the operator ruled on 2026-11-10 (spec-python-foundry-cutover fnd:CUTOVR-CAP-2..5 fnd:CUTOVR-CAP-8 fnd:CUTOVR-CAP-9 fnd:CUTOVR-CAP-11 fnd:CUTOVR-CAP-14 / spec-foundry-regenerate-not-fold fnr:REGEN-CAP-1..5 / spec-foundry-capability-ledger fcl:CAPBLT-CAP-1..3)

## Description

Minted 2026-11-10 from the Realization-log entries of that date on `docs/dreams/pyforge-unifying-strategy.md` (the operator's four rulings after the cutover-readiness audit, the addendum and the second addendum, "Accept all, run mint") and the steward Dream's 2026-11-10 section. At mint the three cutover Specs took one memlog entry per amended capability and one re-derive of the CAP text (anchored script render, both self-validate passes logged). These stories carry the rest: the markers, companions and remaining wording of the three Specs, the spine's cutover satellite, Epic 44's text and bindings, the chain standard, the nine Frames and the case list. Planning and governance text plus one meta-test; no FR (the Epic 44, 54 and 67 precedent). The flip rule is decided: the operator flips `pyforge.cutover_root` by hand, with no loop running, once the Launch slice is proven; nothing flips it automatically.

## Outcome

Minted 2026-11-10 from the Realization-log entries of that date on `docs/dreams/pyforge-unifying-strategy.md` (the operator's four rulings after the cutover-readiness audit, the addendum and the second addendum, "Accept all, run mint") and the steward Dream's 2026-11-10 section.

## Requirements

- STEWRD-CAP-6: Frame draft re-grounding: the estate claims conformance the way the draft now asks
- STEWRD-CAP-53: Frames as first-class
- CAPBLT-CAP-1: The operator shall classify every live capability as `rebuild`, `retire`, `A-only` or `B-only` in one tracked file, each mode by written rule.
- CAPBLT-CAP-3: A `verified-in-foundry` claim shall name a case, since it is meaningless without one.
- REGEN-CAP-1: The operator shall freeze a small archived suite that serves as the A/B case list for the foundry kernel and the Launch slice's oracle.
- REGEN-CAP-2: Foundry shall gain `station_port`, hooks and the cutover-root reader as a new leaf under `src/packages/`, rebuilt from Dream plus memlog and the re-derived Spec.
- REGEN-CAP-3: `pyforge steward` shall exist in foundry as an engine regenerated from Dream plus memlog and the re-derived Spec, with CLI and MCP.
- REGEN-CAP-4: `pyforge marshal` cursor-native dispatch shall exist in foundry as an engine regenerated from Dream plus memlog and the re-derived Spec, with CLI and MCP.
- CUTOVR-CAP-11: The operator shall regenerate `pyforge-core`, steward and marshal in foundry from Dream plus memlog and the re-derived Spec, against a thin archived-test oracle.

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-6, STEWRD-CAP-53 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 120` (ledger key `epic-120`: done).
