---
title: '59.5: Atlas, doctor, warden and the steward operator duties each have a how-to'
type: chore
ticket: 5
created: '2026-11-17'
status: done
story: 59-5-atlas-doctor-warden-and-the-steward-operator-duties-each-have-a-how-to
spec: spec-pyforge-doctor
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: docs-only   # documentation pages only; no runtime path (roster list)
surface:
  - 'docs/how-to/**'
  - 'docs/map.yaml'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/prd-pyforge-doctor-2026-07-25/prd-pyforge-doctor-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md
  - docs/dreams/pyforge-doctor.md
  - docs/MAP.md
  - docs/_STYLE_GUIDE.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Three stations have no task page at all, and most steward duties are reachable only through a generated table of flags.

**Approach:** Write from `--help` and the contract, never from memory; group by task; stamp each page against the CLI module that defines its verbs.

Ledger key: `59-5-atlas-doctor-warden-and-the-steward-operator-duties-each-have-a-how-to`.
Type / Effort / Deps: chore / M / —.

### Living CAP citations

- **`spec-pyforge-doctor` DOCTOR-CAP-84** — documentation currency; amended 2026-11-17: every authored page is stamped or declares its detector, the currency classes fail, the workflow inventory is generated, package-level pages fold into the quadrants.

## Boundaries & Constraints

**Always:**
- Check every command, path, flag, count and link in a page against the tree before its stamp moves; keep `sources:` narrow (the file a page restates, not a hub file).
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never hand-edit a generated page, the generated section of `docs/MAP.md`, a compiled station skill, a `SPEC.md` or `sprint-status-ledger.yaml`.
- Never run a bare `spec_surface_check.py --write-baseline`; Story 59.8 stamps each governing Spec scoped, once, last.
- Never move a station's code, CLI or capability to make a page true: fix the page.

## Acceptance Criteria

**Given** no how-to or tutorial names `pyforge atlas`, `pyforge doctor` or `pyforge warden`, and about twenty steward duties appear only in the generated cheat sheet
**When** new how-to pages are written from each CLI's `--help` and its contract, grouped by task, each stamped with the CLI module it documents as its source
**Then** each of the three stations and the steward duties an operator runs are named in a how-to; a duty that is operator-consent only says an agent runs its plan form; a duty left to the cheat sheet is listed with its reason in the PR body
**And** no new page restates an existing how-to; it links to it

- **AC1 — Each station is named in a how-to.** Expected: prints 3 lines, none 0.

  ```bash
  for s in atlas doctor warden; do grep -rl "pyforge $s" docs/how-to | wc -l; done
  ```

- **AC2 — The new pages are registered.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild docs-map-hygiene-check
  ```

- **AC3 — The flag gate passes this story's spec.** Expected: exit 0; the printed JSON object has "verdict": "pass".

  ```bash
  pixi run --frozen -e pyforge-guild flag-gate-check -- --spec "$(ls _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/spec-59-5-*.md)"
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-doctor DOCTOR-CAP-84 (amended 2026-11-17); FR-17 ← DOCTOR-CAP-84.
- Dream: `docs/dreams/pyforge-doctor.md` § *Realization log*, the 2026-11-17 (the full documentation refresh) entry; operator ruling of 2026-11-17.
- Epic: Epic 59, minted with this story.
- Ledger key: `59-5-atlas-doctor-warden-and-the-steward-operator-duties-each-have-a-how-to` (`backlog`).
- Deps: —.
- Surface: `marshal-policy.toml` `[epic_surfaces]."59"`.
- Minted 2026-11-17 in the chain commit of the integration branch `docs-full-refresh-2026-11-17`, the first commit of the branch.

## Notes

- One integration branch and one PR carry Stories 59.1 to 59.8 (operator ruling 2026-11-17). Stories 59.1 to 59.6 run in parallel on disjoint files; 59.7 lands on a tree its source already reads green; 59.8 runs last.
- Measured at main `33c96fd0bb`: 57 authored pages, 19 stamped, 17 of those stale, 38 unstamped; 6 generated; 7 pointers.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code (never through a pipe).

**Run before the push:**
- `pixi run --frozen -e pyforge-guild chain-completeness-check`, `story-status-check`, `flag-gate-check` — expected: exit 0 each.

## Spec Change Log

- 2026-11-17: minted from the station Dream's 2026-11-17 entry (the full documentation refresh) and the operator's ruling of 2026-11-17.

## Criteria from v6 epics.md (Story 59.5)

As the operator who has a task and a station CLI,
I want a how-to for atlas, for doctor, for warden, and for the steward duties an operator runs,
So that the cheat sheet is not the only page that names them.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-doctor DOCTOR-CAP-84 (amended 2026-11-17); FR-17 ← DOCTOR-CAP-84; AD-1
**Flag:** `flag-exempt: docs-only` (documentation pages only; no runtime path (roster list))
**Surface:** `docs/how-to/**`, `docs/map.yaml`
**Spec:** `planning-artifacts/specs/spec-59-5-atlas-doctor-warden-and-the-steward-operator-duties-each-have-a-how-to.md`
**Given** no how-to or tutorial names `pyforge atlas`, `pyforge doctor` or `pyforge warden`, and about twenty steward duties appear only in the generated cheat sheet
**When** new how-to pages are written from each CLI's `--help` and its contract, grouped by task, each stamped with the CLI module it documents as its source
**Then** each of the three stations and the steward duties an operator runs are named in a how-to; a duty that is operator-consent only says an agent runs its plan form; a duty left to the cheat sheet is listed with its reason in the PR body
**And** no new page restates an existing how-to; it links to it
**Status:** done
