---
type: epic
title: "The bmad-suite metapackage (spec-bmad-suite-metapackage)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-40, STEWRD-CAP-41, STEWRD-CAP-42, STEWRD-CAP-43]
sources: []
companions: []
after: []
status: done
risk: low
---

# The bmad-suite metapackage (spec-bmad-suite-metapackage)

## Description

**Retroactive decomposition.** suite:CAP-1/2/3 landed on main 2026-09-01
(manifest, metapackage recipe, CFE generator, local build, channel publish);
chain-completeness had flagged the Spec as undecomposed. suite:CAP-4 (optional
``feature.bmad-suite-full`` pixi pin) remains backlog. This epic is also the
decomposition of `spec-bmad-suite-channel-product` suite:CAP-6 (suite metapackage,
added to that Spec 2026-09-01), whose own text points here — cited so the
chain-completeness window for the channel-product Spec sees it.

## Outcome

Retroactive decomposition.

## Requirements

- STEWRD-CAP-40: Canonical suite manifest
- STEWRD-CAP-41: Metapackage recipe
- STEWRD-CAP-42: Generator / refresh command
- STEWRD-CAP-43: Channel publish + pixi feature (optional follow-on)

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-40, STEWRD-CAP-41, STEWRD-CAP-42, STEWRD-CAP-43 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 39` (ledger key `epic-39`: done).
