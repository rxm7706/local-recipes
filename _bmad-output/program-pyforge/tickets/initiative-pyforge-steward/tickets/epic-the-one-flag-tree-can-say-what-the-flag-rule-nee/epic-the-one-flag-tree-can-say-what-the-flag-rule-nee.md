---
type: epic
title: "The one flag tree can say what the flag rule needs (spec-feature-flag-governance CAP-5)"
parent: initiative-pyforge-steward
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The one flag tree can say what the flag rule needs (spec-feature-flag-governance FTFLAG-CAP-5)

## Description

Minted 2026-09-28 (night) from `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` (the Guild's Spec, `ready`, rule date
2026-09-28), whose *Who does the work* table gives STEWRD-CAP-5 to steward. Every story below binds to a CAP on a Spec that lives
in `docs/governance/`, not in this project's `specs/` tree, so these citations are where its steward stories are
enumerated — the same relay doctor Epic 24 uses for `spec-coverage-gate-independence` GATCOV-CAP-1..3, with no station CAP and no
station FR minted. The Guild's gate (STEWRD-CAP-2, doctor's) reads what these stories put in the tree; per-environment values are
the prerequisite of its "default per environment" check. A station CLI's flag reader, `pyforge.core.flags.read_boolean`,
arrives with Story 75.1, its home by coordinator ruling (2026-09-28), as the fleet-wide contract. It takes the
`pyforge.core.cutover_root` shape (Story 44.12's precedent); `spec-pyforge-core` co-governs the path and is reconciled,
not blocked. Story 76.1 makes it read the per-environment rendered tree (hence `Deps: S-75.1`), and Story 76.3 routes it
through OpenFeature; neither changes its signature or OFF/absent semantics. Story 76.4 (added 2026-09-28, night, by
operator ruling) is Q4's removal story for the demo flag `pyforge.three_surfaces`; it runs after 76.2 (`Deps: S-76.2`).
All four stories are `flag-exempt: flag-infrastructure`.
**HARD boundaries:** one tree, one provider, no egress (canopy:AD-11, amended 2026-09-28 for value-only overlays); no flagd
daemon, no hosted flag service, no environment variable as a provider; no targeting rules (Q5); the Guild Spec and its
memlog are not edited here; `src/platform/` never imports `pyforge.*`, and station code reads flags only through
`pyforge.core` or `django_pyforge.flags`.

## Outcome

Minted 2026-09-28 (night) from `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` (the Guild's Spec, `ready`, rule date 2026-09-28), whose *Who does the work* table gives STEWRD-CAP-5 to steward.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 76` (ledger key `epic-76`: done).
