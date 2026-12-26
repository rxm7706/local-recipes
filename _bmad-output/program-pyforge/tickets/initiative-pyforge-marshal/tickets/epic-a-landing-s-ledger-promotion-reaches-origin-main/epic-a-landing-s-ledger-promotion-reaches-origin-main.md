---
type: epic
title: "A landing's ledger promotion reaches origin/main, and a failed one is never silent (spec-pyforge-marshal CAP-277)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-277, MARSHL-REQ-223]
sources: []
companions: []
after: []
status: done
risk: low
---

# A landing's ledger promotion reaches origin/main, and a failed one is never silent (spec-pyforge-marshal MARSHL-CAP-277)

## Description

Minted 2026-09-28 (later) from marshal 64.1's landing, operator direction. PR #1647 merged (`b4d55afeea`), but the tracked ledger
still read `64-1 … backlog` on `origin/main`. Finalize's promotion push to `main` ran the repository's `pre-push` hook
(`spec-pyforge-steward:STEWRD-CAP-154`). The hook runs the full `pr-preflight` on the primary checkout, never on the pushed commit, and
the publish's 120 s git timeout killed the push, three times. `_promote_sprint_ledger` reported that as a WARN with its INTENT
unpaired, finalize exited 0 and journaled no finding, and `dispatch land` journaled `landed` / clean. Since the hook landed on
2026-09-20, 0 of 9 promotion intents in this checkout's journals reached `origin/main` (74 of 74 before it did). The six keys that
reached `done` since then did so by hand commits; 64.1 had not until this commit. A new epic because Epic 51 is `done`.

**HARD boundaries:**
- The pre-push hook is steward's and unchanged. The opt-out is the journaled one it sanctions, set for one push at a time, only
  for a commit whose paths the adapter has checked, and only with a reason naming the story. It is never a blanket skip.
- A promotion failure after the merge never rewrites the merge. It is reported through the result a finalize crash already gets,
  `MRS-DISP-020` / REFUSED, which Story 56.1 renders.
- A git process killed on timeout still leaves its hook's children running. That process primitive is `spec-pyforge-core`'s
  (`DW-marshal-git-timeout-orphans-hook-children-2026-09-28`), outside this epic.

## Outcome

Minted 2026-09-28 (later) from marshal 64.1's landing, operator direction.

## Requirements

- MARSHL-CAP-277: a landing's `done` mark reaches origin/main, and a failed one is never silent
- MARSHL-REQ-223 (FR-223): The landing shall publish the plan's `done` mark to `origin/main` and never fail silently ← MARSHL-CAP-277

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-277 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
