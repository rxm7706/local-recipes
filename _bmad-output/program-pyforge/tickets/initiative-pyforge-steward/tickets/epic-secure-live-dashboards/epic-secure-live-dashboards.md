---
type: epic
title: "Secure live dashboards"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-109, STEWRD-CAP-110, STEWRD-CAP-111, STEWRD-CAP-112, STEWRD-CAP-113, STEWRD-CAP-114, STEWRD-CAP-115, STEWRD-CAP-116]
sources: []
companions: []
after: []
status: done
risk: low
---

# Secure live dashboards

## Description

**Value delivered.** The reusable role-based live-dashboard pattern of
`spec-secure-live-dashboards` (ready, 8 CAPs, architecture final 2026-08-09): identity at the
ASGI boundary, declared row-isolation, role-built navigation, a see-what-was-seen audit
trail, server-gated export, a shipped perimeter, non-vacuous proof tests, and hosted-or-static
without a fork. Atlas's Vizro board is the first adopter, not the subject. ASGI stack ships as
the `pyforge-steward[dashboard]` **optional extra** per uc:AD-1 — never a base
dependency.

> **Operator override, recorded 2026-08-10 (in-session, "steward secure-dashboard").** The
> registry's revisit condition for this Spec was *"Epic 8 completes"* — Epic 8 is **1/5** at
> authoring (8-1 done; 8-2/8-3 dispatchable; 8-4/8-5 blocked NEEDS-RESPEC). The concern was
> raised and the operator directed decomposition anyway. Consequence to schedule around: a
> steward run will interleave Epic 8's remainder with this epic; nothing here depends on
> Epic 8, so the interleave is a throughput choice, not a correctness risk.

**Companion binding.** The Spec's `ARCHITECTURE-SPINE` companion is the build contract:
AD-1 (optional extra), **AD-4** (refuse to start when identity headers arrive from outside
declared ingress), **AD-5** (no role-filtered dataset in the shared cache), **AD-6**
(API shape enforces filter-then-search), **AD-7** (retention declared, no default,
deployment refused without it), **sld:AD-11/sld:AD-12** (per-message isolation), **sld:AD-14** (SQLite
dev / Postgres deploy). Each is cited by the story that owns it — an earlier draft cited
only AD-1 and was refused on review.

## Outcome

Value delivered.

## Requirements

- STEWRD-CAP-109: identity and role arrive from the request; the pattern authenticates no one
- STEWRD-CAP-110: row-level isolation is declared, not implemented, by the adopter
- STEWRD-CAP-111: an unauthorized page is absent, not hidden
- STEWRD-CAP-112: the audit trail records what was seen, not merely that something happened
- STEWRD-CAP-113: export is gated server-side, and may be encrypted
- STEWRD-CAP-114: the deployment perimeter ships with the pattern
- STEWRD-CAP-115: the security boundaries are proven by tests that cannot pass vacuously
- STEWRD-CAP-116: the same dashboard definition ships hosted or static, without a fork

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-109, STEWRD-CAP-110, STEWRD-CAP-111, STEWRD-CAP-112, STEWRD-CAP-113, STEWRD-CAP-114, STEWRD-CAP-115, STEWRD-CAP-116 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 9` (ledger key `epic-9`: done).
