---
id: 3
type: story
title: "the standard says how knowledge packs grow"
parent: epic-a-knowledge-base-is-a-pack-every-harness-loads
covers: [SCRIBE-CAP-46, SCRIBE-REQ-38]
after: [1]
refined: false
hitl: false
risk: low
flag-exempt: docs-only   # one more case of a meta-test and three rules in a how-to; no command changes
---

# the standard says how knowledge packs grow

## Description

The pack standard caps the skill names knowledge takes, and the runbook says when a tool gets its own pack and when it joins a family pack. A full list is answered by a family pack, not by a higher number.

## Requirements

- **SCRIBE-REQ-38 — limit:** IF knowledge takes more than twelve skill names, THEN the pack-standard test shall fail and name the count.
- **SCRIBE-REQ-38 — one family:** The runbook shall say that one pack covers one tool family.
- **SCRIBE-REQ-38 — small snapshot:** The runbook shall say that a snapshot under 300 lines joins a family pack.
- **SCRIBE-REQ-38 — never a higher limit:** The runbook shall say that a full list is answered by a family pack, not by a higher limit.
- **SCRIBE-REQ-38 — catalog:** The catalog shall show how many of the twelve names are taken.

## Invariants & Boundaries

- The numbers twelve and 300 are the lead's. The operator confirms or changes them when approving this Story.
- The runbook arrives with Story 51.2 and the catalog with Story 52.2; this Story adds its lines to each once they exist.
- Must not change: an existing pack's name.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| at the limit | a fixture tree with twelve pack names | pass | the pack-standard test |
| over the limit | a fixture tree with thirteen pack names | fail; the message names the count | the test's negative case |
| rules | the runbook as landed | it holds the three rules | a search in the Story's proof |

Verify: the pack-standard test fails on a fixture tree with thirteen pack names and passes with twelve; the runbook holds the three rules

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-knowledge-base-is-a-pack-every-harness-loads/epic-a-knowledge-base-is-a-pack-every-harness-loads.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-REQ-38
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

## Notes

- Assumption: twelve names and 300 lines.
- Unknown: have Stories 51.2 and 52.2 landed? This Story adds lines to the runbook and the catalog.
