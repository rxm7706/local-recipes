---
title: 'Portal and Marshal inherit default recall'
type: feature
ticket: 1
created: '2026-09-13'
status: done
---

<intent-contract>

## Intent

Lock portal and Marshal recall argv to inherit SCRIBE-CAP-4. Add a Cursor rule
that points at the AGENTS session path.

## Boundaries & Constraints

**Always:** no `--kind` on those argv builders.

**Never:** portal redesign; `pyforge.scribe` import from django-scribe.

</intent-contract>

## Spec Change Log

- **2026-09-13:** implemented — argv locks + `.cursor/rules/scribe-recall.mdc`.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `2bf100082f` (2026-09-10, "Add regression
tests for deploy promotion clean-only gate (Story 12.1)."); also `e329c9424d` (2026-08-21, "steward: Story 12.1 done
(PR #605) — vanilla chart + OCP overlay landed"); also `473281c344` (2026-08-21, "steward: Story 12.1 spec finalize -
status done, triage log, auto run result"). Ledger row `12-1-portal-and-marshal-inherit-default-recall: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only —
see the landing commit(s) above. **Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `ready-for-dev` → `done` (ledger row `12-1-portal-and-marshal-inherit-default-recall: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 12.1)

**Type:** feature • **Effort:** S • **Deps:** S-8.5 • S-8.6 • **FR/AD:** `spec-scribe-portal-recall-defaults` CAP-1
**Surface:** `django-pyforge` `_grammar_recall`, `planning_graph.render_scribe_recall_argv`, `.cursor/rules/scribe-recall.mdc`
**Given** the portal job or Marshal retrieve **When** they build `scribe recall` argv **Then** they do not pass `--kind`
**And** Marshal may still pass `--scope`
**And** `.cursor/rules/scribe-recall.mdc` names the AGENTS session path
**And** django-scribe is not redesigned and does not import `pyforge.scribe`

## Covers

The entry covers `SCRIBE-CAP-21`.
