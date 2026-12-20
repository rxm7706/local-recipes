---
title: '45.3: the pilot pair uses Task when available and HALTs when it is not'
type: feature
ticket: 3
created: '2026-09-16'
status: done
baseline_revision: 'a799295fd6'
review_loop_iteration: 0
followup_review_recommended: false
context: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Review must not silently skip on a no-Task Cursor surface.

**Approach:** Generated .mdc files instruct Task when available, HALT blocked/no subagents otherwise, forbid cursor-agent -p as a substitute, and reach team memory via Read/@file.

</intent-contract>

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `45-3-the-pilot-pair-uses-task-when-available-and-halts-when-it-is-not: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 45.3)

As an operator invoking `bmad-build-auto` from Cursor chat,
I want reviewer subagents to run through the Task tool when that tool is present, and
the workflow to HALT `blocked`/`no subagents` when it is not,
So that review never silently degrades. Team memory is reached by `alwaysApply` plus
`@file` / Read, never a claimed `@path` inline import.

**Type:** feature • **Effort:** M • **Deps:** S-45.1 • **FR/AD:** spec-bmad-cursor-interactive-routing CAP-2, CAP-3 (residual), CAP-4
**Surface:** the generated pilot `.mdc` files and any Cursor-facing note they carry;
no change to headless `cursor-agent -p` dispatch (Story 22.8).
**Given** Cursor Agent chat exposes the Task tool
**When** `bmad-build-auto` reaches a mandatory reviewer step
**Then** the step launches a context-free Task subagent and consumes the in-turn result
**Given** the running surface has no model-invoked Task tool (Ask, no-tools)
**When** that same step is reached
**Then** the workflow HALTs `blocked`/`no subagents` — it does not skip review and it
does not shell out to `cursor-agent -p` as a substitute reviewer (MARSHL-CAP-48a is out of
scope)
**And** team-memory content is reachable via `Read` or `@file` of
`.claude/memory/MEMORY.md`; no rule claims Claude Code's `@path` inline import
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-47` and `MARSHL-CAP-48`. Restored: `MARSHL-CAP-47` from `archive-v6/epics.md` line 6170 (Story 45.3's `**FR/AD:**` line: `spec-bmad-cursor-interactive-routing CAP-2`); `MARSHL-CAP-48` from `archive-v6/epics.md` line 6170 (Story 45.3's `**FR/AD:**` line: `CAP-3`).
