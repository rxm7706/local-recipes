---
type: epic
title: "Doctor's converted history passes v7's rules, and the two checks become gates (spec-pyforge-doctor CAP-107; the rewrite under spec-pyforge-steward:CAP-200)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-105, DOCTOR-CAP-106, DOCTOR-CAP-107, DOCTOR-CAP-108, DOCTOR-REQ-40]
sources: []
companions: []
after: []
status: done
risk: low
---

# Doctor's converted history passes v7's rules, and the two checks become gates (spec-pyforge-doctor DOCTOR-CAP-107; the rewrite under spec-pyforge-steward:STEWRD-CAP-200)

## Description

Minted 2026-12-07 from the station Dream's entry of the same date, "The operator's answers reach doctor's part of the move to BMAD v7", on the operator's rulings (am), "Judge everything by v7 rules", (an), "Rewrite until clean", and (au), "After the merge; gates flip when clean (Recommended)", recorded on `docs/dreams/pyforge-steward.md` ("The operator answers what the plan of the move to BMAD v7 left open"), and the Spec pass that minted `spec-pyforge-doctor` DOCTOR-CAP-107 (`ready`), registered as FR-40. Rulings (am) and (an) went against the session's recommendation, and this Epic follows them as ruled. The move to BMAD v7 merges with `ticket-trace` and `spec-lint` advisory and their findings counted (Story 83.11). After the merge converted history is rewritten until both are clean, on `main`, station by station through the v7 dispatch, each station in an Epic of its own (one of the seven texts that ruling (bf), "Confirm all seven (Recommended)", confirmed). `spec-pyforge-steward:STEWRD-CAP-200`, which steward's lane mints in the same change, governs that rewrite, and Stories 84.1 and 84.2 are doctor's share of it. Stories 84.3 and 84.4 then make each source a gate, each in the Story that finds its count at zero. This is planning that precedes implementation: every Story is minted `blocked` and no story spec is minted; the operator releases a Story and an agent never flips the key.

**HARD boundaries:**
- This Epic runs on `main` after the execution pull request has merged, on the v7 store and through the v7 dispatch; nothing of it is built on the execution branch. Its Stories are written in today's citation forms and are converted with the rest of doctor's plan.
- A rewrite Story changes a requirement or invariant line of doctor's initiative ticket only through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first (ruling (n), "Through bmad-agent-po (Recommended)"). A rewrite changes how a line is written, never what it requires: a line whose meaning would have to move is listed for the operator and left. No rewrite edits a dated Dream entry, a file under `archive-v6/` or another station's initiative.
- Nothing is exempted, and no baseline row is added to bring a count down (rulings (am) and (an)). The counts are the ones the two sources of Story 83.11 report; each Story takes them again at build, and the live count is the bar. The rehearsals measured warden's initiative only, so doctor's own counts are not known today.
- Which files `spec-lint`'s count covers is this plan's reading (DOCTOR-CAP-106 as amended 2026-12-07), and what ruling (am) asks beyond the linter's own reach is an open question for the operator. Stories 84.1 and 84.4 take the answer that stands when each is built.
- Stories 84.3 and 84.4 wait on every rewrite Story of the eight rewrite Epics, eighteen in all: the four of steward's 166 (166.1 and 166.2 for steward's initiative, 166.3 and 166.4 for the guild's, which has no station; that the guild's rewrite is steward's is steward's plan's choice and the operator's to confirm) and the two of each of marshal's 140, doctor's 84, herald's 75, scribe's 45, atlas's 58, mason's 52 and warden's 39. A Story that finds its count above zero, or one of those eighteen Stories not `done`, stops and changes nothing.
- The gate's shape is ruling D1 of 2026-11-29, the one DOCTOR-CAP-103 uses: a blocking step of `.github/workflows/detectors.yml` that re-runs the source after the advisory sweep, and a row of `detectors-ci`. `doctor check` and `monitor --fleet` gain neither source, and Doctor's exit domain stays `{0, 2, 130}` (AD-2): a FAIL finding exits 2.
- Epic 84's number is re-checked against origin/main's highest doctor Epic before this block merges; renumber only the lines this change added.
- Hand order: 84.1 and 84.2 in either order; then 84.3 and 84.4, in either order, each after every station's rewrite Stories. The Deps of each Story name a cross-station key in the form `<station>:S-<epic>.<story>`.

## Outcome

Minted 2026-12-07 from the station Dream's entry of the same date, "The operator's answers reach doctor's part of the move to BMAD v7", on the operator's rulings (am), "Judge everything by v7 rules", (an), "Rewrite until clean", and (au), "After the merge; gates flip when clean (Recommended)", recorded on `docs/dreams/pyforge-steward.md` ("The operator answers what the plan of the move to BMAD v7 left open"), and the Spec pass that minted `spec-pyforge-doctor` DOCTOR-CAP-107 (`ready`), registered as FR-40.

## Requirements

- DOCTOR-CAP-105: Doctor's `ticket-trace` source shall run upstream's `tickets.py trace` for each initiative and relay each coverage gap per station, as failures.
- DOCTOR-CAP-106: Doctor's `spec-lint` source shall run upstream's `spec_lint.py` over each initiative's ticket files and relay its findings per station, as failures.
- DOCTOR-CAP-107: Doctor's `ticket-trace` and `spec-lint` sources shall each fail a pull request once their own count is zero.
- DOCTOR-CAP-108: Doctor's chain-completeness source shall not report a capability line that its initiative's Notes name on a Parked: or Dropped: line.
- DOCTOR-REQ-40 (FR-40): Doctor's coverage-trace and specification-linter sources shall each fail a pull request once their own count is zero. ← DOCTOR-CAP-107
- STEWRD-CAP-200: this Epic shall rewrite doctor's converted history until it passes v7's rules

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-105, DOCTOR-CAP-106, DOCTOR-CAP-107 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 84` (ledger key `epic-84`: backlog).
- Validation 2026-12-19 (chain-currency cascade, arch → epics, doctor Story 84.1): the tree was checked against the PRD and the architecture re-stamped the same day; neither moves a requirement, an epic's `covers` or an order, and `tickets.py trace` declares the same 147 ids as before.
- Decision: 2026-12-19 (doctor Story 84.2, `tickets.py status` `undeclared_after`): Story 84.1 waits on Stories 83.11, 83.12; Story 84.2 waits on Stories 83.11, 83.12, so this Epic waits on Epic 83 in the initiative's `tickets.toml`, with `needs` naming the Stories. No id changes.
