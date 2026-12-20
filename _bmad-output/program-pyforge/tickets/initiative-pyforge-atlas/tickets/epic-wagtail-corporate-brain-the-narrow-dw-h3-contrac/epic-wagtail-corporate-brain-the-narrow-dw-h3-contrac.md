---
type: epic
title: "Wagtail corporate brain — the narrow DW-H3 contract"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-58, ATLAS-CAP-60]
sources: []
companions: []
after: []
status: done
risk: low
---

# Wagtail corporate brain — the narrow DW-H3 contract

## Description

Decomposes **`spec-wagtail-corporate-brain`**
(`planning-artifacts/specs/spec-wagtail-corporate-brain/SPEC.md`, ATLAS-CAP-58..ATLAS-CAP-60).

**Value delivered.** The shipped `LaSuiteClient`/`WikiSyncer` (Story 9.3) stops waiting
on an improvised server: the minimal live Wagtail/La Suite instance is DEFINED against
the client's frozen contract and rehearsed locally, so the separately-scheduled ATTENDED
bring-up (deferred-work ledger DW-H3) runs against a contract instead of improvising one.
The attended event itself is explicitly OUT of the loop's scope — these stories build
everything up to it; DW-H3 flips to closed only when that session later runs and passes,
citing the spec. `factory/lasuite.py` stays a read-only contract surface throughout
(AC-2: no HTTP client enters package code).

## Outcome

Decomposes `spec-wagtail-corporate-brain` (`planning-artifacts/specs/spec-wagtail-corporate-brain/SPEC.md`, ATLAS-CAP-58..ATLAS-CAP-60).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 15` (ledger key `epic-15`: done).
