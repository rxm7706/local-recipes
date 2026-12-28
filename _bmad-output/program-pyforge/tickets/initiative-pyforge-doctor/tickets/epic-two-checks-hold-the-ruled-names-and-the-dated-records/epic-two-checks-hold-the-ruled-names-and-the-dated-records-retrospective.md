---
epic: epic-two-checks-hold-the-ruled-names-and-the-dated-records
date: '2026-12-27'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: doctor Epic 91, two checks hold the ruled names and the dated records

## Epic summary

- Tickets: one Story, 91.1, `done` (`tickets.py status` on the epic folder: total 1, done 1). No `built` row and no pending ticket. The Story has a Story file and a result file, no plan.
- Criteria: declared, the epic file's `## Requirements` (`DOCTOR-CAP-117`, `DOCTOR-CAP-118`) and `## Done when` ("Story 91.1 is done, and DOCTOR-CAP-117 and DOCTOR-CAP-118 hold").
- Sources checked: the epic file, `tickets/tickets.toml`, the Story file and its result file (its `## Review` block); `scripts/canonical_names_check.py`, `scripts/record_loss_check.py` and their tests; `docs/reference/detectors.md:29,52`; `pixi.toml:1375-1381`; `docs/foundry/capability-id-map.yaml:4934-4951`; the initiative ticket `initiative-pyforge-doctor.md:193-194,263-264`; doctor's `.memlog.md:1776-1780`; doctor's `deferred-work-ledger.md`; the team-memory record `the-gate-runs-record-loss-check-without-strict-so-a-reworded.md`. The epic has no `.memlog.md`.
- Commits: `48f853706`, `43d29244b`, `87c64b1f7`, `2b97e3f90`, `e6158be09`, `0f1d0bbda`, `55324d84f`, and the chain commits `a1cac7138` and `9d5d6103e` (all 2026-12-26).
- Run at `213dba497` on 2026-12-27: `canonical_names_check.py` exit 0; `record_loss_check.py` exit 0; `record_loss_check.py --strict` exit 1, 25 findings (items 1 and 2); both test files, 95 passed. `detectors-ci` runs both as repo-scope detectors and passed them (`canonical_names_check pass`, `record_loss_check pass`).

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: `--strict` reads a generated block inside a record as reworded lines.** On this branch 24 of the 25 findings are lines of the Dream's generated env matrix (23 table rows and the `begin` marker line itself) (`docs/dreams/pyforge-unifying-strategy.md:468-509`, between the `pixi-env-matrix:begin` and `:end` markers), which `pyforge steward estate reconcile` rewrites on every lock change. The Story's invariant already passes over a memlog's `updated:` stamp and a link that follows a renamed Dream. Proposed: the record check also passes over a block between generator markers, so a `--strict` sweep after any re-lock names only hand rewording.
2. **Automated check: two checks disagree on a ruled drop.** The 25th finding is `status: done` → `status: dropped` on marshal Story 25.3's plan, the operator's ruled drop. `ledger-regression` treats `done` → `dropped` as no regression on this branch (`dropped` is terminal); `record-loss-check --strict` names it as a changed record line. Proposed: the record check treats a finished plan's `status:` moving to `dropped` as it treats `updated:`, or the drop is recorded as accepted where `--strict` reads it.
3. **Automated check: an epic's copied requirement lines drift from the initiative's.** After the review decisions (`.memlog.md:1777-1780`) the initiative ticket's lines read "... or say that it cannot judge" (`initiative-pyforge-doctor.md:193-194`); the epic file's `## Requirements` keeps the minted text. The id map's `handle:` and the capability ledger's `heading:` keep it too (`capability-id-map.yaml:4940,4949`; `capability-ledger.yaml:1312,1320`), but they are the names given at mint, not copies: 109 of the initiative's 118 capabilities differ there from the ticket's lines. Steward Epic 164's retrospective found the same class, and the operator's ruling of 2026-12-24, 'Copied cap = source', settled it there (steward `.memlog.md:3423`). Proposed: a check that an epic's copy of a capability line matches the initiative ticket, or `bmad-agent-po` re-copies the lines when it closes the epic.
4. **Review: a new detector's first review starts from what it cannot read.** Three reviews failed before the narrow re-check passed (the result file's `## Review`); the first two were fail-open and crash cases (an unreadable tracked file, a non-UTF-8 file name, `exempt = [1]`, a base given as a path). Proposed: a `REVIEW.md` line for detector Stories, "check every exit-2 path with a planted unreadable input before the clauses".

## Optional code follow-ups

- `bmad-agent-dev`: item 1 in `scripts/record_loss_check.py`, with a failing test first.

## Verdict

`accepted-with-open-items`. `## Done when` holds: Story 91.1 is `done`, and both capabilities are borne out at `213dba497`. DOCTOR-CAP-117: the name check names path, line and term (`test_canonical_names_check.py`), takes every name from `docs/governance/canonical-names.toml`, and exits 0 on this tree. DOCTOR-CAP-118: the record check names a deleted, emptied, replaced or moved record and a lost memlog entry, row id or section heading (`test_record_loss_check.py`), and exits 0 on this tree against the merge base. Both run before a merge through `detectors-ci` and the full `pr-preflight`. The id map marks both `(shipped 2026-12-26)`.

What a closure check has to weigh:

- The result file's live row ("both checks exit 0, the record check with `--strict`") held at its baseline; on this branch `--strict` exits 1 on 25 lines, none of them a hand rewording (items 1 and 2). `--strict` is not in the merge bar (the epic's non-goal).
- The epic file's requirement lines, the id map's handles and the capability ledger's headings are the minted text, not the initiative's current lines (item 3).
- The narrowing of DOCTOR-CAP-118 to a deferral row's id and a Dream section's heading was the building session's decision (doctor `.memlog.md:1779`, `decision by claude`); no operator ruling is recorded for it. The merge-bar run passes a removed body line of a deferral row or a Dream section.
- The epic file reads `status: in-progress`; `bmad-agent-po` closes it.
- Open deferred rows that name the epic, its Story or its capabilities: none found in doctor's `deferred-work-ledger.md`.

## Assumptions

- The scope is this epic alone.
- "Before it merges" (the Outcome) is read as: both checks run in `detectors-ci`, the local merge bar.
- Only the two checks, their tests, `--strict` and `detectors-ci` ran; no station suite was re-run for this retrospective (full preflight run 7 passed at `213dba497`).
