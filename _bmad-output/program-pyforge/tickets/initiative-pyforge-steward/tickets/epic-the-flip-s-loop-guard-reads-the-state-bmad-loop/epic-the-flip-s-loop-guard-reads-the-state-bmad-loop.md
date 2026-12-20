---
type: epic
title: "The flip's loop guard reads the state bmad-loop writes (spec-python-foundry-cutover fnd:CAP-8)"
parent: initiative-pyforge-steward
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The flip's loop guard reads the state bmad-loop writes (spec-python-foundry-cutover fnd:CUTOVR-CAP-8)

## Description

Minted 2026-11-24 from the station Dream's entry of the same date on the operator rulings of 2026-11-24: "documentation update and verification - we want to ensure all documents are up to date accurate and verfied to be current", "do a deep code, .md, github pages content review across the entire repo", and, on the review's findings, "Docs and high code". `steward cutover flip` is refused while a Marshal loop runs, but its guard read a `status` word bmad-loop's run state does not carry, so a live run read as not running.
**HARD boundaries:**
- Steward reads the state file bmad-loop writes; it imports nothing of marshal's and shells to no loop CLI.
- A run state that cannot be shown over refuses the flip; the refusal keeps its opening words and names the state file and how to end an abandoned run.
- `cutover plan` and the flag tree are untouched.

## Outcome

Minted 2026-11-24 from the station Dream's entry of the same date on the operator rulings of 2026-11-24: "documentation update and verification - we want to ensure all documents are up to date accurate and verfied to be current", "do a deep code, .md, github pages content review across the entire repo", and, on the review's findings, "Docs and high code".

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 132` (ledger key `epic-132`: done).
