---
type: epic
title: "Marshal's suite is an oracle off the monorepo, and the change closes on a reconciled Spec (spec-pyforge-marshal:CAP-305; relay of spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-304, MARSHL-CAP-305, MARSHL-REQ-247, MARSHL-CAP-208, MARSHL-CAP-227, MARSHL-CAP-23]
sources: []
companions: []
after: []
status: done
risk: low
---

# Marshal's suite is an oracle off the monorepo, and the change closes on a reconciled Spec (spec-pyforge-marshal:MARSHL-CAP-305; relay of spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date. Marshal's suite reads the monorepo wherever it likes
and skips quietly when the tree is not this one: 13 `pytest.skip` sites fire on a missing live-tree file, 13
`importorskip` sites skip when Doctor or bmad-loop is not importable, no `live_tree` marker is registered, and steward's
trigger map still lists marshal as unsplit. The epic mints spec-pyforge-marshal:MARSHL-CAP-305 (the suite is an oracle off the
monorepo; memlog 2026-11-10, rendered by Story 114.1) through the two-halves mechanism of
spec-pyforge-steward:STEWRD-CAP-175, and closes the change on a reconciled Spec (Story 116.5, last on the integration branch).
**HARD boundaries:** never delete, skip or re-mark a test to make a half pass; no test is lost (the count on the branch
is at least `origin/main`'s); bmad-loop becomes a plain import and Doctor is reached by its command, never added to the
marshal env; the markers of the capabilities this change builds flip to shipped at Story 116.5, inside the PR; the
scoped stamps are doctor Story 58.4's, once, after the last edit on the branch.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date.

## Requirements

- MARSHL-CAP-304: marshal's public contract is one companion, and a meta-test keeps it complete
- MARSHL-CAP-305: marshal's suite is an oracle off the monorepo
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves
- MARSHL-REQ-247 (FR-247): Marshal's suite shall have a package half that reads nothing in the repository outside the package, and a live-tree half ← MARSHL-CAP-305
- MARSHL-CAP-208: Marshal shall declare the required checks, merge strategy and label rules, including repo-specific ones, as landing policy
- MARSHL-CAP-227: No read of run state from a home directory shall remain in the fleet outside the publisher
- MARSHL-CAP-23: Marshal shall enforce the thin-wrapper property mechanically

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-304, MARSHL-CAP-305 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 116` (ledger key `epic-116`: done).
- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): this Epic waits on Epic 114, 115, 117 in the initiative's `tickets.toml`, so the breakdown puts it after those Epics; the epic-level `after` lines record the waits that its Stories' `after` already named.
