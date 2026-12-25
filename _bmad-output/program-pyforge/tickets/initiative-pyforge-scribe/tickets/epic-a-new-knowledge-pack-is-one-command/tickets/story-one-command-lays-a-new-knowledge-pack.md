---
id: 1
type: story
title: "one command lays a new knowledge pack"
parent: epic-a-new-knowledge-pack-is-one-command
covers: [SCRIBE-CAP-49, SCRIBE-REQ-35]
after: ['51.1', '51.2']
refined: false
hitl: false
risk: medium
flag:
  key: pyforge.scribe.knowledge_scaffold
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "scribe has no knowledge command; a pack is laid by hand from the runbook"
  cleanup: "90 days after the flag is ON in every environment (Q4); scribe files the removal story"
---

# one command lays a new knowledge pack

## Description

`scribe knowledge new` lays a pack as the standard has it: card, a snapshot with its record, the questions file, the links, the estate list's name and the registry row. The pack is a draft the checks name until it is filled.

## Requirements

- **SCRIBE-CAP-49 — lays:** WHEN a person runs `scribe knowledge new` with a pack name, Scribe shall lay the card, one snapshot with its record, and the questions file.
- **SCRIBE-CAP-49 — registers:** The command shall add the pack's registry row, its two links and its name in the estate's list.
- **SCRIBE-CAP-49 — draft:** The registry row the command adds shall read `draft = true`.
- **SCRIBE-CAP-49 — draft and the standard:** WHILE a row reads `draft = true`, the pack-standard test shall skip the count of questions for that pack.
- **SCRIBE-CAP-49 — draft is listed:** The currency check shall list each draft pack.
- **SCRIBE-CAP-49 — refuses:** IF the name exists or does not end in `-knowledge`, THEN the command shall exit non-zero and write nothing.
- **SCRIBE-CAP-49 — flag off:** WHILE the flag is off, the command shall exit non-zero and write nothing.
- **SCRIBE-CAP-49 — runbook:** The runbook shall name the command as the first step of adding a pack.
- **SCRIBE-CAP-49 — contract:** Scribe's contract page and its contract tests shall hold the new command.

## Invariants & Boundaries

- Must not change: scribe's other commands or their exit codes.
- What the command lays is the template pack `marshal seed` lays (marshal Story 143.1), which reads it from here.
- The command lays a shape and writes no knowledge of a tool.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| lays a pack | a scratch copy, the flag on, `scribe knowledge new demo-knowledge` | the files, the links, the list name and a draft row; the pack-standard test passes; `skill-lock-check` exits 0 | `src/shared/packages/pyforge-scribe/tests/unit/test_knowledge_new.py` (new) |
| refuses | the same name again; a name without the ending | non-zero; nothing written | the same file |
| flag off | the flag off | non-zero; nothing written | the same file |
| red first | the tests before the command exists | fail | shown in the Story's proof |

Verify: in a scratch copy the command lays a pack on which the pack-standard test passes and `skill-lock-check` exits 0; a second run with the same name exits non-zero and writes nothing; `knowledge-currency-check` lists the draft; with the flag off the command writes nothing

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-new-knowledge-pack-is-one-command/epic-a-new-knowledge-pack-is-one-command.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-49
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

## Notes

- Assumption: the command's name and the flag's key are the lead's proposal. The flag is registered in the four places `docs/reference/story-spec-flag-block.md` names.
