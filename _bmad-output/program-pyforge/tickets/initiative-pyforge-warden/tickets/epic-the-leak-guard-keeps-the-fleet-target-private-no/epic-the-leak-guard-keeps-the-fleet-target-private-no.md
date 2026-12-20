---
type: epic
title: "The leak guard keeps the fleet target private, not the organisation's public name (fix under spec-pyforge-warden CAP-26)"
parent: initiative-pyforge-warden
covers: [WARDEN-CAP-26, WARDEN-REQ-43]
sources: []
companions: []
after: []
status: done
risk: low
---

# The leak guard keeps the fleet target private, not the organisation's public name (fix under spec-pyforge-warden WARDEN-CAP-26)

## Description

Minted 2026-10-11 from the station Dream's entry of that date (leak guard terms) and the operator's ruling "Drop org
from terms (Recommended)". Story 16.1's leak guard (AC9), widened by Story 16.5 to every file the branch changes,
always forbids the configured organisation's name. That name appears in 31 operator-authored tracked files that
predate warden, so with the operator's real configuration present the guard fails on each of them it scans. The
organisation is public; what stays private is that warden inventories it, and which of its repositories and projects.
A defect against `spec-pyforge-warden` WARDEN-CAP-26 (FR-43), so no CAP is minted. It is a new epic rather than a sixth
Epic 16 story: Epic 16 holds the fleet features and their fixes (Stories 16.1 to 16.10), and this fix is separate
because it builds on 16.5's changed-files scan. (Reworded 2026-11-28, EGM sample finding S55: the mint-time text said
Epic 16 closes when Story 16.5 lands.) **HARD boundaries:** test and config reader only, in `src/platform/tests/test_warden_fleet_inventory.py`
and `load_leak_guard_terms`; the inventory, the project-items reader, the exports and `.gitignore` do not change; no
tracked file, test, fixture, commit message or PR body names the target (fixtures are `example-org`,
`example-repo`, `example-project`); nothing under `.warden/` is read by a test; a failure prints paths, never a term;
nothing is skipped beyond the existing config-absent skip.

## Outcome

Minted 2026-10-11 from the station Dream's entry of that date (leak guard terms) and the operator's ruling "Drop org from terms (Recommended)".

## Requirements

- WARDEN-CAP-26: Warden scans the enterprise fleet, one verdict per repo
- WARDEN-REQ-43 (FR-43): Warden shall scan the enterprise fleet, one verdict per repo ← WARDEN-CAP-26, WARDEN-CAP-29

## Done when

- Every story of this epic is done and requirements WARDEN-CAP-26 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 18` (ledger key `epic-18`: done).
