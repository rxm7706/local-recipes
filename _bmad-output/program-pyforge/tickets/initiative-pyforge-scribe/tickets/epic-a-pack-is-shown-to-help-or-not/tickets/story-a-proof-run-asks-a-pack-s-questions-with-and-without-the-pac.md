---
id: 1
type: story
title: "a proof run asks a pack's questions with and without the pack"
parent: epic-a-pack-is-shown-to-help-or-not
covers: [SCRIBE-CAP-50, SCRIBE-REQ-37]
after: ['50.2', '52.2']
refined: false
hitl: true
risk: medium
flag:
  key: pyforge.scribe.knowledge_proof
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "no proof run exists; a pack's questions are held by the pack-standard test and asked of no session"
  cleanup: "90 days after the flag is ON in every environment (Q4); scribe files the removal story"
---

# a proof run asks a pack's questions with and without the pack

## Description

On the operator's ask, a proof run asks each question of a pack in a fresh session that has the pack and in one that has none, and records both answers. The catalog shows each pack's last proof and marks a pack that gave no gain. A person gives the ask and reads the result.

## Requirements

- **SCRIBE-CAP-50 — with the pack:** WHEN the operator asks, the proof run shall ask each question of a pack in a fresh session that has the pack.
- **SCRIBE-CAP-50 — without the pack:** The proof run shall ask each question in a fresh session that has no pack.
- **SCRIBE-CAP-50 — record:** The proof run shall record both answers for each question and whether each agrees with the pack's answer.
- **SCRIBE-CAP-50 — no ask:** IF the run is started without the operator's ask, THEN it shall exit non-zero and start no session.
- **SCRIBE-CAP-50 — one harness:** The proof run shall take one harness for each run.
- **SCRIBE-CAP-50 — scratch copy:** The proof run shall work in a scratch copy and leave the tree unchanged.
- **SCRIBE-CAP-50 — catalog:** The catalog shall show each pack's last proof: its date, its harness and both scores.
- **SCRIBE-CAP-50 — no gain:** IF a pack's score with the pack is not above its score without it, THEN the catalog shall mark the pack.
- **SCRIBE-CAP-50 — grading offline:** The grading shall run on recorded transcripts and start no session.

## Invariants & Boundaries

- A person does part of this work: the operator gives the ask for a run and reads its result.
- The Story's own proof starts no session. It grades recorded transcripts.
- Must not change: a pack, on the strength of a proof. The catalog marks; the operator decides.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| grading | recorded transcripts of a pack that helps and of one that does not | two scores each; the second pack is marked | `tests/scripts/test_knowledge_proof.py` (new) |
| no ask | the command with no operator ask | non-zero; no process of a harness starts | the same file |
| catalog | a fixture proofs file | the catalog shows the last proof of each pack | the generator's test |
| red first | the tests before the script exists | fail | shown in the Story's proof |

Verify: on recorded transcripts the grading test scores a run and marks a pack with no gain; without the operator's ask the command exits non-zero and starts no process; the catalog's generator shows the last proof of a fixture pack

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-pack-is-shown-to-help-or-not/epic-a-pack-is-shown-to-help-or-not.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-50
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

## Notes

- Assumption: the script's name, the proofs file and the flag's key are the lead's proposal.
