---
title: "113.19: An audit run reads the Dream entry its slice cites"
type: bugfix
ticket: 19
created: '2026-11-05'
status: done
baseline_revision: 'd28d532eaf'
review_loop_iteration: 1
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/challenge.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** In the 2026-11-05 sweep, 12 of 24 Dream-bearing runs took `dream_choice: newest`: every run on doctor, herald, mason
and warden. Their reviewers read an unrelated entry and reported Dream links as broken. At least six high findings were artifacts
of this, and 446 findings came from those runs. MARSHL-CAP-302 allows the fallback and the sweep exits 0, so nothing in `fleet.md` warns
a reader.

**Approach:** A fix under MARSHL-CAP-302, no new CAP and no flag. Read the citation forms the live Specs use, such as an entry named by
date and italic title, and let a dated Realization-log bullet serve as the Dream context. Keep the fallback for a slice that cites
nothing, and make every run's choice visible in the reports.

Ledger key: `113-19-an-audit-run-reads-the-dream-entry-its-slice-cites`. Type / Effort / Deps: fix / S / none.

### Living CAP citations

- **MARSHL-CAP-302** — one audit sweep says where the fleet stands; re-derived with the citation forms it reads.

## Acceptance Criteria

- **AC1 — A title selects the entry.** A slice citing a date and a title selects that entry among the entries sharing the date, with `dream_choice: cited`.
- **AC2 — A dated bullet can serve.** A cited date that only a Realization-log bullet carries yields that bullet as the Dream context.
- **AC3 — The fallback stays.** A slice citing nothing keeps today's order: `names-cap`, then `newest`.
- **AC4 — The report tells.** `fleet.md` and each station report name every run's `dream_choice`, and `fleet.md` counts the `newest` runs.
- **AC5 — The contract follows.** MARSHL-CAP-302 is re-derived, the scoped stamp lands, and `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` exits 0.

## Boundaries & Constraints

- Parked at `backlog` by the session owner on 2026-11-05 and started the same day on the operator's word. It reruns no audit.

</intent-contract>

## Binding

Parent: `spec-pyforge-marshal` MARSHL-CAP-302

- Finding: N2 in `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md`.
- Epic: Epic 113.

## Verification

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: exit 0.
- `cli.audit_plan` on the live tree, cutting slices only and starting no session — expected: no gap and no run on `newest`.

## Spec Change Log

- 2026-11-05: minted at `backlog` by marshal Story 113.18.
- 2026-11-05: carried by hand in an interactive session on the operator's "Do it here", so the run is unmeasured. `SPEC.md` is re-derived by an anchored script, as Story 113.18's were, on the operator's approval for this session.
- 2026-11-05: two findings from the live tree widen the Approach, and the Intent above stays as minted. (1) Doctor's cited bullet sits under `## Fold — one chain (2026-09-17)`, not a Realization log, so any dated bullet in a Dream counts. (2) Herald's MARSHL-CAP-61, mason's MARSHL-CAP-35 and warden's MARSHL-CAP-26 cite no Dream entry, so the citation fix alone leaves all nine of their runs on `newest`. The Dream does link them, from the other side: a bullet's `→ CAP-n` names what it minted. AC3's order stands, and `names-cap` gains tiers: a heading's own text, then a dated bullet's `→`, then a heading whose section only runs through a mention. The last tier exists because a dated heading's section runs through a `## Realization log` below it, and that log holds the audit's own lines.
- 2026-11-05: on the live tree the plan now takes 9 `cited` and 15 `names-cap`, none `newest`, and no gap. The 2026-11-05 sweep took 12 `newest`. Doctor's slice grows to MARSHL-CAP-92..MARSHL-CAP-93, which both cite the entry. Atlas's three runs reach `names-cap` only on the last tier, through a mention in the 2026-10-26 bullet and the audit's own log line, both under `## 2026-09-17 — One-chain fold`. Read them as weak: MARSHL-CAP-72 cites no entry, and the reviewer gets the right bullet only because it sits inside that section.
- 2026-11-05: an independent review on the diff found 2 high, 3 medium and 3 low, all fixed here. High: no scoped stamp and no co-governor entry on `spec-pyforge-core`, and three status sources that disagreed. Medium: a title could not match a bullet whose bold lead is only the date (416 of 876 dated bullets), so the wrong entry came back as `cited`; MARSHL-CAP-302 denied a route the code took on atlas; and a bullet's first arrow read the whole bullet, so prose such as `6.11.0 → 6.12.0` counted. Low: an old marker showed `—` instead of `unknown`; MARSHL-CAP-298, two docstrings and `epics.md` had drifted; five mutations survived and now have tests.
- 2026-11-05: two limits stay, on purpose. A Dream of bullets alone now takes `newest` where it used to refuse, and MARSHL-CAP-302 says so; no audited Dream has that shape. A cited title that nothing carries still reports `cited` on the last entry of its date; no live citation does.

## Criteria from v6 epics.md (Story 113.19)

As the operator reading an audit's findings,
I want each run to read the Dream entry its slice really cites, and the report to say when it could not,
So that a reviewer never reports a broken Dream link because the sweep handed it the wrong entry.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-302 (FR-244) re-derived; a fix, no new CAP • triage finding N2 of the 2026-11-05 audit
**Flag:** none (`spec-feature-flag-governance` Q1, a fix; the sweep stays behind `pyforge.marshal.egm_audit`)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/challenge.py` (`dream_entry_section` and the CAP slice's citation reader), `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py` (the fleet and station reports), `src/shared/packages/pyforge-marshal/tests/unit/test_challenge_core.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py`
**Spec:** `planning-artifacts/specs/spec-113-19-an-audit-run-reads-the-dream-entry-its-slice-cites.md`
**Given** the 2026-11-05 sweep, where every run on doctor, herald, mason and warden took `dream_choice: newest` and at least six high findings reported a Dream link broken that the Dream carries, because a slice that cites an entry by date and italic title, or a Realization-log bullet, is not read as a citation, and `fleet.md` does not show the choice
**When** the story lands
**Then** a slice's citation by date and title selects that entry among those sharing the date, a dated bullet, in a Realization log or a fold section, can serve as the Dream context, and `fleet.md` and each station report name every run's `dream_choice` and count the `newest` runs
**And** MARSHL-CAP-302 is re-derived with the forms it reads, a slice citing nothing still falls back as it does today, and `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` exits 0
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-244` (FR-244). Restored: `MARSHL-REQ-244` from `archive-v6/epics.md` line 11495 (Story 113.19's `**FR/AD:**` line: `FR-244`).
