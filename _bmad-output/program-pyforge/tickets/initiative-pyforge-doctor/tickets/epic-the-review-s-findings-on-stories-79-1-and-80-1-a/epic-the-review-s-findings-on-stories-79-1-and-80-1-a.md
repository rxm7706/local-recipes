---
type: epic
title: "The review's findings on Stories 79.1 and 80.1 are fixed (spec-pyforge-doctor CAP-84 and CAP-17)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-17, DOCTOR-CAP-84]
sources: []
companions: []
after: []
status: done
risk: low
---

# The review's findings on Stories 79.1 and 80.1 are fixed (spec-pyforge-doctor DOCTOR-CAP-84 and DOCTOR-CAP-17)

## Description

Minted 2026-11-30 from the station Dream's entry of the same date, "the review's findings on Stories 79.1 and 80.1 are fixed", on the operator's ruling of that day ("Fix them here") and the ruling of 2026-09-29 (a tooling fix no Story carries mints its own Story; Epics 79 and 80 are done). The independent review of PR #2467 (merged as `3ce7fef89f`) approved it with three small findings: N1, an unguarded `git ls-files` in the skills catalog generator; L2, a stale `docs-skills-catalog` task description in `pixi.toml`; L1, a deferral row whose evidence misstates where two greps run.

**HARD boundaries:**
- The catalog's exit 0 (current) and 1 (stale), its `--root` option and the page do not move; only a failed git listing gains exit 2 (could not run), the code `docs-currency` already reads as could-not-run.
- `DW-doctor-80-1-1` stays `open`; only its `evidence:` line moves, never its `location:`.
- No flag (`spec-feature-flag-governance` Q1, a fix); no capability text moves; no hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-11-30 from the station Dream's entry of the same date, "the review's findings on Stories 79.1 and 80.1 are fixed", on the operator's ruling of that day ("Fix them here") and the ruling of 2026-09-29 (a tooling fix no Story carries mints its own Story; Epics 79 and 80 are done).

## Requirements

- DOCTOR-CAP-17: the caller-outside-its-own-tests check
- DOCTOR-CAP-84: documentation currency: every mapped page is generated, authored-and-verified, or a pointer, and the change that invalidates a page reds the PR that made it

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-17, DOCTOR-CAP-84 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 81` (ledger key `epic-81`: done).
- Decision: 2026-12-19 (doctor Story 84.2, `tickets.py status` `undeclared_after`): Story 81.1 waits on Story 79.1, so this Epic waits on Epic 79 in the initiative's `tickets.toml`, with `needs` naming the Stories; Story 81.1 waits on Story 80.1, so this Epic waits on Epic 80 in the initiative's `tickets.toml`, with `needs` naming the Stories. No id changes.
