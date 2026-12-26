---
type: epic
title: "The steward Spec says what the code does (spec-pyforge-steward CAP-179, CAP-180; the markers and text of existing capabilities)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-2, STEWRD-CAP-4, STEWRD-CAP-5, STEWRD-CAP-6, STEWRD-CAP-7, STEWRD-CAP-26, STEWRD-CAP-43, STEWRD-CAP-46, STEWRD-CAP-53, STEWRD-CAP-146, STEWRD-CAP-153, STEWRD-CAP-159, STEWRD-CAP-161, STEWRD-CAP-166, STEWRD-CAP-167, STEWRD-CAP-175, STEWRD-CAP-179, STEWRD-CAP-180, STEWRD-CAP-181, STEWRD-CAP-182, STEWRD-CAP-169, STEWRD-CAP-170, STEWRD-CAP-172, STEWRD-CAP-173, STEWRD-CAP-174, STEWRD-REQ-53, STEWRD-REQ-52]
sources: []
companions: []
after: []
status: done
risk: low
---

# The steward Spec says what the code does (spec-pyforge-steward STEWRD-CAP-179, STEWRD-CAP-180; the markers and text of existing capabilities)

## Description

Minted 2026-11-10 by the cutover-readiness mint (steward-station unit, after the control-plane unit's Epics 120 and 121) from the station Dream's section of that date (*Cutover readiness: the steward Spec, suite and shared surfaces tell the truth*) and the operator's rulings of 2026-11-10 with their two addenda ("Accept all, run mint"). The 2026-11-10 audit found the Spec naming a gone verb and a script never written, 18 `(ready)` markers on finished work, two shipped duties with no capability, 21 of 30 flag keys unspecced and pre-fold capability ids in help, output, comments and tests. At mint `spec-pyforge-steward` took STEWRD-CAP-179 (the public contract) and STEWRD-CAP-180 (`restore --drill` and `revoke --sub`, `shipped` since 2026-09-02) by memlog and one anchored script render, and the PRD took FR-53 and FR-54; every amendment of an existing capability (the markers, STEWRD-CAP-2 retired and superseded by STEWRD-CAP-168, STEWRD-CAP-4, STEWRD-CAP-5, STEWRD-CAP-6, STEWRD-CAP-7, STEWRD-CAP-46, STEWRD-CAP-53, STEWRD-CAP-153, STEWRD-CAP-159, STEWRD-CAP-175 and the rest Story 122.1 lists) was written to the memlog as a `change` entry in the mint's fix pass (2026-11-11) and is Story 122.1's to verify against the tree and render in one re-derive. Story 122.5 closes the steward and host Specs once every steward story of this PR is done. No AD moves; no retrofit kill switch is added (second addendum ruling 5).

## Outcome

Minted 2026-11-10 by the cutover-readiness mint (steward-station unit, after the control-plane unit's Epics 120 and 121) from the station Dream's section of that date (*Cutover readiness: the steward Spec, suite and shared surfaces tell the truth*) and the operator's rulings of 2026-11-10 with their two addenda ("Accept all, run mint").

## Requirements

- STEWRD-CAP-2: `steward deploy dashboard`: one reconciled command publishes Pages
- STEWRD-CAP-4: `steward budget`: a declared ceiling and an honest spend signal
- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness
- STEWRD-CAP-6: Frame draft re-grounding: the estate claims conformance the way the draft now asks
- STEWRD-CAP-7: Suite membership
- STEWRD-CAP-26: Suite metapackage (2026-09-01)
- STEWRD-CAP-43: Channel publish + pixi feature (optional follow-on)
- STEWRD-CAP-46: consumers cite `on` rows only
- STEWRD-CAP-53: Frames as first-class
- STEWRD-CAP-146: One engine, `SprintLedgerQueryEngine`, shall let an operator, agent or dashboard filter and inspect story and epic telemetry across each initiative's ticket tree, the guild's included.
- STEWRD-CAP-153: lint and types gate the ten `pyforge-*` packages, locally and on the runners alike
- STEWRD-CAP-159: the preflight answers in under a minute
- STEWRD-CAP-161: the Guild environment answers `pyforge mason`
- STEWRD-CAP-166: every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged
- STEWRD-CAP-167: the estate's library and BMAD pins move on one policy-driven, measured, repeatable path
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves
- STEWRD-CAP-179: the public contract is one companion, and a meta-test fails when the code has more
- STEWRD-CAP-180: `steward restore --drill` and `steward revoke --sub` drive the host's own commands and own the exit code
- STEWRD-CAP-181: every capability names its source modules and the tests that prove it, and every test names a capability
- STEWRD-CAP-182: one module names this root's layout and repository, and a test holds the rest of steward's source to it
- STEWRD-CAP-169: The reset marketplace shall be a contract on this station: skills, modules and agents with four jobs, find, install, create and publish.
- STEWRD-CAP-170: `@mason/environment`, `@mason/package` and `@warden/scan` shall ship as `SKILL.md` folders under `docs/foundry/marketplace/skills/` with `steps.md` and no `pixi run -e`.
- STEWRD-CAP-172: A teammate-facing `bmp` command shall find and install skills by sharing the catalog engine, its command set being `prototypes/p1-cli-transcript.md`.
- STEWRD-CAP-173: The instructions-only lane, the code-backed lane and any publish automation shall wait on the Round 0 desk test and the Wizard-of-Oz pilot.
- STEWRD-CAP-174: The `test` job in `platform-ci.yml` shall install Playwright Chromium for the herald viewer check and pull apt packages only when it fails to launch.
- STEWRD-REQ-53 (FR-54): `steward restore --drill` and `steward revoke --sub` shall drive the host's own commands and own the exit code. ← STEWRD-CAP-180
- STEWRD-REQ-52 (FR-53): A meta-test shall fail when steward's code exposes more than the one companion that holds its public contract. ← STEWRD-CAP-179

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-2, STEWRD-CAP-4, STEWRD-CAP-5, STEWRD-CAP-6, STEWRD-CAP-7, STEWRD-CAP-26, STEWRD-CAP-43, STEWRD-CAP-46, STEWRD-CAP-53, STEWRD-CAP-146, STEWRD-CAP-153, STEWRD-CAP-159, STEWRD-CAP-161, STEWRD-CAP-166, STEWRD-CAP-167, STEWRD-CAP-175, STEWRD-CAP-179, STEWRD-CAP-180, STEWRD-CAP-181, STEWRD-CAP-182 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Decision: 2026-12-19 (steward Story 166.2, `tickets.py status` `undeclared_after` and `order_conflict`): Stories of this Epic wait on Stories of Epics 29, 120, 121, 123, 124, so this Epic declares each wait in `after` in the initiative's `tickets.toml` and its table moves after theirs: the build order puts the Epics a Story waits on first. No id changes.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
