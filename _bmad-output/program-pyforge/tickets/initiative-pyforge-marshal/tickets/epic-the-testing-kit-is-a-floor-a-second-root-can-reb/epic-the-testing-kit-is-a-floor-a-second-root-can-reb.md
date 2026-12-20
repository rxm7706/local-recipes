---
type: epic
title: "The testing kit is a floor a second root can rebuild (spec-pyforge-testing-charter:CAP-6..spec-pyforge-testing-charter:CAP-7)"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-253, MARSHL-REQ-254, TEST-CAP-3, TEST-CAP-6, TEST-CAP-7, TEST-CAP-1, TEST-CAP-4, MARSHL-REQ-150]
sources: []
companions: []
after: []
status: done
risk: low
---

# The testing kit is a floor a second root can rebuild (spec-pyforge-testing-charter:TEST-CAP-6..spec-pyforge-testing-charter:TEST-CAP-7)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date (`spec-pyforge-testing-charter` is hosted here, as
Epic 19 was) and ruling 3 of 2026-11-10: the testing kit is `rebuild`. The audit at `82a2b18828` found that eight
stations' tests import the kit while its own suite cannot collect without the host (the conftest imports
`django_pyforge` at session start), that no list of the kit's public surface exists outside the source, and that the
charter carries no status marker though Stories 19.1 to 19.5 are done, names a `generate.py` that no longer exists and
says the kit is not yet created. The epic mints spec-pyforge-testing-charter:TEST-CAP-6 (the kit's public surface) and
spec-pyforge-testing-charter:TEST-CAP-7 (the kit's suite runs without the host) and amends spec-pyforge-testing-charter:TEST-CAP-1,
spec-pyforge-testing-charter:TEST-CAP-3 and spec-pyforge-testing-charter:TEST-CAP-4 (memlog 2026-11-10, rendered by Story 118.2).
**HARD boundaries:** `SPEC.md` is never hand-edited; no file under `src/pyforge/testing_kit` changes; `cfe_surface`
stays A-only with conda-forge-expert (mason Story 39.2 is its expiry); the charter's ledger modes
(spec-pyforge-testing-charter:TEST-CAP-3 and spec-pyforge-testing-charter:TEST-CAP-4 `rebuild`,
spec-pyforge-testing-charter:TEST-CAP-1, spec-pyforge-testing-charter:TEST-CAP-2 and spec-pyforge-testing-charter:TEST-CAP-5
`A-only` with a Story as expiry) are steward Story 121.3's rows; no new behaviour or kill switch; the markers flip at
Story 117.8, inside the PR.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date (`spec-pyforge-testing-charter` is hosted here, as Epic 19 was) and ruling 3 of 2026-11-10: the testing kit is `rebuild`.

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves
- MARSHL-REQ-253 (FR-253): The suite shall fail when the kit's public surface is missing from its companion contract ← spec-pyforge-testing-charter:TEST-CAP-6
- MARSHL-REQ-254 (FR-254): The kit's suite shall have a package half that passes with no host package on the path, and a live-tree half ← spec-pyforge-testing-charter:TEST-CAP-7
- TEST-CAP-3: The testing kit shall spare a station author from hand-rolling CLI runner fixtures, DB factories or mocks that another station already wrote
- TEST-CAP-6: A companion `contract.md` beside this Spec shall name every module of `pyforge.testing_kit` and every public name
- TEST-CAP-7: The package half of the kit's suite shall import no `django` and no `django_pyforge` and read nothing outside the kit
- TEST-CAP-1: Marshal shall let an operator or the dashboard tell, per station, whether real test coverage exists, without a planning-scaffold directory misleading them
- TEST-CAP-4: CI shall block a PR whose touched package has unit coverage under 80% or integration coverage under 70%
- MARSHL-REQ-150 (FR-128): The dashboard shall read its `tea` completeness signal from the canonical test location ← spec-pyforge-testing-charter TEST-CAP-1

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 118` (ledger key `epic-118`: done).
- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): Epic 114, 117 wait on it in the initiative's `tickets.toml`, so the breakdown puts it before those Epics; the epic-level `after` lines record the waits that its Stories' `after` already named.
