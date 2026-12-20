---
type: epic
title: "CFE's tests never ask GitHub whether a recipe maintainer exists (spec-pyforge-mason CAP-34)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-34, MASON-REQ-56]
sources: []
companions: []
after: []
status: done
risk: low
---

# CFE's tests never ask GitHub whether a recipe maintainer exists (spec-pyforge-mason MASON-CAP-34)

## Description

Minted 2026-10-02 from the station Dream's entry of the same name, at the operator's request to chain the defects found
landing Phase 2. The same class as Epic 24: a CFE test whose verdict depends on its environment rather than the code.
**HARD boundaries:**
- The story goes through `conda-forge-expert` (Rule 1).
- Its code, tests, `CHANGELOG.md` entry and version carriers land in one `retro(cfe):` commit (Rule 2).
- It changes no runtime behaviour: CFE's validator keeps calling conda-smithy's real lint.
- It touches no `src/shared/packages/pyforge-mason/`, `pixi.toml`, `pixi.lock` or `recipes/**` file.
- 26.1 is a fix and carries no flag (`spec-feature-flag-governance` FTFLAG-CAP-1, Q1).

Story 26.2 (2026-10-22) extends the epic to the two other network reads conda-smithy's lint makes, under the same
boundaries.

## Outcome

Minted 2026-10-02 from the station Dream's entry of the same name, at the operator's request to chain the defects found landing Phase 2.

## Requirements

- MASON-CAP-34: The CFE host-gate tests give the same verdict in any developer shell
- MASON-REQ-56 (FR-56): The CFE host-gate tests shall give the same verdict whichever mirror or tool environment variables a developer's shell exports. ← MASON-CAP-34

## Done when

- Every story of this epic is done and requirements MASON-CAP-34 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 26` (ledger key `epic-26`: done).
