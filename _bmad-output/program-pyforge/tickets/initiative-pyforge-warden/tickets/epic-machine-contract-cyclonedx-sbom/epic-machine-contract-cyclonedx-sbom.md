---
type: epic
title: "Machine contract + CycloneDX SBOM"
parent: initiative-pyforge-warden
covers: [WARDEN-REQ-27, WARDEN-CAP-7]
sources: []
companions: []
after: []
status: done
risk: low
---

# Machine contract + CycloneDX SBOM

## Description

The CI pipeline / conda_forge_atlas consumes an honest SBOM. *(Schema-stability + pure-JSON hardening were dissolved into 1.1's conformance test + 1.8's renderer.)*

## Outcome

The CI pipeline / conda_forge_atlas consumes an honest SBOM.

## Requirements

- WARDEN-REQ-27 (FR-27): ← WARDEN-CAP-7: The tool can emit a CycloneDX SBOM with source-registry-correct package URLs and explicit self-declared partiality when coverage is incomplete.
- WARDEN-CAP-7: The tool shall let a pipeline or a downstream estate consume the run as data, not prose.

## Done when

- Every story of this epic is done and requirements WARDEN-REQ-27 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 4` (ledger key `epic-4`: done).
- Retrospective: epic-machine-contract-cyclonedx-sbom-retrospective.md
