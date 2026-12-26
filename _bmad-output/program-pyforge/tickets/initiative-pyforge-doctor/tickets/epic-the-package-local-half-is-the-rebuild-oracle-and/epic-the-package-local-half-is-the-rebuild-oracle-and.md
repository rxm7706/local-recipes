---
type: epic
title: "The package-local half is the rebuild oracle, and the branch's baselines name only live Specs (spec-pyforge-doctor CAP-97, CAP-59)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-59, DOCTOR-CAP-97, DOCTOR-REQ-33]
sources: []
companions: []
after: []
status: done
risk: low
---

# The package-local half is the rebuild oracle, and the branch's baselines name only live Specs (spec-pyforge-doctor DOCTOR-CAP-97, DOCTOR-CAP-59)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date. 1,247 of 2,164 doctor test functions sit in the live-tree half although about 30 read A's tree, and the spec-surface baseline keeps 166 keys of Specs that no longer exist. Stories 58.1 and 58.2 move the fixture tests into the package half (DOCTOR-CAP-97's oracle clause), Story 58.3 adds `spec_surface_check.py --prune` (DOCTOR-CAP-59), and Story 58.4 refreshes the branch's baselines and governance reports once, after every unit's last edit, and holds the PR bar.
**HARD boundaries:**
- No test is lost: each split keeps its grep-counted total; a moved repository-absence skip becomes an assert.
- `--prune` removes keys only and never edits a live Spec's entry; every stamp is scoped, never bare, and runs once, last.
- Every file Story 58.4 writes is written by its own tool, never by hand, except the hand-maintained `owners` rows of `docs/governance/fr-baseline.json`; the allowlist is edited by content.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date.

## Requirements

- DOCTOR-CAP-59: `spec_surface_check.py --write-baseline`'s read-modify-write race is closed
- DOCTOR-CAP-97: Doctor's public contract is written once, and the package-local half is the oracle
- DOCTOR-REQ-33 (FR-33): Doctor's `spec_surface_check.py --prune` shall remove a baseline entry of a Spec that does not exist, accepting no live Spec's drift. ← DOCTOR-CAP-59

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-59, DOCTOR-CAP-97 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Decision: 2026-12-19 (doctor Story 84.2, `tickets.py status` `undeclared_after`): Story 58.1 waits on Story 56.4; Story 58.2 waits on Story 56.4; Story 58.4 waits on Stories 56.1, 56.2, 56.3, 56.4, 56.5, so this Epic waits on Epic 56 in the initiative's `tickets.toml`, with `needs` naming the Stories; Story 58.4 waits on Stories 57.1, 57.2, 57.3, so this Epic waits on Epic 57 in the initiative's `tickets.toml`, with `needs` naming the Stories. No id changes.
- Decision: 2026-12-26 — canonical alignment: the requirement lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
