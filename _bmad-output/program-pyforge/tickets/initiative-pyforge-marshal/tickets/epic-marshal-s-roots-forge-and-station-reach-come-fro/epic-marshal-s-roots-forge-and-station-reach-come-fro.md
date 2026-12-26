---
type: epic
title: "Marshal's roots, forge and station reach come from their seams, and its guards can fire (fixes under CAP-13, CAP-23, CAP-208, CAP-227, CAP-229 and CAP-261)"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-158, MARSHL-REQ-249, MARSHL-REQ-248, MARSHL-REQ-148, MARSHL-REQ-177, CORE-CAP-13, MARSHL-REQ-60]
sources: []
companions: []
after: []
status: done
risk: low
---

# Marshal's roots, forge and station reach come from their seams, and its guards can fire (fixes under MARSHL-CAP-13, MARSHL-CAP-23, MARSHL-CAP-208, MARSHL-CAP-227, MARSHL-CAP-229 and MARSHL-CAP-261)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date and ruling 2 of 2026-11-10 (`pyforge.cutover_root`
means the writer lock and the root of record; marshal's default forge remote is one of its three consumers). The audit
at `82a2b18828` confirmed five defects at marshal's roots and entry points: three landing loaders index
`Path(__file__).resolve().parents[8]`; the loop-home guard exempts every line holding a string, so it cannot fire, and
`marshal watch` reads `~/.bmad-loops` and ignores `BMAD_LOOP_HOME_ROOT`; the dispatch landing imports
`pyforge.doctor.sources.chain` from the worktree; `marshal-mcp` lists 11 tools and registers 8, and seed's exit codes 5
and 10 reach the shell as 2; the forge slug is a literal in four modules. Each is fixed under the capability that
shipped it (Epic 82's precedent): no CAP is minted, and the amendment text rides Story 114.1's render. **HARD
boundaries:** no new kill switch (ruling 5 of the second addendum; DW-marshal-115-4-2 records the inventory debt at
Story 116.5); no new `MRS-*` code; marshal imports no `pyforge.doctor` module; no marshal module holds a repository slug;
the loop homes' git remotes are not switched; the station-package directory stays B's to settle (DW-marshal-115-4-1).

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date and ruling 2 of 2026-11-10 (`pyforge.cutover_root` means the writer lock and the root of record; marshal's default forge remote is one of its three consumers).

## Requirements

- CUTOVR-CAP-8: The root-of-record flag is the writer lock.
- MARSHL-REQ-158 (FR-136): Marshal shall mark a landed ticket's plan `done` mechanically at landing ← MARSHL-CAP-229
- MARSHL-REQ-249 (FR-249): A read of the loop home or of a run-state file outside the publisher shall fail marshal's suite unless the line is tagged ← MARSHL-CAP-227
- MARSHL-REQ-248 (FR-248): The dispatch landing shall read Doctor's spec-surface verdict from Doctor's own command output, never by import ← MARSHL-CAP-261
- MARSHL-REQ-148 (FR-126): Marshal shall give seed failures distinct, documented non-zero exit codes per failure mode: conformance, precondition and internal error ← MARSHL-CAP-13
- MARSHL-REQ-177 (FR-155): A check shall fail when a capability is present in one of the CLI and the tool surface and absent from the other ← MARSHL-CAP-23
- CORE-CAP-13: `pyforge.core.cutover_root.root_of_record(path=None)` shall return the root of record, `local-recipes` or `foundry`, read from `pyforge.cutover_root`
- MARSHL-REQ-60 (FR-59): Marshal shall compose the rules a repository demands for landing from the policy layers, with per-key provenance ← MARSHL-CAP-9, MARSHL-CAP-206, MARSHL-CAP-208

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): Epic 114, 116, 117 wait on it in the initiative's `tickets.toml`, so the breakdown puts it before those Epics; the epic-level `after` lines record the waits that its Stories' `after` already named; Story 115.4's wait on Story 117.2 stays as a note on its entry by ruling (dr).
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
