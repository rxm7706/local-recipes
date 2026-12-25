---
id: 1
type: story
title: "a proof run asks a pack's questions with and without the pack"
parent: epic-a-pack-is-shown-to-help-or-not
covers: [SCRIBE-CAP-50, SCRIBE-REQ-37]
after: ['50.2', '52.3']
refined: true
hitl: true
risk: medium
flag-exempt: no-new-user-surface   # a script the repository runs on itself; it starts a session only with the operator's ask on its command line
---

# a proof run asks a pack's questions with and without the pack

## Description

On the operator's ask, a proof run asks each question of a pack in a fresh session that has the pack and in one that has none, and records both answers. The catalog shows each pack's last proof and marks a pack that gave no gain. A person gives the ask and reads the result.

## Requirements

- **SCRIBE-CAP-50 — with the pack:** WHEN the operator asks, the proof run shall ask each question of a pack in a fresh session that has the pack.
- **SCRIBE-CAP-50 — without the pack:** The proof run shall ask each question in a fresh session whose copy holds no file of the pack.
- **SCRIBE-CAP-50 — agrees:** The grading shall count an answer as agreeing when it holds every `Expect:` string of its question.
- **SCRIBE-CAP-50 — results:** The proof run shall write both answers of each question to a results file outside the tree.
- **SCRIBE-CAP-50 — row:** The proof run shall add one row to the proofs file: pack, date, harness, questions and both scores.
- **SCRIBE-CAP-50 — no ask:** IF the run is started without `--operator-ask`, THEN it shall exit 2 and start no session.
- **SCRIBE-CAP-50 — one harness:** The proof run shall take one harness for each run.
- **SCRIBE-CAP-50 — scratch copies:** The proof run shall work in scratch copies and change no tracked file but the proofs file.
- **SCRIBE-CAP-50 — tools:** Each session shall have the tools that read and search files, and no shell, edit or web tool.
- **SCRIBE-CAP-50 — transcripts:** WHERE the script launches no session of a harness, it shall grade transcripts the operator supplies.
- **SCRIBE-CAP-50 — catalog:** The catalog shall show each pack's last proof: its date, its harness and both scores.
- **SCRIBE-CAP-50 — no gain:** IF a pack's score with the pack is not above its score without it, THEN the catalog shall mark the pack.
- **SCRIBE-CAP-50 — grading offline:** The grading shall run on recorded transcripts and start no session.

## Invariants & Boundaries

- A person does part of this work: the operator gives the ask for a run and reads its result.
- The Story's own proof starts no session. It grades recorded transcripts.
- The copy without the pack lacks the pack's folder, its links and its pages under `docs/reference/knowledge/`.
- The script is `scripts/knowledge_proof.py`. It launches the harnesses `scripts/harness_live_probe.py` launches, and takes `--operator-ask` as that probe does.
- Must not change: a pack, on the strength of a proof. The catalog marks; the operator decides.
- Builds after Story 52.3, which edits the same generator.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| grading | recorded transcripts of a pack that helps and of one that does not | two scores each; the second pack is marked | `tests/scripts/test_knowledge_proof.py` (new) |
| agrees | an answer that holds every `Expect:` string in another letter case; one that lacks a string | agrees; does not | the same file |
| no ask | the script with no `--operator-ask` | exit 2; no process of a harness starts | the same file |
| without the pack | the copy the script makes for the second session | no file of the pack is in it | the same file |
| catalog | a fixture proofs file | the catalog shows the last proof of each pack | the generator's test |
| red first | the tests before the script exists | fail | shown in the Story's proof |

Verify: on recorded transcripts the grading test scores a run and marks a pack with no gain; without `--operator-ask` the script exits 2 and starts no process; the copy for the second session holds no file of the pack; the catalog's generator shows the last proof of a fixture pack

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-pack-is-shown-to-help-or-not/epic-a-pack-is-shown-to-help-or-not.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-50
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

## Notes

- Assumption: the script's name and the proofs file are the lead's design (AD-10).
- Unknown: does the knowledge-packs product's Spec keep this Story as written? It describes tooling that product would hold, and the operator ruled on 2026-12-25: 'Hold until product Spec (Recommended)'. The lead removes this line, and the question on the entry, when that Spec says what this Story becomes.
