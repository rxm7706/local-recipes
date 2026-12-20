---
title: "152.2: The herald portal's home stops asking for a deck status"
type: chore
ticket: 2
created: '2026-11-28'
status: done
difficulty: 'small'
story: 152-2-the-herald-portal-s-home-stops-asking-for-a-deck-status
spec: spec-pyforge-unifying-strategy
surface:
  - src/shared/packages/django-herald/src/django_herald_portal/views.py
  - src/shared/packages/django-herald/src/django_herald_portal/templates/herald_portal/home.html
  - src/shared/packages/django-herald/pyproject.toml
  - src/platform/tests/test_herald_portal_deck_status.py
  - src/platform/pyproject.toml
  - src/platform/tests/test_herald_portal_home.py
  - src/platform/tests/test_herald_portal_deck_viewer.py
  - tests/durations/platform.json
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-152-2-the-herald-portal-s-home-stops-asking-for-a-deck-status.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - src/shared/packages/pyforge-herald/tests/meta/test_portal_deck_status.py
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** the herald portal's home (`chrome_home` in `django_herald_portal/views.py`) invokes `deck status pyforge-herald` through `PortalClient` (`DECK_STATUS_ARGV`, `PORTAL_DECK_SLUG`) and `home.html` renders the answer in a `herald-deck-status` section (slug, linked, sync, stale mirror). `herald deck status` reports a deck's link to its Claude Design project; standalone Claude Design closes on 2026-12-14 and herald's Epic 67 retires the verb with the bridge. A home that still calls it would fail on a tree where the verb is gone.

**Approach:**

- **The view.** `chrome_home` renders the home with `deck_viewer_enabled` alone; `PortalClient`, `roles_from_request`, `_portal_sub`, `PORTAL_DECK_SLUG` and `DECK_STATUS_ARGV` leave the module when nothing else uses them (the deck-list and deck-view views, and the deck-export projection's own `PortalClient` use in `management/commands/refresh_deck_exports.py` and `portal_runner.py`, stay as they are).
- **The template.** `home.html` drops the `herald-deck-status` section and keeps the portal body and the `data-console-home="pitch"` section with its published-decks link behind `pyforge.herald.deck_viewer`.
- **The test.** `src/platform/tests/test_herald_portal_deck_status.py` is renamed `test_herald_portal_home.py` and keeps two tests: the home renders 200 for the `pyforge:station:herald` role and carries no `herald-deck-status` section, and a request without the role is 403. The two tests that assert the deck-status argv and the `PortalClient` projection go. The `tests.test_herald_portal_deck_status` mypy override in `src/platform/pyproject.toml` follows the rename.
- **The description.** `django-herald/pyproject.toml`'s description ("chrome shell + one-slug deck status") drops the deck status.

Ledger key: `152-2-the-herald-portal-s-home-stops-asking-for-a-deck-status`. Type / Effort / Deps: chore / S / herald 67.3.

### Living CAP citations

- `spec-pyforge-unifying-strategy` UNIFY-CAP-3 (eight portals, one session): realized with no text change; the herald portal still resolves behind the one session at `/stations/herald/`, and the file list that governs this surface is `src/platform/**` and `src/shared/packages/django-*/**`.
- Herald's Story 67.3 (the Epic 67 story that retires `herald deck status`) lands first. Herald's own `tests/meta/test_portal_deck_status.py` reads the home template's `herald-deck-status` section and the platform test by its old path; that story removes or rewrites those assertions in the same PR, which is why this story waits on it.
- No flag: under `spec-feature-flag-governance` Q1 a `chore` needs none; the existing `pyforge.herald.deck_viewer` flag is unchanged.

## Boundaries & Constraints

**Always:** keep the 403 for a request without the station role and the published-decks link behind its flag; `src/platform/` imports no `pyforge.*` (the platform import guards stay green).

**Never:** touch the deck-export projection (`deck_export_routes.py`, `deck_export_sync.py`, `portal_runner.py`, `refresh_deck_exports`) or the deck viewer; edit herald's package (herald's Epic 67 owns it); run `pixi add` or `pixi update`.

</intent-contract>

## Acceptance Criteria

- **AC1 — the home needs no verb.** `GET /stations/herald/` answers 200 for the `pyforge:station:herald` role with no `herald-deck-status` section and no `PortalClient` call, and 403 for a role without it.
- **AC2 — the names are gone.** `git grep -n "DECK_STATUS_ARGV\|PORTAL_DECK_SLUG\|herald-deck-status\|deck_status" -- src/shared/packages/django-herald src/platform` finds nothing.
- **AC3 — the platform suite passes.** `src/platform`'s herald tests, `test_station_portal_shells.py` and the `pyforge`-import guards pass.

## Binding

- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-28 entry "the Design tier leaves the estate, and decks travel as tracked sources" (it names the platform portal's deck view).
- Epic: Epic 152. Ledger key `152-2-the-herald-portal-s-home-stops-asking-for-a-deck-status`, minted `backlog`.
- Deps: herald 67.3.
- Governor: `spec-pyforge-unifying-strategy` (its surface names `src/platform/**` and `src/shared/packages/django-*/**`); on landing, its `.memlog.md` takes a `Surface reconcile` line naming the moved paths and the Spec is stamped scoped. A change to a package `pyproject.toml` (`django-herald`, `src/platform`) wants a station retro.

## Verification

**Commands:**
- `pixi run -e pyforge-steward pyforge-steward-test` — expected: pass.
- `pixi run --frozen -e pyforge-guild platform-ci-local -- --test` — expected: exit 0 (the platform lane that runs the herald portal tests).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

**Manual checks (not a dispatch gate):**
- `git grep -n "DECK_STATUS_ARGV\|PORTAL_DECK_SLUG\|herald-deck-status" -- src` — expected: no match.
- `pixi run -e pyforge-guild detectors-ci` — expected: exit 0, no new finding against `main`.

## Spec Change Log

- 2026-11-28: minted on the operator's rulings "Repo-first" and "Everything in one PR".
- 2026-11-28: implemented (wave 3). `chrome_home` renders `deck_viewer_enabled` alone; `PortalClient`, `CLAIM_SUB`, `claims_from_request`, `roles_from_request`, `_portal_sub`, `PORTAL_DECK_SLUG` and `DECK_STATUS_ARGV` leave `views.py`; `home.html` drops the section; the description reads "chrome shell + published-deck viewer". Three paths outside the first surface, each forced by the change: `test_herald_portal_deck_viewer.py::test_home_unchanged_when_flag_off` monkeypatched `django_herald_portal.views.PortalClient.invoke`, a name the view no longer imports, so the monkeypatch goes; `tests/durations/platform.json` moves the two kept tests' keys to the new module (the dropped two lose theirs); and the renamed test asserts the absence by the retired ids' prefix (`id="herald-deck-`) and `herald-stale-mirror`, so AC2's grep finds nothing in `src/platform`. `platform-ci-local -- --test` exits 0 (1585 passed, 23 skipped).
- 2026-11-28: in review (integration after wave 3). `platform-ci-local -- --test` exits 0 with the platform suite's herald tests (`test_herald_portal_home.py`, `test_herald_portal_deck_viewer.py`) passing, and no `.py` under `src/platform/` imports `pyforge.*`.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 152.2)

As an operator opening the herald portal,
I want its home to render without calling `herald deck status`,
So that the page works on a tree where that verb is gone.

**Type:** chore • **Effort:** S • **Deps:** herald 67.3 • **FR/AD:** spec-pyforge-unifying-strategy UNIFY-CAP-3 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/django-herald/src/django_herald_portal/views.py`, `src/shared/packages/django-herald/src/django_herald_portal/templates/herald_portal/home.html`, `src/shared/packages/django-herald/pyproject.toml` (its description names the one-slug deck status), `src/platform/tests/test_herald_portal_deck_status.py` (renamed `test_herald_portal_home.py`), `src/platform/pyproject.toml` (the renamed test's mypy override).
**Spec:** `planning-artifacts/specs/spec-152-2-the-herald-portal-s-home-stops-asking-for-a-deck-status.md`
**Given** `chrome_home` invokes `deck status pyforge-herald` through `PortalClient` and the home template renders the answer, while herald's Epic 67 retires that verb with the Design bridge
**When** the view stops invoking it, the template drops the deck-status section and keeps the portal body and the published-decks link behind `pyforge.herald.deck_viewer`, and the platform test follows
**Then** `GET /stations/herald/` answers 200 for the `pyforge:station:herald` role and 403 without it, and renders no `herald-deck-status` section
**And** no module under `src/shared/packages/django-herald/src/` names `DECK_STATUS_ARGV`, `PORTAL_DECK_SLUG` or a `deck status` argv, and the deck-export projection's `PortalClient` call is untouched
**And** the platform suite's herald tests pass, with `src/platform/` importing no `pyforge.*`
**Status:** done
