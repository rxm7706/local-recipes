---
type: epic
title: "A promotion gate that has seen what it ships"
parent: initiative-pyforge-warden
covers: [WARDEN-CAP-18, WARDEN-CAP-19, WARDEN-CAP-20, WARDEN-CAP-21, WARDEN-CAP-22, WARDEN-REQ-48, WARDEN-REQ-49]
sources: []
companions: []
after: []
status: done
risk: low
---

# A promotion gate that has seen what it ships

## Description

**Spec binding.** Decomposes `spec-golden-path-conda-blind-spot` CAP-1..5 (Dream
`docs/dreams/golden-path-conda-blind-spot.md`; Spec flipped `draft` → `ready` 2026-09-09
when the operator answered all five open questions — fleet readiness decision batch
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/research/fleet-readiness-decision-batch-2026-09-09.md`
§ 2.3 C9). **The five answers are baked into the ACs below; they are not story-time
decisions any more.** Reuse the two already-accepted designs — `spec-2-1`'s
verified-confidence conda→pypi map and the Story 1.4 OSV-DB decision record
(`planning-artifacts/osv-db-offline-provisioning-decision.md`) — and do not re-derive
matching or staleness semantics. **HARD boundary, unchanged:** Warden's verdict stays the
sole PR/promotion verdict; nothing here mints a second one, and the deploy verifier's
clean-only gate is never relaxed to make deploy pass.

**Story 12.1 is minted first, ahead of the CAPs it protects.** WARDEN-CAP-22's behaviour is already
true on `main` (`scripts/platform-deploy-verify-promotion.py:31`, shipped 2026-09-04 in
`1016f4e763`) but has **no regression guard**: no test file anywhere references that script
— only `.github/workflows/platform-ci.yml`, `.github/workflows/platform-deploy.yml` and
`scripts/platform-ci-local.sh`. It is currently the only thing making the deploy pipeline
fail-closed, and it is three unprotected lines.

## Outcome

Spec binding.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 12` (ledger key `epic-12`: done).
