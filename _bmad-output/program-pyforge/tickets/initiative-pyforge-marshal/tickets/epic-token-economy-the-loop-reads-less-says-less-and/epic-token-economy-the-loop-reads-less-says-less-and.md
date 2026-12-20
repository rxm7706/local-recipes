---
type: epic
title: "Token economy — the loop reads less, says less, and re-learns nothing"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-175, MARSHL-CAP-176, MARSHL-CAP-177, MARSHL-CAP-180, MARSHL-CAP-182, MARSHL-CAP-181, MARSHL-CAP-183, MARSHL-CAP-186, MARSHL-CAP-184, MARSHL-CAP-185, MARSHL-CAP-188, MARSHL-CAP-198, MARSHL-CAP-199, MARSHL-CAP-200, MARSHL-CAP-148, MARSHL-CAP-149, MARSHL-CAP-150, MARSHL-CAP-151, MARSHL-CAP-135, MARSHL-CAP-136, MARSHL-CAP-138, MARSHL-CAP-139, MARSHL-CAP-140]
sources: []
companions: []
after: []
status: done
risk: low
---

# Token economy — the loop reads less, says less, and re-learns nothing

## Description

Decomposes `spec-marshal-token-economy` (CAP-1..CAP-17; CAP-11/CAP-12 added 2026-08-30
from the operator's model/cost catalog — Stories 28.10/28.11; MARSHL-CAP-187/MARSHL-CAP-188 added
2026-08-31 from a live dispatch-ordering/retry incident — Stories 28.12/28.13; MARSHL-CAP-189/
MARSHL-CAP-190 added 2026-08-31 from the same incident's landing — Stories 28.14/28.15; Dream:
`docs/dreams/marshal-token-economy.md` + `docs/dreams/marshal-dependency-aware-dispatch.md`).
Addendum F (2026-09-01) — `spec-marshal-drain-self-resolution` CAP-1..6 / Stories
28.18–28.23 — is residual self-heal after 28.12–28.17 shipped.
Marshal owns spend *brakes* (E3 ceilings, idle
ladder, NFR-14 cache discipline, FR-51 tiering); this epic adds spend *shrinkage* as a
policy-rendered, Genesis-seeded, supervisor-metered context pipeline over five
already-packaged instruments (headroom-ai, caveman, codegraph, cocoindex, graphifyy).
Constraints binding every story (spec § Constraints): never compress the contract
(specs/ACs/verdicts/escalation), never break the provider prompt cache (prefix
byte-identical), reversible-or-absent (CCR), BSL boundary (`@caveman-ai/cli` stays out),
telemetry advisory only (no second gate), per-layer graceful degradation (an unavailable
instrument disables its layer with a named finding, never blocks a run — all five
instruments are pixi-ACTIVE since 2026-08-30 per `docs/dreams/pixi-candidate-currency.md`;
degradation now governs non-linux platforms — caveman/codegraph are linux-64-only — and
future regressions).

## Outcome

Decomposes `spec-marshal-token-economy` (CAP-1..CAP-17; CAP-11/CAP-12 added 2026-08-30 from the operator's model/cost catalog — Stories 28.10/28.11; MARSHL-CAP-187/MARSHL-CAP-188 added 2026-08-31 from a live dispatch-ordering/retry incident — Stories 28.12/28.13; MARSHL-CAP-189/ MARSHL-CAP-190 added 2026-08-31 from the same incident's landing — Stories 28.14/28.15; Dream: `docs/dreams/marshal-token-economy.md` + `docs/dreams/marshal-dependency-aware-dispatch.md`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 28` (ledger key `epic-28`: done).
