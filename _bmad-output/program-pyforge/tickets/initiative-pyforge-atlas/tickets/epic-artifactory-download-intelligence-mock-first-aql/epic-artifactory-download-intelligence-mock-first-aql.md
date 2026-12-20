---
type: epic
title: "Artifactory download intelligence — mock-first AQL"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-32, ATLAS-CAP-33, ATLAS-CAP-34]
sources: []
companions: []
after: []
status: done
risk: low
---

# Artifactory download intelligence — mock-first AQL

## Description

Decomposes **`spec-artifactory-download-intelligence`**
(`planning-artifacts/specs/spec-artifactory-download-intelligence/SPEC.md`, ATLAS-CAP-32..ATLAS-CAP-35).

**Value delivered.** Atlas answers the org-specific question public crawls structurally
cannot: what THIS organization pulls from ITS OWN Artifactory, and which pulls have no
public counterpart at all — built mock-first against an injectable transport (the proven
`LaSuiteClient` shape), with NO live instance named or contacted anywhere in scope, code,
config, or tests; live bring-up is a separate, later, attended step outside this epic.

## Outcome

Decomposes `spec-artifactory-download-intelligence` (`planning-artifacts/specs/spec-artifactory-download-intelligence/SPEC.md`, ATLAS-CAP-32..ATLAS-CAP-35).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 14` (ledger key `epic-14`: done).
