---
id: 1
type: story
title: "one pack proves the form: Kedro's three snapshots are a skill"
parent: epic-a-knowledge-base-is-a-pack-every-harness-loads
covers: [SCRIBE-CAP-46, SCRIBE-REQ-30]
after: []
refined: true
hitl: false
risk: medium
flag-exempt: docs-only   # a skill folder of documentation and a meta-test; no command and no runtime path changes
---

# one pack proves the form: Kedro's three snapshots are a skill

## Description

Kedro's three snapshots leave `.claude/docs/` as the `kedro-knowledge` pack: a card, the snapshots under `references/` with a record at each head, and the pack's questions. A meta-test holds the pack standard. Builds after steward Story 181.1, which lets the estate's list name a pack.

## Requirements

- **SCRIBE-CAP-46 — pack folder:** The repository shall hold the pack as `.agents/skills/kedro-knowledge/`, with a `SKILL.md`, a `references/` folder and a questions file.
- **SCRIBE-CAP-46 — card:** `SKILL.md` shall say when to open the pack, how to use each snapshot, how its sources rank and where each version is read.
- **SCRIBE-CAP-46 — name and description:** `SKILL.md` shall carry a `name` equal to its folder's name and a `description` that names Kedro, its datasets and plugins, and Kedro-Viz.
- **SCRIBE-CAP-46 — snapshots:** The three Kedro snapshots shall sit under `references/` with their bodies unchanged from `.claude/docs/`.
- **SCRIBE-CAP-46 — record:** Each snapshot shall carry at its head a record of its capture date, its refresh mode and the versions it was verified against.
- **SCRIBE-CAP-46 — questions:** The questions file shall hold at least ten questions, each with the snapshot file and the heading that answers it.
- **SCRIBE-CAP-46 — expect:** Each question shall carry an `Expect:` line whose strings are in the text under its source heading.
- **SCRIBE-CAP-46 — links:** `.claude/skills/` and `.devin/skills/` shall each hold a relative link to the pack.
- **SCRIBE-CAP-46 — pointers:** Each live file that named one of the three old paths shall name the pack.
- **SCRIBE-CAP-46 — standard, missing part:** IF a pack lacks a card, a snapshot record or a questions file, THEN the pack-standard test shall fail and name what it lacks.
- **SCRIBE-CAP-46 — standard, card size:** IF a pack's `SKILL.md` passes 150 lines, THEN the pack-standard test shall fail.
- **SCRIBE-CAP-46 — standard, dead citation:** IF a question cites a heading its snapshot does not have, THEN the pack-standard test shall fail.
- **SCRIBE-CAP-46 — standard, lost answer:** IF an `Expect:` string is not under its question's source heading, THEN the pack-standard test shall fail and name the question.
- **SCRIBE-CAP-46 — draft:** WHERE a card's `metadata` reads `draft: true`, the pack-standard test shall skip the count of questions.
- **SCRIBE-CAP-46 — file names:** Each snapshot shall keep under `references/` the file name it had in `.claude/docs/`.
- **SCRIBE-CAP-46 — estate list:** The Story shall add the pack's name to the knowledge group of `docs/governance/estate-skills.toml`.
- **SCRIBE-CAP-46 — catalogs:** The Story shall regenerate `docs/reference/skills-catalog.md` and `docs/reference/bmad-estate-llms-full.md`.
- **SCRIBE-CAP-46 — draft spine:** The django-kedro draft spine's lines that name the three Kedro files shall name the pack's files.
- **SCRIBE-CAP-46 — too few questions:** IF a pack's questions file holds fewer than ten questions, THEN the pack-standard test shall fail.

## Invariants & Boundaries

- Must not change: a snapshot's body below its record; the BMAD, conda-forge, Vizro and EGM files, which Story 50.2 moves.
- The three files leave `.claude/docs/` in this Story. Dated history keeps their old names.
- Builds after steward Story 181.1; this Story adds the pack's name to the group that Story makes.
- Of the django-kedro draft spine only the lines that name these three files change: three in its frontmatter and three links.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| present tree | the pack as landed | the pack-standard test passes; `skill-lock-check` exits 0 | pytest in scribe's `tests/meta`; `pixi run -e pyforge-guild skill-lock-check` |
| a part is missing | a fixture pack with no card, then no record, then no questions | fail; the message names the pack and the missing part | the test's own cases, on a folder the test makes |
| body unchanged | each snapshot against its file at the merge base, the record set aside | no difference | a diff in the Story's proof |
| pointers | a search of live files for the three old paths | no hit outside dated history | the test's search, with its kept list |
| card over the limit | a fixture card of 151 lines | fail | the test's negative case |
| questions | a fixture question that cites a missing heading; one whose `Expect:` string is not under its heading; a fixture file of nine questions | fail, each | the test's negative cases |
| draft | a fixture pack of two questions whose card reads `draft: true` | pass | the test's own cases |
| generated pages | the tree as landed | `docs-currency-check` reports nothing on the two regenerated pages | the detector, read from its exit code |

Verify: `skill-lock-check` exits 0 with the pack; the pack-standard test passes on the tree and fails on a fixture pack with no card, no record or no questions; every live pointer to the three files names the pack

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-knowledge-base-is-a-pack-every-harness-loads/epic-a-knowledge-base-is-a-pack-every-harness-loads.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-46
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

## Notes

- Assumption: the card's limit is 150 lines and a pack carries at least ten questions. Both numbers are the lead's.
- Unknown: has steward Story 181.1 landed? This Story needs the group that Story makes. The lead removes this line, and the entry's `unknown`, once it has.
- Unknown: does the knowledge-packs product's Spec keep this Story as written? It describes tooling that product would hold, and the operator ruled on 2026-12-25: 'Hold until product Spec (Recommended)'. The lead removes this line, and the question on the entry, when that Spec says what this Story becomes.
