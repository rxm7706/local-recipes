---
id: 3
type: story
title: "the catalog says which tools have no pack"
parent: epic-the-packs-answer-recall-and-are-published
covers: [SCRIBE-CAP-48, SCRIBE-REQ-36]
after: [2]
refined: false
hitl: false
risk: low
flag-exempt: docs-only   # rows in a governance file and more lines of a generated page
---

# the catalog says which tools have no pack

## Description

Each pack's registry row names the packages and tools it covers, and the operator keeps rows for the tools wanted next. The catalog lists each library and tool of the estate with its pack, or none.

## Requirements

- **SCRIBE-REQ-36 — covers:** Each pack's registry row shall name the packages and tools the pack covers.
- **SCRIBE-REQ-36 — libraries:** The catalog shall list each library family of the library catalog with the pack that covers it, or none.
- **SCRIBE-REQ-36 — wanted tools:** The catalog shall list each tool the registry names as wanted, with the operator's reason.
- **SCRIBE-REQ-36 — the operator's rows:** The generator shall read the wanted rows and write none.
- **SCRIBE-REQ-36 — stale cover:** IF a pack covers a package the estate no longer holds, THEN the generator's `--check` shall exit 1 and name it.

## Invariants & Boundaries

- The library catalog is `docs/reference/library-llms-full.md`; this Story reads it and does not change it.
- The order of the wanted rows is the operator's.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| every family listed | the catalog as generated | each library family of the library catalog appears once, with a pack or none | the generator's test |
| stale cover | a registry row that covers a package no environment holds | `--check` exits 1 and names it | negative case |
| wanted rows | the registry before and after a `--write` | the wanted rows are unchanged | the generator's test |

Verify: the catalog lists every library family of the library catalog, each with a pack or none; the generator's `--check` exits 1 when a pack covers a package the estate no longer holds; the generator changes no wanted row

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-packs-answer-recall-and-are-published/epic-the-packs-answer-recall-and-are-published.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-REQ-36
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
