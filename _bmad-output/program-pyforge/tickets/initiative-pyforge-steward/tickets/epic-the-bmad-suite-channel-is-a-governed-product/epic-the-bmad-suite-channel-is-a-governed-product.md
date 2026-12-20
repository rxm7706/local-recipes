---
type: epic
title: "The bmad-suite channel is a governed product"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-21, STEWRD-CAP-22, STEWRD-CAP-23, STEWRD-CAP-24, STEWRD-CAP-62, STEWRD-CAP-63, STEWRD-CAP-64, STEWRD-CAP-65, STEWRD-CAP-66, STEWRD-CAP-78, STEWRD-CAP-79, STEWRD-CAP-80, STEWRD-CAP-103]
sources: []
companions: []
after: []
status: done
risk: low
---

# The bmad-suite channel is a governed product

## Description

**Spec binding.** Decomposes `spec-bmad-suite-channel-product` CAP-1..4 (Spec landed
2026-08-22 from `docs/dreams/bmad-suite-channel-product.md`; companion `install-matrix.md`
is the dual-path contract). STEWRD-CAP-25 (ambient drift) is doctor's — decomposed as doctor
Epic 15 the same day. Operator decisions locked at spec time: channel bmad-method
refreshed to 6.11.0 (executed 2026-08-22; conda-forge stays canonical), and the standing
always-refresh-outdated policy. **HARD boundaries:** wiring is per-module triage (WDS is
an explicit skip); publish credential-gated, before floor bumps; autotick output = 
reviewable PRs; dev recipes keep `X.Y.Z.dev0 @ sha` + G109 re-derivation.

## Outcome

Spec binding.

## Requirements

- STEWRD-CAP-21: Pipeline-truth report
- STEWRD-CAP-22: End-to-end advance
- STEWRD-CAP-23: Module wiring through the verb
- STEWRD-CAP-24: Dual-path contract
- STEWRD-CAP-62: Cluster bring-up + registry posture (→ Story 12.4)
- STEWRD-CAP-63: DB-GPT sidecar joins the chart (→ Story 12.5)
- STEWRD-CAP-64: Redis hardened, ephemeral kept (→ Story 12.6)
- STEWRD-CAP-65: Tier-3 attended verification (→ Story 12.7)
- STEWRD-CAP-66: dlt Projects V2 bridge (→ Story 12.8)
- STEWRD-CAP-78: Optional OCP smoke job
- STEWRD-CAP-79: Route and SCC proof
- STEWRD-CAP-80: Runner honesty
- STEWRD-CAP-103: Air-gap parity is a test, not a hope

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-21, STEWRD-CAP-22, STEWRD-CAP-23, STEWRD-CAP-24, STEWRD-CAP-62, STEWRD-CAP-63, STEWRD-CAP-64, STEWRD-CAP-65, STEWRD-CAP-66, STEWRD-CAP-78, STEWRD-CAP-79, STEWRD-CAP-80, STEWRD-CAP-103 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 15` (ledger key `epic-15`: done).
