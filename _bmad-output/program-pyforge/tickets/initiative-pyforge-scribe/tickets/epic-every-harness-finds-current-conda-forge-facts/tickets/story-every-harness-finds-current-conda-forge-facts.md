---
id: 1
type: story
title: "every harness finds current conda-forge facts"
parent: epic-every-harness-finds-current-conda-forge-facts
covers: [SCRIBE-CAP-45, SCRIBE-REQ-28]
after: []
refined: true
hitl: false
risk: low
---

# every harness finds current conda-forge facts

## Description

A dated snapshot, a harness-neutral operating card and the pointers to both let Claude, Cursor, Copilot and Devin use current conda-forge upstream facts. Story 48.2 reads the versions this Story records.

## Requirements

- **SCRIBE-CAP-45 — snapshot:** The snapshot shall record, under `verified-against:`, the rattler-build, conda-smithy, pixi and Python-floor versions it was read against.
- **SCRIBE-CAP-45 — corrections:** The snapshot's fact sections shall state each fact a verification lane corrected in its corrected form.
- **SCRIBE-CAP-45 — findings:** The snapshot shall list each of the 145 findings in one row with its severity, claim, verdict, method and status.
- **SCRIBE-CAP-45 — card:** WHEN a session on any named harness starts conda-forge work, the operating card shall send it to the conda-forge-expert skill first.
- **SCRIBE-CAP-45 — verify first:** The operating card shall name the command that checks a claim before it enters a recipe.
- **SCRIBE-CAP-45 — pointers:** WHEN an agent follows the on-trigger page's conda-forge entry, that entry shall point at the card and the snapshot.
- **SCRIBE-CAP-45 — no second rulebook:** IF a sentence restates a rule of the conda-forge-expert skill, THEN the card shall leave it out and point at the skill.

## Invariants & Boundaries

- Must not change: a file of the conda-forge-expert skill, a pin, `AGENTS.md`, `CLAUDE.md`, a recipe.
- No upstream page is copied whole, and no retrieval vendor is added.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| snapshot | `.claude/docs/cfe-upstream-knowledge-base.md` | frontmatter `verified-against:` holds four versions | read |
| findings | the snapshot's cross-reference table | 145 rows, each id once, verdict counts as the lanes' files give them | script over the table and the five verdict files |
| card | `docs/reference/cfe-upstream-agent-card.md` | names the skill's `SKILL.md` first; `sources:` and `verified:` present | read; `docs-currency` |
| pointers | `docs/reference/agents-md-on-trigger.md` | one entry points at the card and the snapshot | read |
| map | `docs/map.yaml`, `docs/MAP.md` | the card listed, owner scribe, authored | `docs-map-hygiene` |
| record | the `skills-tooling` hub | one reference record names the card and the snapshot | scribe's team-memory meta-tests |

Verify: the snapshot holds a `verified-against:` record and a table of 145 findings; the card names the skill first; the on-trigger page points at both; docs/map.yaml lists the card; one team-memory reference record names them; docs-map-hygiene and docs-currency report nothing on the new pages

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-finds-current-conda-forge-facts/epic-every-harness-finds-current-conda-forge-facts.md
- dream — docs/dreams/pyforge-scribe.md, 2026-12-23
