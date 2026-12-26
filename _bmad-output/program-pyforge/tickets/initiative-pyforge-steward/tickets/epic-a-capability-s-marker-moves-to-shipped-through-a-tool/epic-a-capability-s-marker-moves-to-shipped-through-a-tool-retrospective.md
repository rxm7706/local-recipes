---
epic: epic-a-capability-s-marker-moves-to-shipped-through-a-tool
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: steward Epic 179, a capability's marker moves to shipped through a tool

## Epic summary

- Tickets: one Story, 179.1, `done` (`tickets.py status` on the epic folder: total 1, done 1). No `built` row and no pending ticket.
- Built by `f6dfe2ce` (the finding), `11e6e328` (`--ship`), `953eb587` (the backfill), `2eb1b043` (coverage through a requirement line), `60141086` (the qualifiers), `d7f410a3` and `56af808e`, all on 2026-12-24.
- Review: two rounds, `FAIL (code)` then `FAIL (wording)`; the lead corrected the text and closed it under the operator's rule for this effort (the result file, `## Review`). The `Verdict: PASS` line there is not a reviewer's.
- Criteria: declared, the epic file's `## Requirements` and `## Done when`.
- Sources checked: the epic file, its `.memlog.md` and `tickets.toml`; the Story and result files; the commits above; `cutover_ledger_check.py`, the id-map script (`scripts/capability_id_map.py`), the two test files by name, `AGENTS.md:8` and `docs/how-to/one-chain-station-ops.md:55`; the steward ledger; the two review reports (session files, not tracked).

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: moving a marker shows the open rows.** `why_not_shipped` (`cutover_ledger_check.py:390`) and the id-map script's `ship_markers` judge the marker and the Stories' statuses and read no deferred-work ledger, while the finding's text offers `--ship` (`cutover_ledger_check.py:603`). In this effort `STEWRD-CAP-197`, `CORE-CAP-17` and `SCRIBE-CAP-38` were moved and then sent back to `ready` (`60141086`, `d7f410a3`), and `MARSHL-CAP-314` was moved at the closeout and sent back because two clauses of its success text were not met (`0d94217f`). The first review also found `STEWRD-CAP-200` reading `shipped` while its success line was not met; the second found that closed. Proposed: `--ship` lists the open rows that name the capability or a covering Story, and refuses until the caller says they were read.
2. **Reviewer and brief guidance: run the detectors the Story's own files can turn red.** The first review found that the change itself turned `deferred-work` red (a `resolution:` line with no test node) and `home-path-citations` red (the new result file), and the builder's gate table named neither. The first full gate later read a sample capability id in the same result file as a citation (`0d94217f`). Proposed: `docs/reference/agent-brief-template.md` names those two detectors, and the citation test, for a lane that writes a result file or resolves a row.
3. **Reviewer guidance: a verdict line says who gave it.** The result file ends `Verdict: PASS` after two failed rounds; marshal Story 142.5's record says in the same case that no reviewer gave the verdict. Proposed: every record closed under the wording rule says so beside the verdict, and the rule itself gets a memlog decision line (the same item as steward Epic 173's third).

## Optional code follow-ups

- `covering_stories` reads a requirement trace from the first line of a `- ` item only. The second review showed `--ship` moving the marker of a fixture capability with a `done` Story of its own while its requirement's Story read `in-progress`, when the trace used a `spec-…:CAP-n` form, was wrapped, or sat under `*`; it found none of these forms among the store's 647 arrow lines. No change was made, and I found no ledger row.
- The first review found three kinds of `covers` the rule does not read (a Story file's own, an unlisted epic folder, an initiative-level entry); the docstring of `covering_stories` names them, as accepted.

## Verdict

`accepted-with-open-items`. What a closure check has to weigh, by `## Done when` line:

1. Story 179.1 done: holds.
2. The check fails on a stale `ready` marker: the finding is at `cutover_ledger_check.py:603` and its test at `test_cutover_ledger_check.py:484`; the red run is recorded (5 failed, 138 passed). I did not run it.
3. The tool writes and refuses: the `--ship` tests of `test_capability_id_map.py`, with a recorded red and green run. I did not run them.
4. On the tree the check exits 0: recorded at exit 0 with 0 findings and 153 warnings. **I did not run it**, and `0d94217f` changed a marker afterwards. Eight rows stay `ready` with a qualifier written by hand, which the check passes over; the how-to names the hand edit as the exception (`DW-steward-179-1-2`, resolved). `953eb587` says `--ship` wrote each marker it moved; `60141086` moves `DOCTOR-CAP-103` and does not say whether the tool did.

- The result file says the success clauses of the 47 moved capabilities were read against open rows and not proved by runs of their own checks.
- Not found: any record of the whole suites, the full `pr-preflight` or `spec_surface_check.py` that the result file leaves to the lead.
- Open deferred rows naming the Story: `DW-steward-179-1-1` (low), a fold of one Spec put back drops the other Specs' map rows. No row of medium or higher severity names the epic.
- Requirement copies: `STEWRD-CAP-215`, `STEWRD-REQ-86` and `STEWRD-REQ-87` equal the initiative ticket's lines.
- Left to the operator: `STEWRD-CAP-191` and `STEWRD-CAP-193` read `operator act open` (`DW-steward-164-7-2`).

## Assumptions

- The scope is the epic alone. The marshal-only drift stage of the retrospective skill does not apply.
- No test, check or gate was run for this file; `tickets.py status` and reads of the tree are all that ran.
- The review reports are session files; what is taken from them is restated by round because the files will not outlive the effort.
