---
type: epic
title: "Keys — Credential Lifecycle"
parent: initiative-pyforge-steward
covers: [STEWRD-REQ-1, STEWRD-REQ-2, STEWRD-REQ-3, STEWRD-REQ-4, STEWRD-REQ-5, STEWRD-REQ-6, STEWRD-REQ-7]
sources: []
companions: []
after: []
status: done
risk: low
---

# Keys — Credential Lifecycle

## Description

Close the `JFROG_API_KEY`/`sk-ant`-class gap and establish Steward's packaging scaffold. Governed by AD-1, AD-2, AD-3, AD-7, AD-8, AD-9.

## Outcome

Close the `JFROG_API_KEY`/`sk-ant`-class gap and establish Steward's packaging scaffold.

## Requirements

- STEWRD-REQ-1 (FR-1): Host-scoped credential resolution ← STEWRD-CAP-1
- STEWRD-REQ-2 (FR-2): At-rest secret encryption via `age` ← STEWRD-CAP-1
- STEWRD-REQ-3 (FR-3): Key rotation ← STEWRD-CAP-1
- STEWRD-REQ-4 (FR-4): Credential audit / drift detection ← STEWRD-CAP-1
- STEWRD-REQ-5 (FR-5): Credential inventory ← STEWRD-CAP-1
- STEWRD-REQ-6 (FR-6): Revocation record ← STEWRD-CAP-1
- STEWRD-REQ-7 (FR-7): Remediation regression test ← STEWRD-CAP-1

## Done when

- Every story of this epic is done and requirements STEWRD-REQ-1, STEWRD-REQ-2, STEWRD-REQ-3, STEWRD-REQ-4, STEWRD-REQ-5, STEWRD-REQ-6, STEWRD-REQ-7 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 1` (ledger key `epic-1`: done).
