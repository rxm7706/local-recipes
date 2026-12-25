---
id: 2
type: story
title: "the standard says how knowledge packs grow"
parent: epic-a-new-knowledge-pack-is-one-command
covers: [SCRIBE-REQ-38]
after: [1]
refined: true
hitl: false
risk: low
flag-exempt: no-new-user-surface   # one more case of a meta-test and three rules in a how-to
---

# the standard says how knowledge packs grow

## Description

The pack standard caps the skill names knowledge takes, and the runbook says when a tool gets its own pack and when it joins a family pack. A full list is answered by a family pack, not by a higher number.

## Requirements

- **SCRIBE-REQ-38 — limit:** IF the estate list's knowledge group names more than twelve packs, THEN the pack-standard test shall fail and name the count and the limit.
- **SCRIBE-REQ-38 — one family:** The runbook shall say that one pack covers one tool family.
- **SCRIBE-REQ-38 — small snapshot:** The runbook shall say that a snapshot under 300 lines joins a family pack.
- **SCRIBE-REQ-38 — never a higher limit:** The runbook shall say that a full list is answered by a family pack, not by a higher limit.

## Invariants & Boundaries

- The numbers twelve and 300 are the operator's ruling of 2026-12-25: '12 packs, 300 lines (Recommended)'.
- Builds after Story 54.1, which edits the same runbook; the runbook arrives with Story 51.2.
- Must not change: an existing pack's name.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| at the limit | a fixture tree whose group names twelve packs | pass | the pack-standard test |
| over the limit | a fixture tree whose group names thirteen | fail; the message names the count and the limit | the test's negative case |
| rules | the runbook as landed | it holds the three rules | a search in the Story's proof |

Verify: the pack-standard test fails on a fixture tree with thirteen pack names and passes with twelve; the runbook holds the three rules

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-new-knowledge-pack-is-one-command/epic-a-new-knowledge-pack-is-one-command.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-REQ-38
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

## Notes

- Unknown: does the knowledge-packs product's Spec keep this Story as written? It describes tooling that product would hold, and the operator ruled on 2026-12-25: 'Hold until product Spec (Recommended)'. The lead removes this line, and the question on the entry, when that Spec says what this Story becomes.
