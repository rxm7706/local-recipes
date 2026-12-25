---
id: 1
type: story
title: "the skill's body is short, and no rule is lost"
parent: epic-the-conda-forge-expert-skill-loads-a-short-body
covers: [MASON-CAP-38, MASON-REQ-65]
after: []
refined: true
hitl: false
risk: high
flag-exempt: no-new-user-surface   # text moves between files of one skill, with one meta-test; a script changes only the paths it reads and the places it cites
---

# the skill's body is short, and no rule is lost

## Description

`SKILL.md` of conda-forge-expert keeps when to use the skill, the rules that hold for every recipe and where each other part is. Every other part moves to a file the body names, with its heading and its wording kept.

## Requirements

- **MASON-CAP-38 — size:** `SKILL.md` of conda-forge-expert shall hold at most 500 lines.
- **MASON-CAP-38 — what the body says:** The body shall say when to use the skill, the rules for every recipe and the file that holds each other part.
- **MASON-CAP-38 — where a part goes:** Each part that leaves the body shall sit in one file under `reference/`, `guides/` or `quickref/`, with its heading and its wording kept.
- **MASON-CAP-38 — one level:** The body shall name each such file itself.
- **MASON-CAP-38 — no heading lost:** IF a heading of the old body is in no file of the skill, THEN the meta-test shall fail and name it.
- **MASON-CAP-38 — size test:** IF `SKILL.md` passes 500 lines, THEN the meta-test shall fail.
- **MASON-CAP-38 — citations:** Each live file of the repository that cited a line or a section of the old body shall cite the new place.
- **MASON-CAP-38 — commit:** The change shall be a `retro(cfe):` commit with its CHANGELOG entry.
- **MASON-CAP-38 — lanes:** `test-ci-meta` shall pass.
- **MASON-CAP-38 — readers follow:** Each script and test that reads a part from `SKILL.md` shall read it from the file that now holds it.

## Invariants & Boundaries

- Must not change: the wording of a rule or a gotcha, a template, an example, or what a script does. A script changes only the paths it reads a part from and the places its messages cite. No text is removed.
- Snapshot bodies and dated history keep their citations.
- The old body is `SKILL.md` as it stood on 2026-12-25, at commit `0adce81e` of `main`; the meta-test reads its headings from a list written from that commit.
- The critical constraints a recipe session needs before its first action stay in the body.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| size | the body as landed | at most 500 lines; the meta-test passes | pytest in the skill's `tests/meta` |
| a heading is lost | a copy of the skill with one moved part deleted | fail; the message names the heading | the meta-test's negative case |
| citations | a search of the repository for citations of the old body's lines | each names the new place | the Story's proof, with the search's command and output |
| lane | the tree as landed | `test-ci-meta` passes | the lane, read from its exit code |
| the gotcha catalog | the tree as landed | `test_failure_catalog_freshness.py` passes with the gotchas read from their new file | the skill's `tests/meta` |

Verify: a meta-test of the skill fails when `SKILL.md` passes 500 lines and when a heading of the body of 2026-12-25 is in no file of the skill; `test-ci-meta` passes; each file that cited a line of the old body cites the new place

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-conda-forge-expert-skill-loads-a-short-body/epic-the-conda-forge-expert-skill-loads-a-short-body.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/capabilities-pyforge-mason/capabilities-pyforge-mason.md, MASON-CAP-38
- dream — docs/dreams/pyforge-mason.md, 2026-12-25

## Notes

- A check beyond the criteria, because the risk is high: a session that did not make the change picks ten rules of the old body at random and finds each in the new files with the same wording.
- The entry carries a plan checkpoint: the plan of the split is shown before any file moves.
- Unknown: has scribe Story 51.1 landed? It edits the same skill's `SKILL.md`, `INDEX.md` and CHANGELOG. The lead removes this line, and the entry's `unknown`, once it has.
