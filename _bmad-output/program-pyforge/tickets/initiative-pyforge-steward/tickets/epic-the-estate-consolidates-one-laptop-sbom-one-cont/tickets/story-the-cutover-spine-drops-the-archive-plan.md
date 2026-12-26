---
title: '67.8: The cutover spine drops the archive'
type: chore
ticket: 8
created: '2026-09-25'
status: done
baseline_revision: b564463700d509bd0189b23ed5d80172551338b4
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-unifying-strategy.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The spine still describes `local-recipes` as a read-only archive after Phase 6 (fnd:AD-1, the roles table, the Phase 6 node, the STEWRD-CAP-7 trace row, fnd:AD-21's wording).


## Boundaries & Constraints

**Always:**
- Spine changes go through `bmad-agent-architect` from its memlog.
- Re-stamp scoped: one `--spec` per Spec the detector names.
- Co-governor reconcile before landing: a memlog entry on every Spec `spec-surface-check` names, `git add`, then `python scripts/spec_surface_check.py --write-baseline --spec <project>/<spec>` per named Spec, re-run the check and read its exit code; never a bare stamp.

**Never:**
- Do not merge PRs #1563 / #1564 / #1576; port their payload by hand where this story names it.
- Do not flip any Epic 44 `blocked` key or `pyforge.cutover_root`.
- Do not hand-edit `sprint-status-ledger.yaml` or any initiative ticket.
- Do not edit `rxm7706/python-foundry`.
- Do not hand-edit the spine body.
- Do not run a bare `--write-baseline`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| spine re-rendered | grep for archive wording in the cutover section | no AD calls local-recipes archived or read-only | fail loud |

</intent-contract>

## Binding

Parent Spec capability: `spec-python-foundry-cutover fnd:CUTOVR-CAP-7 (retired)`.
Dream: `docs/dreams/pyforge-unifying-strategy.md` § *Where next* → *Consolidation — 2026-09-25*.
Ledger key: `67-8-the-cutover-spine-drops-the-archive`.
Ledger status at mint: `backlog`.

## Epic excerpt

**Type:** docs • **Effort:** S • **Deps:** — • **FR/AD:** fnd:CUTOVR-CAP-7 (retired) • fnd:AD-1, fnd:AD-21 • Spec
memlog 2026-09-25 (steps 3–4 note) **Surface:**
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md`
and its `.memlog.md`, through `bmad-agent-architect` (fnd:AD-1's "read-only at a pinned SHA after Phase 6" rule, the
three-roles table's Archive row, the Phase 6 diagram node, the `fnd:CUTOVR-CAP-7` trace row, and fnd:AD-21's naming of
the oracle).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (the station's `verify_commands`).

**Manual checks:**
- `pixi run -e pyforge-guild spec-surface-check` — expected: exit 0 after the scoped stamp.

## Auto Run Result

Status: done

Verification: `pyforge-steward-test` exit 0; `python scripts/spec_surface_reconcile.py` exit 0 (memlog reconcile on architecture memlog plus co-governors `spec-python-foundry-cutover`, `spec-pyforge-unifying-strategy`, `spec-pyforge-steward` — no `--write-baseline`).

Governed paths touched:
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md`
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/.memlog.md`

## Criteria (Story 67.8)

As the architect of record for the cutover,
I want the spine's decisions to stop describing `local-recipes` as a read-only archive,
So that no later story implements a Phase 6 the operator retired.

**Type:** docs • **Effort:** S • **Deps:** — • **FR/AD:** fnd:CUTOVR-CAP-7 (retired) • fnd:AD-1, fnd:AD-21 • Spec
memlog 2026-09-25 (steps 3–4 note) **Surface:**
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md`
and its `.memlog.md`, through `bmad-agent-architect` (fnd:AD-1's "read-only at a pinned SHA after Phase 6" rule, the
three-roles table's Archive row, the Phase 6 diagram node, the `fnd:CUTOVR-CAP-7` trace row, and fnd:AD-21's naming of
the oracle).

## Covers

The entry covers `CUTOVR-CAP-7`.
