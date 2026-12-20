---
type: epic
title: "Turn on what is built — mason's realization-gate and coverage residue"
parent: initiative-pyforge-mason
covers: [MASON-CAP-2]
sources: []
companions: []
after: []
status: done
risk: low
---

# Turn on what is built — mason's realization-gate and coverage residue

## Description

**Spec binding.** `spec-pyforge-mason` MASON-CAP-2 (the `recipe` verb family) + MASON-CAP-5 (graceful
degradation), plus the ungated-surface and under-covered-guard residue the same pass found
(`spec-packaging-factory`, `spec-pixi-container-image`). Minted 2026-09-09 from the operator's fleet-readiness ruling
(`fleet-readiness-decision-batch-2026-09-09.md` § 2.3 **C6**, evidence row mason-B5): mason is one
of the twelve `done`-but-not-in-effect capabilities the pass found, and C6 places the effect story
on the **owning station's** epics with steward Epic 49 carrying only an index row. The gap is
concrete and dual: `mason doctor` in mason's own pixi env reports
`cfe_import_floor_satisfied: False`, `cfe_import_floor_missing: ('truststore', 'conda-forge-metadata')`
and **`unavailable_verbs: ('recipe',)`**, because `[feature.pyforge-mason.dependencies]`
(`pixi.toml:281-283`) declares neither floor dependency while `cfe.py:180-186`'s `CFE_IMPORT_FLOOR`
requires both — and nothing in the estate invokes `mason recipe` / `mason package` /
`mason environment` (one comment at `pixi.toml:797`, zero call sites; all recipe work still routes
through `pixi run -e local-recipes recipe-build`). Story 49.2's effect check applies: **a caller
outside its own test file.**

**Scope widened 2026-09-09** beyond the `recipe` verb family to the pass's two other
mason-owned *coverage* gaps, because both are the same shape — something built, and nothing
watching it: **16.3** (mason's 46-tool MCP surface is ungated for CLI⇄tool parity while marshal's
is gated) and **16.4** (the Containerfile convention guard enumerates three of four files).
16.4 belongs by subject to **Epic 8** (`spec-pixi-container-image`, Story 8.1 "The convention is
written and guarded"), and is carried **here** deliberately: `epic-8` reads `done` in the tracked
ledger, and hanging a `backlog` story off it would flip that rollup and misreport a genuinely
completed epic across the fleet picture. Recorded so the subject-vs-home split is not read as a
mis-file.

## Outcome

Spec binding.

## Requirements

- MASON-CAP-2: `mason recipe`: the lifecycle, as a product face

## Done when

- Every story of this epic is done and requirements MASON-CAP-2 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 16` (ledger key `epic-16`: done).
