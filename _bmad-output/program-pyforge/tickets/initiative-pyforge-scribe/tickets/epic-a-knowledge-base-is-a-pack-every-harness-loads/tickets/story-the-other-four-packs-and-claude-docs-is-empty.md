---
id: 2
type: story
title: "the other four packs, and `.claude/docs/` is empty"
parent: epic-a-knowledge-base-is-a-pack-every-harness-loads
covers: [SCRIBE-CAP-46, SCRIBE-REQ-30]
after: [1]
refined: true
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # four skill folders of documentation, pointers, a guard test and one job's paths; no command changes
---

# the other four packs, and `.claude/docs/` is empty

## Description

BMAD v7, conda-forge upstream, Vizro and EGM become packs, the cards of 2026-12-22 and 2026-12-23 become their packs' cards, and every live pointer moves. `.claude/docs/` holds no tracked file and a test keeps it so.

## Requirements

- **SCRIBE-CAP-46 — four packs:** The repository shall hold `bmad-v7-knowledge`, `conda-forge-upstream-knowledge`, `vizro-knowledge` and `egm-knowledge`, each passing the pack standard.
- **SCRIBE-CAP-46 — cards:** The cards of 2026-12-22 and 2026-12-23 shall be the `SKILL.md` of their packs.
- **SCRIBE-CAP-46 — pointer pages:** `docs/reference/` shall keep a pointer page for each of the two cards.
- **SCRIBE-CAP-46 — every harness:** Each card shall name no harness as its only reader.
- **SCRIBE-CAP-46 — EGM:** `egm-knowledge` shall say in its `compatibility` field that its review steps are for Claude Code with the EGM plugin.
- **SCRIBE-CAP-46 — conda-forge record:** The conda-forge snapshot's record shall keep its five pins and gain `captured` and `refresh`.
- **SCRIBE-CAP-46 — empty folder:** `.claude/docs/` shall hold no tracked file.
- **SCRIBE-CAP-46 — guard:** IF a file of the live set names a path under `.claude/docs/`, THEN the guard test shall fail and name the file and the line.
- **SCRIBE-CAP-46 — live set:** The guard shall read the live set that AD-10 names.
- **SCRIBE-CAP-46 — lane:** The station-tests job that runs scribe's meta tests shall start on a change to any folder the guard reads.
- **SCRIBE-CAP-46 — retired names:** Each reason in `team_memory_retired_names.toml` that named the BMAD snapshot's old path shall name the pack.
- **SCRIBE-CAP-46 — team memory:** Each team-memory record and hub line that named an old path shall name the pack.
- **SCRIBE-CAP-46 — hub lines:** Each changed hub line shall equal its record's description.
- **SCRIBE-CAP-46 — companions:** The companions of SCRIBE-CAP-44 and SCRIBE-CAP-45 shall name the packs in place of `.claude/docs/` and of a card under `docs/reference/`.
- **SCRIBE-CAP-46 — instruction pages:** The on-trigger page and the instruction notes shall name the packs.
- **SCRIBE-CAP-46 — baseline:** The v6 path baseline shall hold the BMAD snapshot's key at its new path.
- **SCRIBE-CAP-46 — links and list:** Each of the four packs shall have its two links and its name in the estate list's knowledge group.
- **SCRIBE-CAP-46 — sibling names:** Each snapshot line that names a sibling snapshot's file shall name it where it now sits.
- **SCRIBE-CAP-46 — catalogs:** The Story shall regenerate `docs/reference/skills-catalog.md` and `docs/reference/bmad-estate-llms-full.md`.
- **SCRIBE-CAP-46 — taking a pack:** The harness how-to shall give the Skills CLI command that takes a pack from this repository.

## Invariants & Boundaries

- Must not change: a snapshot's body, but for the lines that name a sibling snapshot's file; what the conda-forge currency test compares. Under the conda-forge-expert skill this Story changes the path that test reads and the skill's own pointers to the snapshot (`SKILL.md`, `INDEX.md`), in a `retro(cfe):` commit with its CHANGELOG entry; Story 51.1 replaces the test.
- The companions change through `bmad-agent-po`, with the decision on the initiative's memlog first.
- Outside the live set, and so left as written: the planning store, Dreams, memlogs, archives, CHANGELOG history, snapshot bodies and the pages generated from them. The guard test and `test_instruction_surface_parity.py` name the old folder to hold it retired, and are outside it too.
- The Skills CLI command is written, not run: it needs the network.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| empty folder | `git ls-files .claude/docs` | prints nothing | the guard test |
| old path named | a fixture file of the live set that names `.claude/docs/` | fail; the message names the file and the line | the guard test's negative case |
| dated history | a Dream entry that names the old path | pass | the guard test's case for a file outside the live set |
| pointers resolve | the tree as landed | the team-memory currency test, `docs-currency-check` and `governance-currency-check` report nothing | scribe's `tests/meta`; the two detectors, each read from its exit code |
| five packs | the tree as landed | `skill-lock-check` exits 0; the pack-standard test passes on all five | the check, and scribe's `tests/meta` |
| bodies | each moved snapshot against its file at the merge base, the record and sibling names set aside | no difference | a diff in the Story's proof |
| EGM | `egm-knowledge/SKILL.md` | its `compatibility` field names Claude Code and the EGM plugin | the pack-standard test |
| lane | the workflow as landed | steward's trigger-map test passes with the guard in the tree | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` |
| cards | each of the four cards | none names a harness as its only reader; `egm-knowledge` alone carries `compatibility` | the pack-standard test |
| catalogs | the two catalogs as regenerated | each lists the five packs; `detectors-ci` reports nothing on them | the detectors, read from the exit code |
| taking a pack | the harness how-to | it holds the Skills CLI command | a search in the Story's proof |

Verify: `git ls-files .claude/docs` prints nothing; the guard test fails on a fixture file of the live set that names the old folder; `skill-lock-check` exits 0 with five packs; the team-memory currency test, `docs-currency-check` and `governance-currency-check` report nothing; the companions of SCRIBE-CAP-44 and SCRIBE-CAP-45 name the packs

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-knowledge-base-is-a-pack-every-harness-loads/epic-a-knowledge-base-is-a-pack-every-harness-loads.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-46
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25

## Notes

- `bmad-v7-knowledge` begins with `bmad-`, which the skills catalog and the governance check read as an installer's skill. The Story checks how each lists it and says so in its proof.
