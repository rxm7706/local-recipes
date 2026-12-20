---
type: epic
title: "SAST joins as an optional plugin: opengrep with estate-owned rules (spec-pyforge-warden CAP-25)"
parent: initiative-pyforge-warden
covers: [WARDEN-CAP-25, WARDEN-REQ-42]
sources: []
companions: []
after: []
status: done
risk: low
---

# SAST joins as an optional plugin: opengrep with estate-owned rules (spec-pyforge-warden WARDEN-CAP-25)

## Description

Minted 2026-09-28 from the same Dream entry (ruling 3 and the rejections: CodeQL's CLI licence covers private code only
with a GitHub Code Security licence, so opengrep, LGPL-2.1, takes the SAST slot with rules the estate owns). **HARD
boundaries:** SAST results are advisory notes (suite:AD-4, the TEA lens's shape) — never a `Finding`, a rung, a status
or an exit code, and never a published verdict; no rule is fetched from a registry; the `ComplianceReport` stays 1.1.0;
an absent binary is omit-not-error (Story 9.3).

## Outcome

Minted 2026-09-28 from the same Dream entry (ruling 3 and the rejections: CodeQL's CLI licence covers private code only with a GitHub Code Security licence, so opengrep, LGPL-2.1, takes the SAST slot with rules the estate owns).

## Requirements

- WARDEN-CAP-25: SAST joins as an optional plugin: opengrep with estate-owned rules
- WARDEN-REQ-42 (FR-42): SAST shall join as an optional plugin, and inform without publishing ← WARDEN-CAP-25

## Done when

- Every story of this epic is done and requirements WARDEN-CAP-25 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 15` (ledger key `epic-15`: done).
