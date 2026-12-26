---
story: 18.1
spec: scribe-recall-mode-wiring
status: done
type: chore
ticket: 1
---

# Story 18.1 — Retrieve and sessions pass mode planning

Implements `spec-scribe-recall-mode-wiring` CAP-1..3. Portal mode stays
optional. Do not `marshal factory drain` this story.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `e4ea62cfae` (2026-09-07, "feat(herald):
Story 18.1 -- the first station video renders from Herald's studio"). Ledger row
`18-1-retrieve-and-sessions-pass-mode-planning: done`. **Verification:** the station's `verify_commands` ran in the
landing session; the durable record here is git only — see the landing commit(s) above. **Follow-up review
recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 18.1)

**Type:** feature • **Effort:** S • **Deps:** S-16.1 • **FR/AD:** `spec-scribe-recall-mode-wiring` CAP-1, CAP-2, CAP-3
**difficulty:** easy
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/planning_graph.py`, `src/shared/packages/django-pyforge/src/django_pyforge/assertion/client.py`, `AGENTS.md`, `.cursor/rules/scribe-recall.mdc`
**Given** Story 16.1 shipped `--mode` and Marshal retrieve still inherits the default bag
**When** this story lands
**Then** `render_scribe_recall_argv` appends `--mode planning`, may still append `--scope`, never appends `--kind`, and does not default to `--mode code`
**And** `recall_cli_argv` with no mode has neither `--mode` nor `--kind`; `mode=planning|memory|code` appends that `--mode`
**And** `AGENTS.md` session path and `.cursor/rules/scribe-recall.mdc` show `--mode planning` on the decision command

## Covers

The entry covers `SCRIBE-CAP-22`, `SCRIBE-CAP-23` and `SCRIBE-CAP-24`.
