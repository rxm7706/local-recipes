---
type: epic
title: "Steward's CI, estate and environment reports say what is true (fixes under CAP-166, CAP-167, CAP-5 and CAP-159; one CAP-159 feature)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5, STEWRD-CAP-159, STEWRD-CAP-166, STEWRD-CAP-167]
sources: []
companions: []
after: []
status: done
risk: low
---

# Steward's CI, estate and environment reports say what is true (fixes under STEWRD-CAP-166, STEWRD-CAP-167, STEWRD-CAP-5 and STEWRD-CAP-159; one STEWRD-CAP-159 feature)

## Description

Minted 2026-10-14 from the station Dream's entry of that date (CI and estate follow-ups) and three open deferred-work
rows, each found by a story that landed that day: `DW-steward-101-1-1` (`steward ci status` has no row for the
`PAUSE_ALL_CI` master switch), `DW-steward-100-7-2` (`estate reconcile` commits whatever the network-dependent
bmad-suite generator writes) and `DW-doctor-47-1-1` (`pyforge-ci` is called stdlib-only, but `spec-kit` brings
`jsonschema` and `pyyaml`). The operator ruled the third 2026-10-14: "yes stdlib only". Each story is a defect against
a shipped CAP, so no CAP is minted. It is a new epic because Epics 63, 99 and 100 are `done`, and it is Epic 103
because Epic 102 (the Pages duct, STEWRD-CAP-168) was minted the same day.
Story 103.4 was added the same day, from the Dream entry's addition (ci-surface-gates fixture writes): the STEWRD-CAP-166
gate's tests write their cases into the tracked tree, so every `pr-preflight` since Story 102.1 leaves two tracked
files modified and the pre-push hook refuses the push. It touches no environment and no consumer.
Story 103.5 was added the same day, from the Dream entry's addition (preflight lane identity): `pr-preflight` keeps a
lane's result, log and scratch by its task name alone, so two lanes of one task in two environments overwrite each
other. It is a fix under STEWRD-CAP-159, whose Epics 71, 88, 90 and 98 are `done`; it changes no environment and no workflow.
Story 103.6 was added 2026-10-15, from the Dream entry's addition (CI arbitrates the deferred lanes), under the
operator's three rulings of that day (the `spec-pyforge-steward` memlog has them verbatim): a touched scope in which
`pr-preflight` runs only what the diff touches and leaves every other lane to GitHub CI, chosen by a new flag or an
environment variable, and a `verify-deferred` catch-up. It is the epic's one feature, behind the new flag
`pyforge.steward.preflight_ci_arbitrates`, and extends STEWRD-CAP-159 with no CAP; it changes no environment, no workflow
and no hook.

Story 103.7 was added 2026-10-15, from the Dream entry's addition (ci status retired rows), on the operator's ruling
"fix this now": `steward ci status` reads the run list of every row's workflow, retired rows included, and two of the
deleted files have no GitHub record, so every read is partial and every landing records its CI pauses as `unknown`. It
is a fix under STEWRD-CAP-166 and the one story in the epic that touches consumers, by the exception below.
**HARD boundaries:**
- No consumer station changes: doctor's, herald's and marshal's readers of `steward ci status --json` stay as they
  are, and the envelope changes only additively (one row, one optional row property, no new verdict). The one
  exception is Story 103.7 (operator ruling 2026-10-15): marshal's steward adapter and landing record, and doctor's
  `ci_pause_drift` source, a few lines each, to read a partial envelope from stdout; the envelope gains two optional
  top-level properties and no row property or verdict.
- The bmad-suite generator is conda-forge-expert's: its story invokes the skill before any edit and closes with the
  skill's retro (`SKILL.md`, `CHANGELOG.md`, a semver bump), in a `retro(cfe):` commit.
- `pixi lock` only, never `pixi add` or `pixi update`; no environment other than `pyforge-ci` changes its packages.
- Nothing outward: no workflow variable, feedstock, upstream or other-repository write.

## Outcome

Minted 2026-10-14 from the station Dream's entry of that date (CI and estate follow-ups) and three open deferred-work rows, each found by a story that landed that day: `DW-steward-101-1-1` (`steward ci status` has no row for the `PAUSE_ALL_CI` master switch), `DW-steward-100-7-2` (`estate reconcile` commits whatever the network-dependent bmad-suite generator writes) and `DW-doctor-47-1-1` (`pyforge-ci` is called stdlib-only, but `spec-kit` brings `jsonschema` and `pyyaml`).

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness
- STEWRD-CAP-159: the preflight answers in under a minute
- STEWRD-CAP-166: every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged
- STEWRD-CAP-167: the estate's library and BMAD pins move on one policy-driven, measured, repeatable path

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5, STEWRD-CAP-159, STEWRD-CAP-166, STEWRD-CAP-167 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 103` (ledger key `epic-103`: done).
