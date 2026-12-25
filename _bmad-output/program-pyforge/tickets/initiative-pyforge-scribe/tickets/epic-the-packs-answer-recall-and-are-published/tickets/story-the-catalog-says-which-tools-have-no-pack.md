---
id: 3
type: story
title: "the catalog says which tools have no pack"
parent: epic-the-packs-answer-recall-and-are-published
covers: [SCRIBE-CAP-48, SCRIBE-REQ-36]
after: [2]
refined: true
hitl: false
risk: low
flag-exempt: no-new-user-surface   # rows in a governance file and more lines of a generated page
---

# the catalog says which tools have no pack

## Description

Each pack's registry row names the packages and tools it covers, and the operator keeps rows for the tools wanted next. The catalog lists each library and tool of the estate with its pack, or none.

## Requirements

- **SCRIBE-REQ-36 — covers:** Each pack's registry row shall name the packages it covers under `packages` and its other tools under `tools`.
- **SCRIBE-REQ-36 — libraries:** The catalog shall list each name the library catalog's parser returns, by section, with the pack that covers it, or none.
- **SCRIBE-REQ-36 — wanted tools:** The catalog shall list each tool the registry names as wanted, with the operator's reason.
- **SCRIBE-REQ-36 — the operator's rows:** The generator shall read the wanted rows and write none.
- **SCRIBE-REQ-36 — stale cover:** IF a row's `packages` names a package the library catalog lacks, THEN the generator's `--check` shall exit 1 and name it.
- **SCRIBE-REQ-36 — tools:** The generator shall judge no entry of `tools` against the tree.
- **SCRIBE-REQ-36 — count:** The catalog shall show how many packs the estate holds.
- **SCRIBE-REQ-36 — five packs:** The Story shall set `packages` and `tools` for each of the five packs.

## Invariants & Boundaries

- The library catalog is `docs/reference/library-llms-full.md` and its parser is `catalog_entries` of `scripts/llms_full_check.py`; this Story reads both and changes neither.
- A tool no environment holds, as the EGM plugin or a skill, goes under `tools`.
- The order of the wanted rows is the operator's.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| every name listed | the catalog as generated | each name the parser returns appears once, under its section, with a pack or none | the generator's test |
| stale cover | a registry row whose `packages` names a package the library catalog lacks | `--check` exits 1 and names it | negative case |
| tools | a `tools` entry that no environment holds | `--check` exits 0 | the generator's test |
| wanted rows | the registry before and after a `--write` | the wanted rows are unchanged | the generator's test |

Verify: the catalog lists every name the library catalog's parser returns, each with a pack or none; the generator's `--check` exits 1 when a row's `packages` names a package the library catalog lacks, and 0 for a `tools` entry no environment holds; the generator changes no wanted row

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-packs-answer-recall-and-are-published/epic-the-packs-answer-recall-and-are-published.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-REQ-36
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

## Notes

- Unknown: does the knowledge-packs product's Spec keep this Story as written? It describes tooling that product would hold, and the operator ruled on 2026-12-25: 'Hold until product Spec (Recommended)'. The lead removes this line, and the question on the entry, when that Spec says what this Story becomes.
