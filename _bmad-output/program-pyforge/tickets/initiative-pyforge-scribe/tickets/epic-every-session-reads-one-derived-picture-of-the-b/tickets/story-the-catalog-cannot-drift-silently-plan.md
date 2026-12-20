---
title: '24.2: The catalog cannot drift silently'
type: feature
ticket: 2
created: '2026-09-29'
status: done
flag-exempt: detector-or-gate
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-session-reads-one-derived-picture-of-the-b/tickets/story-the-bmad-estate-catalog-is-generated-not-written-plan.md
  - scripts/detectors.py
  - scripts/llms_full_check.py
  - scripts/scribe_graph_freshness_check.py
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** A generated catalog that nothing checks is a hand-written catalog with extra steps: the next core apply, suite refresh or skill re-forge leaves it stale and no gate notices — the same way `library-llms-full.md` drifted before `llms-full-check` existed.

**Approach:** `scripts/bmad_estate_check.py` — a thin `DETECTOR = {"scope": "repo"}` wrapper over `scribe catalog bmad-estate --check` — exits 1 naming the drifted section and its source, 0 on a fresh render, 2 when a source cannot be read. `scripts/detectors.py` discovers it by the `*_check.py` glob, so `detectors-ci` and `pr-preflight` run it with no registry edit. A `bmad-estate-check` pixi task under `guild-tasks` runs it alone.

**Decision this story owns (OQ-CAP-32-1):** compare a structured diff of the derived facts (versions, counts, member rows, pins, range) with prose exempt — recommended — or a byte-exact re-render. Record the decision as a memlog entry on `spec-pyforge-scribe`.

## Boundaries & Constraints

**Always:**
- Exit-code domain 0 / 1 / 2, never a false green; `-- --json` for machine output.
- The reconcile is the regeneration command stated once in the catalog header.
- `scripts/bmad_estate_check.py` joins `spec-pyforge-scribe`'s `surface:` (INV-4: the detector is owned), the same shape as `scripts/scribe_graph_freshness_check.py`.
- Co-governor reconcile before landing, as in Story 24.1.

**Never:**
- Do not import `pyforge.scribe` internals from the wrapper beyond the CLI entry; do not import any other station.
- Do not register the detector by hand anywhere (`detectors.py` discovers it).
- Do not touch `llms_full_check.py`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| fresh render on main | catalog matches sources | exit 0 | n/a |
| manifest version moved | `manifest.yaml` 6.12.0 → 6.13.0, catalog unchanged | exit 1, names "installed core" and `_bmad/_config/manifest.yaml` | n/a |
| skill description edited | one `SKILL.md` frontmatter changed | exit 1, names the family and the skill | n/a |
| prose tweak in the template only | derived facts unchanged | exit 0 under the structured-diff decision | n/a |
| unreadable source | `suite-members.yaml` malformed | exit 2 | fail loud |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-scribe SCRIBE-CAP-32`.
Dream: `docs/dreams/pyforge-scribe.md` § *2026-09-29 — Every session knows the BMAD estate it stands on*.
Ledger key: `24-2-the-catalog-cannot-drift-silently`.
Ledger status at mint: `backlog`; `done` 2026-09-29 after the review below.

## Epic excerpt

**Type:** feature • **Effort:** S • **Deps:** S-24.1 • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-32 • OQ-CAP-32-1
**Surface:** `scripts/bmad_estate_check.py` (new), `pixi.toml` (`bmad-estate-check` under `guild-tasks`), `catalog.py` (`--check` mode), `docs/reference/bmad-estate-llms-full.md` (header names the detector), `tests/unit/test_catalog_bmad_estate.py` (drift cases).
See `epics.md` § Story 24.2 for the full Given / When / Then / And.

## Review 2026-09-29 (adversarial, independent session) — passed after fixes

Blocking finding addressed: CI's `detectors` environment (`.github/workflows/detectors.yml`, `pixi.toml` `[feature.detectors.dependencies]`) carried no `pyforge-scribe`, and the wrapper mapped Python's exit 1 for a missing `-m` module to "findings" — a false drift on every CI run. Fixes: `pyforge-scribe` joins the `detectors` environment (lock re-solved), the wrapper returns 2 when `importlib.util.find_spec("pyforge.scribe")` is `None` or the child reports a missing module, and the scripts-lane test proves the could-not-run path in-process instead of skipping. `pixi run --frozen -e detectors python scripts/detectors.py --scope repo` now reports `bmad_estate_check pass`. OQ-CAP-32-1 stays decided as structured (prose exempt).

## Criteria from v6 epics.md (Story 24.2)

As an operator merging a change that moves a BMAD source (a core apply, a suite refresh, a skill re-forge),
I want a repo-scope detector to red the merge when the rendered catalog no longer matches its sources,
So that the estate picture stays current by a gate, not by someone remembering to regenerate it.

**Type:** feature • **Effort:** S • **Deps:** S-24.1 • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-32 • OQ-CAP-32-1
**Surface:** `scripts/bmad_estate_check.py` (new, `DETECTOR = {"scope": "repo"}`, exit 0 clean / 1 findings / 2 could-not-run, `-- --json`), `pixi.toml` (`bmad-estate-check` under `guild-tasks`), `catalog.py` (`--check` mode), `docs/reference/bmad-estate-llms-full.md` (header names the detector), `tests/unit/test_catalog_bmad_estate.py` (drift cases).
**Given** Story 24.1's generator renders the catalog from its sources and `scripts/detectors.py` discovers `scripts/*_check.py` files carrying a `DETECTOR` marker
**When** a source moves (a manifest version, a skill description, a member row, a pin, the harness range) and the catalog is not re-rendered
**Then** `pixi run -e pyforge-guild bmad-estate-check` exits 1 naming the drifted section and its source path; on `main` with a fresh render it exits 0; an unreadable source exits 2, never a false green; `detectors-ci` picks the detector up with no registry edit; OQ-CAP-32-1 is decided in this story's spec (structured diff of derived facts with prose exempt is the recommended default — the library catalog's byte-level check is the one operators keep re-syncing) and the decision is a memlog entry
**And** `governance-currency` resolves every path the catalog names; the reconcile is the regeneration command in the catalog header, stated once; `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` green; co-governor reconcile as in 24.1
**Note 2026-11-05 (EGM audit SCR-M-F4):** SCRIBE-CAP-32 drops the `governance-currency` clause in the And above: that detector scans a fixed document list that does not hold the catalog, so it never proved this.
**Status:** done
