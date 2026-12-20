---
type: epic
title: "Two advisory lenses beside the gate"
parent: initiative-pyforge-warden
covers: [WARDEN-CAP-23]
sources: []
companions: []
after: []
status: done
risk: low
---

# Two advisory lenses beside the gate

## Description

**Spec binding.** The warden-side relays of `spec-bmad-suite-lifecycle` (Dream
`docs/dreams/bmad-suite-lifecycle.md`, 2026-09-06): `bmad-os-review-pr` / `bmad-os-findings-triage`
(WARDEN-CAP-3) and TEA's `tea-test-review` (WARDEN-CAP-4) as advisory findings. **HARD boundaries:** Warden's
gate stays the sole PR verdict — a lens produces `warn`-severity findings and never moves the exit
code or the seven-rung status (lifecycle spine suite:AD-4; `spec-pyforge-warden` no-competing-verdict
invariant, test-enforced by 9.3); steward 46.2 / 46.3 install the tools first.

## Outcome

Spec binding.

## Requirements

- WARDEN-CAP-23: the TEA advisory reviews the diff from the remote-tracking ref

## Done when

- Every story of this epic is done and requirements WARDEN-CAP-23 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 11` (ledger key `epic-11`: done).
