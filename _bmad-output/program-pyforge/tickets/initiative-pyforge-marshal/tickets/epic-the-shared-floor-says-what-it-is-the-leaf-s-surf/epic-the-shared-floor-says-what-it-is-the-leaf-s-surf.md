---
type: epic
title: "The shared floor says what it is: the leaf's surface, its root seam and its guards (spec-pyforge-core:CAP-12..spec-pyforge-core:CAP-14)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-287, CORE-CAP-14, CORE-CAP-8, MARSHL-REQ-252, CORE-CAP-13, MARSHL-REQ-251, MARSHL-REQ-234, CORE-CAP-12, MARSHL-REQ-250, CORE-CAP-1, CORE-CAP-10, CORE-CAP-5, CORE-CAP-7, MARSHL-REQ-185, TEST-CAP-3, TEST-CAP-6, TEST-CAP-7, MARSHL-REQ-210]
sources: []
companions: []
after: []
status: done
risk: low
---

# The shared floor says what it is: the leaf's surface, its root seam and its guards (spec-pyforge-core:CORE-CAP-12..spec-pyforge-core:CORE-CAP-14)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date, *The shared floor says what it is: core and the
testing kit before the cutover* (`spec-pyforge-core` is hosted here, as Epics 14, 52, 63 and 71 were), and the
operator's rulings of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md`, Realization log: the 2026-11-10 entry, its
addendum and its second addendum, "Accept all, run mint"). The cutover readiness audit at `82a2b18828` found a core Spec
that describes six primitives while the leaf holds seventeen modules every Launch station imports, no status marker on
any capability, three open questions the code answered long ago, `pyforge.cutover_root` with no consumer beyond its
reader, a preserve push that crashes on a missing purge list, no `live_tree` split, and two sole-ownership guards that
leave stations and the leaf itself unscanned. The epic mints spec-pyforge-core:CORE-CAP-12 (the leaf's public surface),
spec-pyforge-core:CORE-CAP-13 (one root-of-record function) and spec-pyforge-core:CORE-CAP-14 (the package half), amends
spec-pyforge-core:CORE-CAP-1 and spec-pyforge-core:CORE-CAP-5 to spec-pyforge-core:CORE-CAP-10 (memlog 2026-11-10, rendered by Story
117.5), and fixes spec-pyforge-marshal:MARSHL-CAP-287 (the clause rendered by Story 114.1). **HARD boundaries:** `SPEC.md` is
never hand-edited (memlog entry, then the anchored script render, both self-validate passes logged as memlog events; the
per-PR approval of 2026-11-10); no new primitive, exception class or kill switch (ruling 5 of the second addendum); no
station's exception classes are re-parented (Story 117.6 pins them shrink-only); the forge slug table is a constant in
`pyforge.core.cutover_root` and the leaf reads no repository file; `spec-pyforge-core` keeps its surface; the markers of
the capabilities this epic builds flip to shipped at Story 117.8, inside the PR; no build story writes another Spec's
Surface reconcile line or stamps (each Spec's closer reconciles; doctor Story 58.4 stamps once, after the last edit).

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date, *The shared floor says what it is: core and the testing kit before the cutover* (`spec-pyforge-core` is hosted here, as Epics 14, 52, 63 and 71 were), and the operator's rulings of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md`, Realization log: the 2026-11-10 entry, its addendum and its second addendum, "Accept all, run mint").

## Requirements

- MARSHL-CAP-287: preserved work is an annotated tag, and nothing removes a working copy it does not hold
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves
- CORE-CAP-14: Every core test module and the conftest that read the repository outside `pyforge-core` shall carry `pytestmark = pytest.mark.live_tree`
- CORE-CAP-8: The conformance suite, the whole `pyforge-core` `tests/` tree, shall run on every PR that touches the shared surface or any `pyforge-*` package
- MARSHL-REQ-252 (FR-252): The core suite shall have a package half that passes from a copy of the package alone, and a live-tree half ← spec-pyforge-core:CORE-CAP-14
- CORE-CAP-13: `pyforge.core.cutover_root.root_of_record(path=None)` shall return the root of record, `local-recipes` or `foundry`, read from `pyforge.cutover_root`
- MARSHL-REQ-251 (FR-251): One leaf function shall return the root of record, that root's forge repository slug and the source of the answer ← spec-pyforge-core:CORE-CAP-13
- MARSHL-REQ-234 (FR-234): Marshal shall preserve work in every mode as an annotated tag, and never remove a working copy it does not hold ← MARSHL-CAP-287
- CORE-CAP-12: A companion `contract.md` beside this Spec shall name every module of `pyforge.core` and the capability that governs it
- MARSHL-REQ-250 (FR-250): The suite shall fail when the leaf's public surface is missing from its companion contract ← spec-pyforge-core:CORE-CAP-12
- CORE-CAP-1: The shared leaf package under `src/shared/packages/` shall depend on no station, and any station may depend on it
- CORE-CAP-10: The lane of CORE-CAP-8, `.github/workflows/pyforge-station-tests.yml`, shall choose which suites run from `git diff` on a base that names the full remote-tracking ref
- CORE-CAP-5: The leaf shall provide one exception root, so `except PyforgeError` is a sentence any station's caller can write
- CORE-CAP-7: The shared floor shall stay a floor, with one sole-ownership meta-test per extracted primitive
- MARSHL-REQ-185 (FR-163): A sole-ownership meta-test per extracted primitive shall fail the build when a second implementation appears under `src/shared/packages/` ← spec-pyforge-core CORE-CAP-7
- TEST-CAP-3: The testing kit shall spare a station author from hand-rolling CLI runner fixtures, DB factories or mocks that another station already wrote
- TEST-CAP-6: A companion `contract.md` beside this Spec shall name every module of `pyforge.testing_kit` and every public name
- TEST-CAP-7: The package half of the kit's suite shall import no `django` and no `django_pyforge` and read nothing outside the kit
- MARSHL-REQ-210 (FR-210): CI shall run the `pyforge-core-test` pixi task in a `core-test` job beside the eight station jobs on every PR ← spec-pyforge-core CORE-CAP-8

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-287 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 117` (ledger key `epic-117`: done).
- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): this Epic waits on Epic 115, 118 in the initiative's `tickets.toml`, so the breakdown puts it after those Epics; the epic-level `after` lines record the waits that its Stories' `after` already named.
