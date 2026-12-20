---
type: epic
title: "The atlas Spec says what is built, what is open and what is retired (spec-pyforge-atlas CAP-1, CAP-7, CAP-18..CAP-31, CAP-35, CAP-36, CAP-43..CAP-47, CAP-50..CAP-52, CAP-54..CAP-56, CAP-58..CAP-72)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-1, ATLAS-CAP-7, ATLAS-CAP-18, ATLAS-CAP-35, ATLAS-CAP-36, ATLAS-CAP-43, ATLAS-CAP-50, ATLAS-CAP-51, ATLAS-CAP-52, ATLAS-CAP-54, ATLAS-CAP-55, ATLAS-CAP-56, ATLAS-CAP-59, ATLAS-CAP-64, ATLAS-CAP-65, ATLAS-CAP-69, ATLAS-CAP-70, ATLAS-CAP-71, ATLAS-CAP-72, ATLAS-CAP-19, ATLAS-CAP-21, ATLAS-CAP-22, ATLAS-CAP-23, ATLAS-CAP-24, ATLAS-CAP-25, ATLAS-CAP-26, ATLAS-CAP-27, ATLAS-CAP-28, ATLAS-CAP-29, ATLAS-CAP-30, ATLAS-CAP-31]
sources: []
companions: []
after: []
status: done
risk: low
---

# The atlas Spec says what is built, what is open and what is retired (spec-pyforge-atlas ATLAS-CAP-1, ATLAS-CAP-7, ATLAS-CAP-18..ATLAS-CAP-31, ATLAS-CAP-35, ATLAS-CAP-36, ATLAS-CAP-43..ATLAS-CAP-47, ATLAS-CAP-50..ATLAS-CAP-52, ATLAS-CAP-54..ATLAS-CAP-56, ATLAS-CAP-58..ATLAS-CAP-72)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the operator's rulings of
2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the entry of that date and its two addenda:
"Accept all", "Retire both", "Accept all, run mint"). The cutover readiness audit at main `82a2b18828`
(`planning-artifacts/research/cutover-readiness-audit-2026-11-10.md`) read the Spec against the tree: fourteen
satellite capabilities read shipped with no code, ATLAS-CAP-44..ATLAS-CAP-47 read shipped for a runtime the operator retired on
2026-09-09, six read plain shipped although an attended half never ran or a story is blocked, eight read ready with
every story done, two carry no intent or success, and several count seven pipelines, cite companions that only exist
under `archive/` or name test paths that moved. A second root that reads these markers would rebuild what was retired
and trust a parity that was never signed. The Spec memlog logged each amendment on 2026-11-10; Story 46.1 renders the
markers and Story 46.2 the text. A chore epic: no CAP minted (ATLAS-CAP-73 is Epic 47's), no FR, no flag, no code. One of
the eight station units of the one cutover-readiness PR.
**HARD boundaries:**
- `SPEC.md` is never hand-edited: the 2026-11-10 memlog entries (plus a `correction` where the tree disagrees), then
  the anchor-asserting script render, both self-validate passes logged.
- No CAP id is renumbered, reused or removed; a retired capability keeps its text as history.
- Markers follow CHAIN-STANDARD § 4 as steward Story 120.3 amends it: `(retired <date>[: <reason>])`, and a qualifier
  after a semicolon (`not met: <clause>, DW-<id>`, `operator act open, DW-<id>`, `superseded by CAP-n`); there is no
  `(unbuilt)` token.
- Ledger modes are not written here: the capability ledger's owner (steward Epic 121) writes them.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the operator's rulings of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the entry of that date and its two addenda: "Accept all", "Retire both", "Accept all, run mint").

## Requirements

- ATLAS-CAP-1: the DAG is the orchestrator
- ATLAS-CAP-7: retirement earned by recorded parity, not asserted
- ATLAS-CAP-18: A platform engineer declares one Workspace root —
- ATLAS-CAP-35: The work ships as a new atlas Kedro
- ATLAS-CAP-36: Kedro self-containment (Phases A–B)
- ATLAS-CAP-43: Complete inventory export, zero deferred (Epic 23 closure)
- ATLAS-CAP-50: The deferred Vizro page inventory completes: the CIS
- ATLAS-CAP-51: the governed from-scratch run
- ATLAS-CAP-52: execution-ready handoffs
- ATLAS-CAP-54: tier classification
- ATLAS-CAP-55: operator surface
- ATLAS-CAP-56: fixed-source audit track
- ATLAS-CAP-59: a real httpx-backed `Opener` replaces the mock at the module's sole network seam
- ATLAS-CAP-64: a plain run fills every dataset a public source serves
- ATLAS-CAP-65: VCS and registry fetches cover the full universe, credentialed on opt-in
- ATLAS-CAP-69: the Vizro boards read the datasets the pipelines write
- ATLAS-CAP-70: kedro-skills guidance is adopted only after an audit against the architecture invariants
- ATLAS-CAP-71: the vscode-kedro adopt-or-defer decision is recorded
- ATLAS-CAP-72: every atlas component provisions from conda-forge through pixi on the 3.14 floor, air-gapped
- ATLAS-CAP-19: The Workspace shall produce one authoritative lock of native and Python packages, with derived exports, an offline bundle and host-scoped credentials (retired, never built)
- ATLAS-CAP-21: The Constitution shall classify every Mandate machine-readably as a Platform Invariant or a Domain Default, naming the clause a violation breaks (retired, never built)
- ATLAS-CAP-22: Every Package shall name a Trusted Committer, with a documented contribution path and enforced branch, commit and merge conventions (retired, never built)
- ATLAS-CAP-23: Every built artifact shall carry a versioned SBOM and a build-provenance attestation, gated on vulnerabilities through one schema-validated Compliance Report (retired, never built)
- ATLAS-CAP-24: Each Domain shall own Data Products layered Raw, Curated and Consumption, with enforced naming, metadata and schema contracts and one reference Domain (retired, never built)
- ATLAS-CAP-25: The platform shall offer each capability available with public network access in Air-Gap Mode, or declare why it cannot (retired, never built)
- ATLAS-CAP-26: The Workspace shall let a developer start, stop and inspect the local stack with single commands, and keep a stable task API (retired, never built)
- ATLAS-CAP-27: The OIDC-authenticated FastAPI endpoint shall check an uploaded `.xlsx` file in a WASI Preview 2 sandbox before any row reaches ingestion (retired, never built)
- ATLAS-CAP-28: `dbt-duckdb` shall transform Bronze into schema-declared Silver and Gold models, with column-level lineage and a failing `dbt test` blocking promotion (retired, never built)
- ATLAS-CAP-29: One W3C trace ID, minted at the browser or API boundary, shall correlate OTel spans and OpenLineage facets across every pipeline stage (retired, never built)
- ATLAS-CAP-30: An automated, non-hollow gate shall prove the WASI validation component reaches nothing beyond its WIT-declared surface, blocking denylisted imports (retired, never built)
- ATLAS-CAP-31: One Pixi toolchain shall build every artifact the pipeline needs, with one security context under Podman and OpenShift Restricted SCC (retired, never built)

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-1, ATLAS-CAP-7, ATLAS-CAP-18, ATLAS-CAP-35, ATLAS-CAP-36, ATLAS-CAP-43, ATLAS-CAP-50, ATLAS-CAP-51, ATLAS-CAP-52, ATLAS-CAP-54, ATLAS-CAP-55, ATLAS-CAP-56, ATLAS-CAP-59, ATLAS-CAP-64, ATLAS-CAP-65, ATLAS-CAP-69, ATLAS-CAP-70, ATLAS-CAP-71, ATLAS-CAP-72 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 46` (ledger key `epic-46`: done).
