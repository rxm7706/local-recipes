---
type: epic
title: "The CFE rebuild — pilot slice, parallel-run, and the re-scope gate"
parent: initiative-pyforge-mason
covers: [MASON-CAP-15]
sources: []
companions: []
after: []
status: done
risk: low
---

# The CFE rebuild — pilot slice, parallel-run, and the re-scope gate

## Description

**Value delivered.** The feasibility spike of `spec-conda-forge-expert-rebuild`, decomposed
through its own re-scope gate and NO further. **Operator directives (2026-08-10,
in-session): (1) "the current conda-forge-expert skill is unsustainable — we rebuild and
shift to using the mason rebuilt version"; (2) cutover shape = PARALLEL-RUN both, cut over
at the end** — chosen over per-slice cutover with the atlas precedent on the table, and
survivable only with the three MASON-CAP-16 mitigations: the equivalence harness (divergence reds
CI), the dual-landing rule (Rule-2 knowledge lands in both homes while parallel), and the
detector-enforced end cutover (the campaign cannot close until every caller flips and
legacy retires). AD-15 (amended) sanctions this effort as the CFE surface's writer under
these gates; the mason-CLI effort (Epics 1-5) remains wrap-only; the live skill stays
authoritative for all conda-forge work at every commit until the end cutover. The end
cutover itself is decomposed later, from 6.4's decision — it is this epic's declared
terminal obligation, not its scope.

## Outcome

Value delivered.

## Requirements

- MASON-CAP-15: The recipe-generation slice shall be compiled as a Skill-Forge-authored replacement and parallel-validated while the live original stays authoritative (retired, campaign closed).

## Done when

- Every story of this epic is done and requirements MASON-REQ-1, MASON-REQ-2, MASON-REQ-3, MASON-REQ-4, MASON-REQ-5, MASON-REQ-6, MASON-REQ-7, MASON-REQ-8, MASON-REQ-9, MASON-REQ-10, MASON-REQ-11, MASON-REQ-12, MASON-REQ-13, MASON-REQ-14, MASON-REQ-15, MASON-REQ-16, MASON-REQ-17, MASON-REQ-18, MASON-REQ-19, MASON-REQ-20, MASON-REQ-21, MASON-REQ-22, MASON-REQ-23, MASON-REQ-24, MASON-REQ-25, MASON-REQ-26, MASON-REQ-27, MASON-REQ-28, MASON-REQ-29, MASON-REQ-30, MASON-REQ-31, MASON-REQ-32, MASON-REQ-33, MASON-REQ-34, MASON-REQ-35, MASON-REQ-36, MASON-REQ-37, MASON-REQ-38, MASON-REQ-39, MASON-REQ-40, MASON-REQ-41, MASON-REQ-42, MASON-REQ-43, MASON-REQ-44, MASON-REQ-45, MASON-REQ-46, MASON-REQ-47, MASON-REQ-48, MASON-REQ-49, MASON-REQ-50 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 6` (ledger key `epic-6`: done).
