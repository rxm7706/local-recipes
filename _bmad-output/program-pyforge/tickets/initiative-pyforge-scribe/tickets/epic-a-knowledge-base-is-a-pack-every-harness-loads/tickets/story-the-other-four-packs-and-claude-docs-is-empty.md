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
flag-exempt: docs-only   # four skill folders of documentation, pointers and a guard test; no command changes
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
- **SCRIBE-CAP-46 — conda-forge record:** The conda-forge snapshot shall keep its `verified-against:` record unchanged.
- **SCRIBE-CAP-46 — empty folder:** `.claude/docs/` shall hold no tracked file.
- **SCRIBE-CAP-46 — guard:** IF a tracked file outside the guard's kept list names `.claude/docs/`, THEN the guard test shall fail and name the file and the line.
- **SCRIBE-CAP-46 — kept list:** The guard's kept list shall name dated history only: Dream entries, memlogs, plans and result files at done, archives and CHANGELOG history lines.
- **SCRIBE-CAP-46 — team memory:** Each team-memory record and hub line that named an old path shall name the pack.
- **SCRIBE-CAP-46 — hub lines:** Each changed hub line shall equal its record's description.
- **SCRIBE-CAP-46 — companions:** The companions of SCRIBE-CAP-44 and SCRIBE-CAP-45 shall name the packs in place of `.claude/docs/` and of a card under `docs/reference/`.
- **SCRIBE-CAP-46 — instruction pages:** The on-trigger page and the instruction notes shall name the packs.
- **SCRIBE-CAP-46 — baseline:** The v6 path baseline shall hold the BMAD snapshot's key at its new path.

## Invariants & Boundaries

- Must not change: a snapshot's body; what the conda-forge currency test compares. This Story moves that test's path only, in a `retro(cfe):` commit with its CHANGELOG entry; Story 51.1 replaces the test.
- The companions change through `bmad-agent-po`, with the decision on the initiative's memlog first.
- The draft of the django-kedro spine links to these files; its three relative links are re-pointed and nothing else of that draft is touched.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| empty folder | `git ls-files .claude/docs` | prints nothing | the guard test |
| old path named | a fixture file that names `.claude/docs/` outside the kept list | fail; the message names the file and the line | the guard test's negative case |
| dated history | a Dream entry that names the old path | pass | the guard test's kept-list case |
| pointers resolve | the tree as landed | the team-memory currency test, `docs-currency-check` and `governance-currency-check` report nothing | scribe's `tests/meta`; the two detectors, each read from its exit code |

Verify: `git ls-files .claude/docs` prints nothing; the guard test fails on a fixture file that names the old folder outside the kept list; the team-memory currency test, `docs-currency-check` and `governance-currency-check` report nothing; the companions of SCRIBE-CAP-44 and SCRIBE-CAP-45 name the packs

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-knowledge-base-is-a-pack-every-harness-loads/epic-a-knowledge-base-is-a-pack-every-harness-loads.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-46
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
