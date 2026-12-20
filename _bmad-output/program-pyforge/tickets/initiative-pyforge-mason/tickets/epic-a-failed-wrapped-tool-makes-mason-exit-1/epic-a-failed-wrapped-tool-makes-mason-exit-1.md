---
type: epic
title: "A failed wrapped tool makes mason exit 1 (spec-pyforge-mason CAP-2, CAP-5)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-2, MASON-CAP-5]
sources: []
companions: []
after: []
status: done
risk: low
---

# A failed wrapped tool makes mason exit 1 (spec-pyforge-mason MASON-CAP-2, MASON-CAP-5)

## Description

Minted 2026-11-25 from the station Dream's entry of the same date on the operator rulings of 2026-11-25, in session: "fix all these issues / left open items", naming `DW-mason-41-1-1`, and on that row: "Exit 1 on failure". Story 41.1 closed the review's finding as not a defect because `contract.md` § *Exit codes* stated the old exit, and left the decision to the operator. This Epic is a contract change: the Spec's two capabilities, AD-4, `contract.md`, the compiled station skill, the code and the test that pinned exit 0 move together.
**HARD boundaries:**
- One rule and no exception list: a verb that wraps a tool exits 1 when that tool's return code is non-zero, and `recipe submit` exits 1 when its ship state is `failed`. Mason does not interpret the code.
- No exit code is added and `exit_codes.py` stays the one owner; `not_attempted`, `pending` and `terminal` still exit 0, and `doctor` still always exits 0.
- The result is still rendered whole: the envelope's `status` stays `ok` and `data` still carries the return code or the state, and a non-zero return code is never raised.
- `SPEC.md` moves only by its memlog and the re-derive; no flag is added.

## Outcome

Minted 2026-11-25 from the station Dream's entry of the same date on the operator rulings of 2026-11-25, in session: "fix all these issues / left open items", naming `DW-mason-41-1-1`, and on that row: "Exit 1 on failure".

## Requirements

- MASON-CAP-2: `mason recipe`: the lifecycle, as a product face
- MASON-CAP-5: the CLI shell and output contract
- UNIFY-CAP-20: A start tool does the work it names, from one closed table.

## Done when

- Every story of this epic is done and requirements MASON-CAP-2, MASON-CAP-5 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 42` (ledger key `epic-42`: done).
