---
title: '44.4: marshal watch report is viewable in the portal'
type: feature
ticket: 4
created: '2026-09-15'
status: done
baseline_revision: '640b7ef224'
review_loop_iteration: 0
followup_review_recommended: false
context: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Watching a run still required a terminal after Story 44.1.

**Approach:** Add `watch_report` next to `chrome_home`, route
`/stations/marshal/watch/`, and render Story 44.1's report via
`PortalClient.call` (no `pyforge.*` import in the view).

## Boundaries & Constraints

**Always:**
- Same marshal station role as `chrome_home`.
- Selection is `project` / `run` / `fleet` query parameters.
- Report shape is Story 44.1's envelope.

**Never:**
- Never import `pyforge.*` from `views.py`.
- Never open raw HTTP from the portal.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Marshal role + project/run | GET watch/?project=&run= | Renders completions / delta / running / queue / action | Injected job in tests |
| Wrong station role | steward role | 403 | n/a |

</intent-contract>

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `44-4-marshal-watchs-report-is-viewable-in-the-portal: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 44.4)

As an operator using the browser portal,
I want to see `marshal watch`'s report for a project or run I select, without a terminal,
So that watching a run doesn't require CLI access.

**Type:** feature • **Effort:** M • **Deps:** S-44.1 • **FR/AD:** spec-marshal-run-watch CAP-5
**Surface:** `src/shared/packages/django-marshal/src/django_marshal_portal/views.py` (new view,
alongside `chrome_home`) and `urls.py` (new route).
**Given** Story 44.1 has landed
**When** an operator selects a project/run in the portal
**Then** the new view renders Story 44.1's report for that selection, with no terminal required
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-158`. Restored: `MARSHL-CAP-158` from `archive-v6/epics.md` line 6103 (Story 44.4's `**FR/AD:**` line: `spec-marshal-run-watch CAP-5`).
