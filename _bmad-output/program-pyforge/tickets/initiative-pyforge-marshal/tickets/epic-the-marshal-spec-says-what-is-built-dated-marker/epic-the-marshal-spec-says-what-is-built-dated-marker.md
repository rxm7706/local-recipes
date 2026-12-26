---
type: epic
title: "The marshal Spec says what is built: dated markers, live names and the public contract (spec-pyforge-marshal:CAP-304; Spec-truth chores under spec-one-chain-per-station:CAP-6)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-304, MARSHL-CAP-305, MARSHL-CAP-208, MARSHL-CAP-227, MARSHL-CAP-23, MARSHL-REQ-148, MARSHL-REQ-158, MARSHL-REQ-177, MARSHL-REQ-246, MARSHL-REQ-247, MARSHL-REQ-248, MARSHL-REQ-249, MARSHL-REQ-250, MARSHL-REQ-251, MARSHL-REQ-252, MARSHL-REQ-253, MARSHL-REQ-254, MARSHL-REQ-60, MARSHL-CAP-206]
sources: []
companions: []
after: []
status: done
risk: low
---

# The marshal Spec says what is built: dated markers, live names and the public contract (spec-pyforge-marshal:MARSHL-CAP-304; Spec-truth chores under spec-one-chain-per-station:CHNSTN-CAP-6)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date, *The Spec says what marshal is, and its roots come
from one place*, and the operator's rulings of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md`, Realization log:
the 2026-11-10 entry, its addendum and its second addendum, "Accept all, run mint"). The cutover readiness audit at
`82a2b18828` found that the Spec does not describe marshal as built: 104 of 303 capabilities carry no marker, 49
(MARSHL-CAP-244..MARSHL-CAP-292) read `ready` with every citing story done, MARSHL-CAP-82 and MARSHL-CAP-93..MARSHL-CAP-96 still describe the Guildhall
console deleted on 2026-08-25, other capabilities name two detector scripts deleted on 2026-08-10, the packaging
Constraint says Python `>=3.12` and a `genesis` entry point, and the public contract (66 verb paths, the tool names, 46
flag keys, 333 diagnostic codes, two exit domains) is mostly absent. The epic mints spec-pyforge-marshal:MARSHL-CAP-304 (the
public contract is one companion, and a meta-test keeps it complete; memlog 2026-11-10, rendered by Story 114.1) and
carries the Spec-truth chores under spec-one-chain-per-station:CHNSTN-CAP-6 and spec-one-chain-per-station:CHNSTN-CAP-9. **HARD
boundaries:** the initiative ticket is never hand-edited (memlog entry, then the anchored script render, both self-validate passes
logged as memlog events; the per-PR approval of 2026-11-10); a marker is `(ready <date>)`, `(shipped <date>)` or
`(retired <date>[: <reason>])` with an optional qualifier, never a separate never-built marker; a capability never built routes `B-only`
when a live `blocked` or `backlog` story carries it and reads `(retired 2026-11-10: never built)` when none does; no new
behaviour, verb or kill switch.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date, *The Spec says what marshal is, and its roots come from one place*, and the operator's rulings of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md`, Realization log: the 2026-11-10 entry, its addendum and its second addendum, "Accept all, run mint").

## Requirements

- MARSHL-CAP-304: marshal's public contract is one companion, and a meta-test keeps it complete
- MARSHL-CAP-305: marshal's suite is an oracle off the monorepo
- MARSHL-CAP-208: Marshal shall declare the required checks, merge strategy and label rules, including repo-specific ones, as landing policy
- MARSHL-CAP-227: No read of run state from a home directory shall remain in the fleet outside the publisher
- MARSHL-CAP-23: Marshal shall enforce the thin-wrapper property mechanically
- MARSHL-REQ-148 (FR-126): Marshal shall give seed failures distinct, documented non-zero exit codes per failure mode: conformance, precondition and internal error ← MARSHL-CAP-13
- MARSHL-REQ-158 (FR-136): Marshal shall mark a landed ticket's plan `done` mechanically at landing ← MARSHL-CAP-229
- MARSHL-REQ-177 (FR-155): A check shall fail when a capability is present in one of the CLI and the tool surface and absent from the other ← MARSHL-CAP-23
- MARSHL-REQ-246 (FR-246): Marshal's initiative folder shall carry a `contract.md` that lists every CLI verb path and every `marshal-mcp` tool, kept complete by the suite ← MARSHL-CAP-304
- MARSHL-REQ-247 (FR-247): Marshal's suite shall have a package half that reads nothing in the repository outside the package, and a live-tree half ← MARSHL-CAP-305
- MARSHL-REQ-248 (FR-248): The dispatch landing shall read Doctor's spec-surface verdict from Doctor's own command output, never by import ← MARSHL-CAP-261
- MARSHL-REQ-249 (FR-249): A read of the loop home or of a run-state file outside the publisher shall fail marshal's suite unless the line is tagged ← MARSHL-CAP-227
- MARSHL-REQ-250 (FR-250): The suite shall fail when the leaf's public surface is missing from its companion contract ← spec-pyforge-core:CORE-CAP-12
- MARSHL-REQ-251 (FR-251): One leaf function shall return the root of record, that root's forge repository slug and the source of the answer ← spec-pyforge-core:CORE-CAP-13
- MARSHL-REQ-252 (FR-252): The core suite shall have a package half that passes from a copy of the package alone, and a live-tree half ← spec-pyforge-core:CORE-CAP-14
- MARSHL-REQ-253 (FR-253): The suite shall fail when the kit's public surface is missing from its companion contract ← spec-pyforge-testing-charter:TEST-CAP-6
- MARSHL-REQ-254 (FR-254): The kit's suite shall have a package half that passes with no host package on the path, and a live-tree half ← spec-pyforge-testing-charter:TEST-CAP-7
- MARSHL-REQ-60 (FR-59): Marshal shall compose the rules a repository demands for landing from the policy layers, with per-key provenance ← MARSHL-CAP-9, MARSHL-CAP-206, MARSHL-CAP-208
- MARSHL-CAP-206: `marshal land` shall be the one verb behind the landing door once the PR-lifecycle Spec specifies what landing requires

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-304, MARSHL-CAP-305 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): this Epic waits on Epic 115, 117, 118 in the initiative's `tickets.toml`, so the breakdown puts it after those Epics; the epic-level `after` lines record the waits that its Stories' `after` already named; Stories 114.2 and 114.3 wait on Story 116.1, which stays a note on their entries by ruling (dr).
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
