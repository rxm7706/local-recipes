---
type: epic
title: "Agent-behaviour rules are checked at the merge bar (DOCTOR-CAP-110 to DOCTOR-CAP-112)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-110, DOCTOR-CAP-111, DOCTOR-CAP-112]
sources: []
companions: []
after: []
status: done
risk: medium
---

# Agent-behaviour rules are checked at the merge bar (DOCTOR-CAP-110 to DOCTOR-CAP-112)

## Description

Minted 2026-12-19 from the steward Dream's entry of that day ("Every rule an agent learns reaches every machine and every harness, and binds where it bites"), on the operator's ruling (ek) of that day, 'Adopt P1-P6 (Recommended)': every rule has an enforcement tier, preferring the merge-bar check that reaches every harness (principle P2), decay is controlled (P4), and an id minted twice is caught (P5). Session-hook denials reach three of seven harnesses, while a detector at the merge bar reaches all of them; the 2026-12-19 audit found few agent-behaviour rules with one. Doctor owns the three checks; scribe's Epic 46 and steward's Epic 168 own the rest of the effort, which lands on one integration branch as one pull request (ruling (en), 'One PR for everything').

**HARD boundaries:**
- Each source is a repo-scope row of `detectors-ci`, reading tracked files and git refs only; none calls the network except the Detectors job's fetch of branch heads.
- No source carries an exemption list for a finding a Story can fix; records that are never rewritten are counted, not judged.
- No `blocked` key of the capability ledger flips; no outward pull request opens.

## Outcome

An id two branches mint with different text, a repository document that leans on one machine's files, and an AGENTS.md Policy line with no enforcer each fail the merge bar, on every harness.

## Requirements

- DOCTOR-CAP-110: Doctor shall fail a branch that adds a capability, requirement, Epic or Story id another branch holds with different text.
- DOCTOR-CAP-111: Doctor shall fail a tracked document, skill or ticket that cites a file in a home directory or an agent's private memory.
- DOCTOR-CAP-112: Doctor shall fail an AGENTS.md Policy line that its enforcer map gives no hook row, detector, test or prose-only reason.

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-110, DOCTOR-CAP-111, DOCTOR-CAP-112 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements
- detail — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, the section of each id above
- Dream — docs/dreams/pyforge-steward.md, entry "2026-12-19 — Every rule an agent learns reaches every machine and every harness, and binds where it bites"

## Notes

- Waits on steward Story 168.3 because: Story 86.3's enforcer map covers the AGENTS.md Policy line of ruling (er) that 168.3 adds.
- Assumption: Story 86.1 reads a branch only when its tip is newer than a window (30 days by default, recorded in its plan), so a long-dead branch does not fail every run.
- Assumption: Story 86.2 judges skills, tickets, documents, instruction files and team memory; recipe folders stay outside it.
- Open question: Story 86.1's first live run will likely fail on branches already on the machine and the remote (the two branches that minted one doctor capability id on 2026-12-19); clearing them is the lead's, never an exemption.
