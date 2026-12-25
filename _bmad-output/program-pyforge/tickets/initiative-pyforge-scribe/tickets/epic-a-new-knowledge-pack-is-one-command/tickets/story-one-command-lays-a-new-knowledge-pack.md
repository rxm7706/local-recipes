---
id: 1
type: story
title: "one command lays a new knowledge pack"
parent: epic-a-new-knowledge-pack-is-one-command
covers: [SCRIBE-CAP-49, SCRIBE-REQ-35]
after: ['51.1', '51.2']
refined: true
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # a script the repository runs on itself, and its pixi task; no station command changes
---

# one command lays a new knowledge pack

## Description

`pixi run -e pyforge-guild knowledge-pack-new <pack>` lays a pack as the standard has it: the card, a snapshot with its record, the questions file, the links, the estate list's name and the registry row. The pack is a draft the checks name until it is filled.

## Requirements

- **SCRIBE-CAP-49 — lays:** WHEN a person runs `knowledge-pack-new` with a pack name, the script shall lay the card, one snapshot with its record, and the questions file.
- **SCRIBE-CAP-49 — template:** The script shall lay what `scripts/knowledge_pack_template/` holds, with the pack's name filled in.
- **SCRIBE-CAP-49 — registers:** The script shall add the pack's registry row, its link in each link folder and its name in the estate list's knowledge group.
- **SCRIBE-CAP-49 — draft:** The card the script lays shall read `draft: true` under `metadata`.
- **SCRIBE-CAP-49 — record:** The record the script lays shall hold `captured`, `refresh` and an empty `verified-against`.
- **SCRIBE-CAP-49 — options:** The script shall take the pack's owner, its refresh mode and its snapshot's file name, each with a default.
- **SCRIBE-CAP-49 — refuses:** IF the name exists or does not end in `-knowledge`, THEN the script shall exit 2 and write nothing.
- **SCRIBE-CAP-49 — runbook:** The runbook shall name the script as the first step of adding a pack, and the removal of `draft` as the last.
- **SCRIBE-CAP-49 — task:** `pixi run -e pyforge-guild knowledge-pack-new` shall run the script.
- **SCRIBE-CAP-49 — generated pages:** The Story shall regenerate `docs/how-to/pixi-tasks.md` and `environment.yaml`.

## Invariants & Boundaries

- The script is `scripts/knowledge_pack_new.py`. It is a script and no station command: scribe's package may name no harness folder (`test_no_harness_skill_path.py`), and an adopted repository can take a script as it takes the check.
- The template folder is the one source of a new pack's shape; marshal Story 143.1 holds the seed's template pack equal to it.
- The script lays a shape and writes no knowledge of a tool.
- Must not change: scribe's commands; what `skill-lock-check` judges.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| lays a pack | a scratch copy, `knowledge-pack-new demo-knowledge` | the files, the links, the list name and the registry row; the pack-standard test passes; `skill-lock-check` and `knowledge-currency-check` exit 0, and the check lists the draft | `tests/scripts/test_knowledge_pack_new.py` (new) |
| refuses | the same name again; a name without the ending | exit 2; nothing written | the same file |
| options | an owner, a refresh mode and a file name given | the row and the record hold them | the same file |
| runbook | the runbook as landed | its first step of adding a pack names the script, and its last removes `draft` | a search in the Story's proof |
| red first | the tests before the script exists | fail | shown in the Story's proof |

Verify: in a scratch copy `knowledge-pack-new` lays a pack on which the pack-standard test passes and `skill-lock-check` and `knowledge-currency-check` exit 0; a second run with the same name exits 2 and writes nothing; the runbook names the script as the first step of adding a pack

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-new-knowledge-pack-is-one-command/epic-a-new-knowledge-pack-is-one-command.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-49
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

## Notes

- Assumption: the script's name, the task's name and the template's folder are the lead's design (AD-10).
- Unknown: does the knowledge-packs product's Spec keep this Story as written? It describes tooling that product would hold, and the operator ruled on 2026-12-25: 'Hold until product Spec (Recommended)'. The lead removes this line, and the question on the entry, when that Spec says what this Story becomes.
