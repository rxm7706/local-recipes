---
id: 1
type: story
title: "living pages name the result file"
parent: epic-living-pages-name-the-result-file
covers: [SCRIBE-CAP-51]
after: []
refined: true
hitl: false
risk: medium
flag-exempt: docs-only   # living-page wording; no behaviour a flag could switch
context: ["docs/dreams/pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-living-pages-name-the-result-file/epic-living-pages-name-the-result-file.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md", "AGENTS.md", "CLAUDE.md", "docs/MAP.md", "docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md", "docs/how-to/use-claude-duet-with-pyforge.md", "docs/reference/story-spec-flag-block.md", "docs/reference/agents-md-on-trigger.md", "docs/reference/agent-instruction-notes.md", "docs/explanation/the-tier-model-and-data-flow.md"]
surface: ["CLAUDE.md", "docs/MAP.md", "docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md", "docs/how-to/use-claude-duet-with-pyforge.md", "docs/reference/story-spec-flag-block.md", "docs/reference/agents-md-on-trigger.md", "docs/reference/agent-instruction-notes.md", "docs/explanation/the-tier-model-and-data-flow.md", "_bmad/custom/bmad-agent-po.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# living pages name the result file

## Description

Several living pages still tell a builder to write a Story plan first, or name the plan without the result file. A 7.3 Story may hold its status in `story-<slug>-result.md`. `AGENTS.md` already names that result file. The Duet how-to still waits on pull request 58.

This Story names these living pages: `CLAUDE.md`, `docs/MAP.md`, `docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md`, `docs/reference/story-spec-flag-block.md`, `docs/reference/agents-md-on-trigger.md`, `docs/reference/agent-instruction-notes.md`, and `docs/explanation/the-tier-model-and-data-flow.md`. The Duet how-to is `docs/how-to/use-claude-duet-with-pyforge.md`.

Wrong page wording sends a builder to a missing plan, so risk is medium.

## Requirements

- **SCRIBE-CAP-51 — living pages:** Each living page listed in this Story's Description shall name `story-<slug>-result.md` beside `story-<slug>-plan.md`.
- **SCRIBE-CAP-51 — MAP line:** The `docs/MAP.md` line that names Story tickets and plans shall name `story-<slug>-result.md` beside `story-<slug>-plan.md`.
- **SCRIBE-CAP-51 — plan first:** The execution-branch how-to shall not tell a builder to write the Story's plan first.
- **SCRIBE-CAP-51 — notes page:** Scribe shall append a dated note on `docs/reference/agent-instruction-notes.md` that names `story-<slug>-result.md` beside `story-<slug>-plan.md`.
- **SCRIBE-CAP-51 — 2026-12-17 note:** The 2026-12-17 note on `docs/reference/agent-instruction-notes.md` shall keep its words.
- **SCRIBE-CAP-51 — Duet mission:** The Duet how-to shall link the mission on the `main` blob URL.
- **SCRIBE-CAP-51 — Duet wait:** The Duet how-to shall not wait on pull request 58.
- **SCRIBE-CAP-51 — dated records:** Dated Dreams, memlogs and historical records shall keep their words.

## Invariants & Boundaries

- Must not change: `AGENTS.md` item 2, which already names the result file.
- Not in this Story: moving the knowledge packs, and rewriting dated records.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| living pages | a re-read of each living page listed in Description | each names `story-<slug>-result.md` beside `story-<slug>-plan.md` | re-read |
| MAP line | the `docs/MAP.md` line that names Story tickets and plans | that line names `story-<slug>-result.md` beside `story-<slug>-plan.md` | re-read |
| plan first | the execution-branch how-to | it does not say to write the Story's plan first | re-read |
| notes page | `docs/reference/agent-instruction-notes.md` | a dated 2026-12-29 note names `story-<slug>-result.md` beside `story-<slug>-plan.md` | re-read |
| 2026-12-17 note | that page's 2026-12-17 note | its words stay as written | re-read |
| Duet mission | the Duet how-to | the mission link is the `main` blob URL | re-read |
| Duet wait | the whole Duet how-to | it does not wait on pull request 58 | re-read |
| dated records | Dreams, memlogs and historical records | their words stay as written | re-read |

Verify: a re-read finds each Description living page naming `story-<slug>-result.md` beside `story-<slug>-plan.md`, the MAP.md Story-tickets line naming those filenames, a new dated note on agent-instruction-notes.md naming those filenames, the execution-branch how-to not saying to write the Story's plan first, and the Duet how-to linking the mission on the main blob URL without waiting on pull request 58

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-living-pages-name-the-result-file/epic-living-pages-name-the-result-file.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-51
- dream — docs/dreams/pyforge-scribe.md, 2026-12-29
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, Currency reconciliation — 2026-12-29 (SCRIBE-CAP-51)

## Notes

- Decision: 2026-12-29 — Operator: "Yes: tighten 71.1 to the Dream lines, then re-show for approval."
- Decision: 2026-12-29 — Operator: "Append a new dated note naming the result file; leave the 2026-12-17 note as written."
- Decision: 2026-12-29 — Operator: "The MAP.md line that names Story tickets and plans must itself name the result file."
- Decision: 2026-12-29 — Operator: "The mission link must be the main blob URL."
- Decision: 2026-12-29 — Operator: "Only the words \"write the Story's plan first\"."
- Decision: 2026-12-29 — Operator: "approved"
