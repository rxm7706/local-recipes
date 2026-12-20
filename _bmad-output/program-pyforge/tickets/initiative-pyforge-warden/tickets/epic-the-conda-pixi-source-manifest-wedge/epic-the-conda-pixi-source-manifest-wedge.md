---
type: epic
title: "The conda/pixi source-manifest wedge"
parent: initiative-pyforge-warden
covers: [WARDEN-REQ-3, WARDEN-REQ-5, WARDEN-REQ-6, WARDEN-REQ-7, WARDEN-REQ-11, WARDEN-REQ-12, WARDEN-REQ-13, WARDEN-REQ-15, WARDEN-REQ-16, WARDEN-CAP-3, WARDEN-CAP-4, WARDEN-CAP-11]
sources: []
companions: []
after: []
status: done
risk: low
---

# The conda/pixi source-manifest wedge

## Description

Deliver the beachhead value: gate a conda/pixi **source** manifest that no incumbent parses. Registers conda+pixi extractors behind E1's interfaces; introduces the `indeterminate` producer + C0b + the differential-oracle.

## Outcome

Deliver the beachhead value: gate a conda/pixi source manifest that no incumbent parses.

## Requirements

- WARDEN-REQ-3 (FR-3): ← WARDEN-CAP-2: The tool can extract the declared dependency set from conda/pixi source manifests without a resolved/installed environment.
- WARDEN-REQ-5 (FR-5): ← WARDEN-CAP-2: The tool can evaluate recipe templating/selector constructs on a best-effort basis, producing a partial/degraded extraction (name-only-and-marked) rather than failing.
- WARDEN-REQ-6 (FR-6): ← WARDEN-CAP-3: The tool can, per manifest, distinguish "no dependencies present" from "dependencies present but not fully resolved."
- WARDEN-REQ-7 (FR-7): ← WARDEN-CAP-3: The tool can keep per-ecosystem attribution for a dependency appearing in multiple ecosystems and does not silently merge or dedup cross-ecosystem names *(full reconciliation deferred post-v1)*.
- WARDEN-REQ-11 (FR-11): ← WARDEN-CAP-11, WARDEN-CAP-4: The tool can operate against an offline/air-gapped vulnerability database, offline-by-default with no silent network egress, and record the vuln-data source + snapshot timestamp.
- WARDEN-REQ-12 (FR-12): ← WARDEN-CAP-11, WARDEN-CAP-4: The tool can detect a stale vulnerability database (past a threshold) and route the run to `indeterminate` (exit 1) with a typed staleness driver — never a confident "clean", never a silent 0 (aligned 2026-07-16 with NFR-S8 + C0; the same rule as KEV/EPSS feed absence under an active policy, FR36).
- WARDEN-REQ-13 (FR-13): ← WARDEN-CAP-4: The tool can classify a dependency whose version cannot be resolved as vulnerability-indeterminate — distinguishing a queryable range from a genuinely unresolved spec — never as scanned-clean; and for a mapped-but-unversioned dep it can flag whether the package carries any known critical CVE across any version (a risk surface + lock-nudge, not a dead coverage number). Guardrail: coverage improves only by resolving or name-level flagging — never by assuming a version. *(The `pypi_identity` predicate + bundled conda→pypi map that gate `vuln_matchable` prevent the silent `pytorch`→`torch` false-green — architecture Gap C.)*
- WARDEN-REQ-15 (FR-15): ← WARDEN-CAP-3: The tool can report coverage per axis — one distinct dimension per registered axis (v1: hygiene, vulnerability, license, currency), each with its own denominators and `resolution_depth`. *(Was "two distinct dimensions"; widened by the 2026-07-15 replan — the report's `axis` mechanism is an open string.)*
- WARDEN-REQ-16 (FR-16): ← WARDEN-CAP-3: The tool can render a partial-coverage result as a qualified verdict — the coverage qualifier is always stated, and the governing status follows the FR20 lattice (partial vuln coverage ⇒ ≥1 `indeterminate` component ⇒ status `indeterminate`, non-zero) — never an unqualified "clean." *(The earlier "clean at N%" phrasing predated `indeterminate` — corrected 2026-07-12.)*
- WARDEN-CAP-3: The tool shall let a consumer tell what was actually assessed from what was merely present.
- WARDEN-CAP-4: The tool shall assess every resolved component on each registered axis of trust, with a verdict that says which axis spoke.
- WARDEN-CAP-11: The tool shall let an air-gapped or firewalled fleet run the gate with no network at all, and know how fresh its data was.

## Done when

- Every story of this epic is done and requirements WARDEN-REQ-3, WARDEN-REQ-5, WARDEN-REQ-6, WARDEN-REQ-7, WARDEN-REQ-11, WARDEN-REQ-12, WARDEN-REQ-13, WARDEN-REQ-15, WARDEN-REQ-16 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 2` (ledger key `epic-2`: done).
- Retrospective: epic-the-conda-pixi-source-manifest-wedge-retrospective.md
