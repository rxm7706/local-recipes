---
type: epic
title: "Every harness reads the whole contract, its card and its skills (spec-pyforge-scribe CAP-27 and CAP-29 amended; CAP-1 and CAP-36 realized)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-1, SCRIBE-CAP-27, SCRIBE-CAP-29, SCRIBE-REQ-16]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every harness reads the whole contract, its card and its skills (spec-pyforge-scribe SCRIBE-CAP-27 and SCRIBE-CAP-29 amended; SCRIBE-CAP-1 and SCRIBE-CAP-36 realized)

## Description

Minted 2026-11-30 from the station Dream's entry of the same date, "every harness reads the whole contract, its card and its skills" (Phase 3 of "the rulings and the lessons reach every harness"), on the operator's rulings D6, D11, D13, D21, D28, D30, D31, D32 and D33 (the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`, sections 1, 4 and 6, Phase 3 items 12, 14, 14a, 19 and 21).

*Note of 2026-12-07 (no done Story of this Epic is edited).* By the operator's rulings of 2026-12-07 (x), "Several harnesses", (aa), "All seven", and (bd), "One real tree for everything" (`docs/dreams/pyforge-steward.md`, the entry "The operator answers what the plan of the move to BMAD v7 left open"), the projection Story 43.3 built has no object after the move to BMAD v7: every skill is then a real folder under `.agents/skills/`, and `.claude/skills/` and `.devin/skills/` hold only links. The 18 tracked links under `.agents/skills/`, the generator's skill-link half and the tests that hold them stand as Stories 43.3 and 43.4 left them until Story 44.7 lands. That Story retires them and keys the parity guard of Story 43.4 on the real tree and on seven harnesses; the invariants card and the Cursor rule of Story 43.2 do not move. SCRIBE-CAP-27 is amended for it (the Spec memlog's entry of 2026-12-07).

Where Phase 3 starts:

- `AGENTS.md` is 61,856 bytes and 553 lines. Its `bmad:context` block alone is 20,365 bytes, more than the 16 KiB cap, and its SKF block is 7,117.
- Compaction drops rules on every harness.
- Antigravity and Codex find no skill: nothing is tracked under `.agents/skills`.
- Claude Code finds no station skill: each sits below depth 1 of `.claude/skills` (review A3, ruling D39).
- The parity meta-test checks no harness window, no skill path and no hook file.
- 85 team-relevant rules and three operator-only items still live only in one operator's personal memory.

Phase 3 of the harness-parity effort: one PR with doctor Epic 78, steward Epics 157 and 158, and marshal Epic 136 (ruling D30, amended the same day by D37 after the Fable review: the PR lands its ready Stories, and the blocked steward 158.3, 158.4 and 158.5 and marshal 136.3 each land later in their own PR). The review's rulings D39 (the eight station skills are also projected to depth 1 under `.claude/skills/`; one source file, reached by every harness) and D42 (the SCRIBE-CAP-27 render of the review's fixes) shape 43.2 to 43.4. The re-review of the fix commit (`ee376d331d`) brought D45 to D48. D45 touches no scribe Story. D46: SCRIBE-CAP-27 and SCRIBE-CAP-29 stay `shipped` for their built part, and each clause a 2026-11-30 amendment added reads `(unbuilt; Story 43.n)` until that Story lands. D47 applies the re-review's fixes:

- 43.1 measured its Read-on-trigger table: one observable-trigger row per relocated section put the root over 16,384 bytes (M1). Ruling D48 ("One index pointer row") keeps the table's nine rows and adds one pointer row to the index of `docs/reference/agents-md-on-trigger.md`, which carries each section's trigger: D48 summed about 15.9 KB, then about 490 bytes under the cap (the third look's re-budget below leaves about 210), at the stated cost that an agent must choose to open the index. The table never becomes one row: ruling D52 words D48 as nine rows plus one pointer row. 43.1 also names one post-cut home for each half of § Session guardrails (M3) and the snippets' tracked glob (M4);
- 43.2 anchors each card clause, not each item (M2);
- 43.3 alone owns the `.gitignore` comment (R1), carries steward's `test_skf_domain_skills.py` (R3), and records the loop homes' `marshal adapters sync` as an operator act (M7).

The third look at `61b3b08a40` brought D49 to D53. D49, D50 and D51 touch no scribe Story. D52 words D48 as 43.1 implements it: the root's Read-on-trigger table keeps its nine rows, the test-pinned estate-catalog row among them, plus one pointer row. D53 approves the render of the SPEC.md text the third look's fixes move; the scribe fixes move none. Its Mediums and Lows:

- 43.1 re-budgets § Behavioural guidelines and § How each harness from terse drafts (the root now sums to about 16.2 KB), and keeps 256 bytes for the blocked steward Stories' status lines: the draft and the final size each stop and ask above 16,128 bytes, and AC3 checks it, with the draft recorded before `ready-for-dev`. 43.1 also checks the twelve pitfall index rows, keeps Pre-PR item 10's sub-bullet shape and the six `CARD_ANCHORS` phrases inside the block, and runs its `tests/scripts` file in `pyforge-ci`;
- 43.2 keeps the observed `/compact` as a scrubbed transcript fixture that AC11 parses;
- 43.4 keeps 43.1's cap test and its message beside the D6 window row.

The fourth look at `af667ccc03` brought D57 to D59. D57 moves Cursor's re-verification out of steward 158.1 into a new steward Story, 158.7, which lands in its own later PR; 158.1 stays a 43.1 Dep and re-verifies Claude only. D58 touches no scribe Story. D59 approves the render of the SPEC.md text the fourth look's fixes move; the scribe fixes move none. Its findings on the 43.x Stories:

- F5: 43.1's 16,128-byte line binds its own cut only. The 256-byte reserve is the blocked steward Stories' to spend, up to D6's 16,384 bytes. 43.1's table gains a root-lines budget, about 197 of 199 lines.
- 43.1's stop-and-ask now needs proof (Medium). The draft is a tracked companion file, hashed in its bullet. A cap ruling is a bullet naming D<n> and its bytes, backed by a scribe memlog decision. The root table holds exactly ten rows, the nine kept `When` cells unchanged. 43.1 also names 16,128 as its own planning rule; no section-1 row sets it (Low).
- 43.2 names the five attachment fields it keeps, keeps the card path in `command`, and checks the fixture's scrub in a new AC13 (Low).
- 43.4's AC1 runs 43.1's kept cap test by name (Low).

The fifth look at `5719903647` brought D60 to D62. None touches a scribe Story: D60 and D61 settle Cursor's dispatch overlay and its `--approve-mcps` posture, and D62 renders `spec-pyforge-steward:STEWRD-CAP-186` and `spec-pyforge-steward:STEWRD-CAP-165`. Its findings on the 43.x Stories:

- A cap ruling, like the 16,128-byte line, binds 43.1's cut only: the blocked steward Stories' bound stays D6's 16,384 bytes under any ruling, so steward 158.3 to 158.5 AC8c and 43.1 read one bound (Medium).
- 43.1's AC3 checks all four managed-block markers in the final file, and reads the final bullet, the cap ruling and its memlog decision as the cut's commit left them, never the live files (Low).

The sixth look at `8c4eb8103d` brought D63 to D65. None touches a scribe Story: D63 and D64 settle how `prove-row` reads a pure-add hunk and a row's review follow-up, and D65 renders the text they move. Its one finding on the 43.x Stories, 43.3's line citation of `docs_skills_catalog.py`, holds on this branch and moves only when `main` is merged in; that merge re-cites it (Low).

The seventh look at `a68f8a10f1` brought D66 and D67. Neither touches a scribe Story: D66 orders each row-fixing Story's independent review, and its follow-ups, before any dependent Story's first commit, and no 43.x Story closes a row or sits in one's window; D67 renders any CAP text the look's fixes move, and the scribe fix moves none. Its one finding on the 43.x Stories: 43.1's AC18 read the nine kept `When` cells from the fixed commit `61a9c63eeb`, and now reads them at the branch's merge-base with `origin/main`, so the merge of `main` moves the base with it (Low).

**HARD boundaries:**
- The `bmad:context` block moves only through `bmad-project-context`, and the SKF block only through `skf-export-skill`; never by hand.
- The SKF index stays at the root (ruling D32), and about 10 KiB is a target, not a gate. 16,384 bytes and 199 lines are the only cap the parity module holds; the cut's draft is measured and recorded before 43.1 is `ready-for-dev` (review B10). Ruling D48 (re-review M1), worded by D52: the root's Read-on-trigger table keeps its nine rows plus one pointer row to the on-trigger doc's index, about 16.2 KB in all after the third look's re-budget. The cut keeps 256 bytes for the blocked steward Stories, which may spend it up to D6's 16,384 bytes, a bound no cap ruling for the cut lowers: if the measured draft, kept as a tracked companion file, or the final size passes 16,128 bytes, 43.1 stops and asks the operator and records an answer that lets it pass as `- cap ruling: D<n>, <bytes> bytes` and as a scribe memlog decision naming both; no saving is assumed that the draft has not measured.
- Within the PR, `AGENTS.md` is edited in this order: steward 157.3, 157.4, 158.1, 158.2 and 158.6, then scribe 43.3, 43.2, the 43.1 cut, and 43.4; doctor 78.2's and 78.3's SKF-line edits (each re-exports the doctor skill) land before 43.3, and so before 43.1's cut. The blocked 158.3 to 158.5 land later onto the cut file (D37).
- `/.agents/` stays ignored; tracked files under it are force-added, and marshal's loop-home projection keeps working: marshal Story 136.4's skills half lands first, in an earlier commit of the same PR. The `.gitignore` comment on `/.agents/` is 43.3's alone (re-review R1).
- Nested `AGENTS.md` files hold package-scoped rules only; no new nested file in this Epic.
- Capture hygiene: no secrets, decision-grade facts only, one reusable rule per record, every record with `--description`. A personal file is deleted only on the operator's yes in the session.
- No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-11-30 from the station Dream's entry of the same date, "every harness reads the whole contract, its card and its skills" (Phase 3 of "the rulings and the lessons reach every harness"), on the operator's rulings D6, D11, D13, D21, D28, D30, D31, D32 and D33 (the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`, sections 1, 4 and 6, Phase 3 items 12, 14, 14a, 19 and 21).

## Requirements

- SCRIBE-CAP-1: A developer or agent can capture a decision
- SCRIBE-CAP-27: The session contract reaches every harness from one file
- SCRIBE-CAP-29: the instruction surface is version-aware, not version-dependent (Claude Code's built-in `agents-md` mod, 2.1.277+)
- SCRIBE-REQ-16 (FR-16): `AGENTS.md` shall carry the session contract to every harness as the one file that writes it ← SCRIBE-CAP-27

## Done when

- Every story of this epic is done and requirements SCRIBE-CAP-1, SCRIBE-CAP-27, SCRIBE-CAP-29 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 43` (ledger key `epic-43`: done).
