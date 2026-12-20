---
title: '91.1: The stations index lists each station portal as mounted or absent, and why'
type: feature
ticket: 1
created: '2026-10-11'
status: done
baseline_revision: 'e4ab638bb6276c27466ec0e7c85d55745dec08d7'
followup_review_recommended: false
review_loop_iteration: 1
landing_review: 'passed'
flag:
  key: pyforge.steward.stations_index
  provider: openfeature-file
  default: {production: off, staging: off, dev: on}
  scope: global
  fallback: "today's answer: /stations/ falls through to the host's Wagtail catch-all (404 where no page has that slug), byte-identical for every client and method"
  cleanup: 90 days after ON in every environment (Q4)
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-platform-host-boots-without-the-optional-eng/tickets/story-the-platform-host-boots-without-herald-and-says-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-phase-2-landing-defects-dispatch-liveness-whole/tickets/story-a-re-dispatched-send-back-waits-for-its-landing-plan.md
  - docs/reference/story-spec-flag-block.md
  - src/platform/config/urls.py
  - src/platform/config/optional_components.py
  - src/platform/config/station_api.py
  - src/platform/config/asgi.py
  - src/platform/config/settings/base.py
  - src/shared/packages/django-pyforge/src/django_pyforge/urls.py
  - src/shared/packages/django-pyforge/src/django_pyforge/discovery.py
  - src/shared/packages/django-pyforge/src/django_pyforge/context_processors.py
  - src/shared/packages/django-pyforge/src/django_pyforge/access.py
  - src/shared/packages/django-pyforge/src/django_pyforge/roles.py
  - src/shared/packages/django-pyforge/src/django_pyforge/flags.py
  - src/shared/packages/django-pyforge/src/django_pyforge/templates/django_pyforge/base.html
  - src/platform/tests/test_host_boots_without_herald.py
  - src/platform/tests/test_station_portal_shells.py
  - src/platform/tests/test_openfeature_file_flags.py
  - src/shared/packages/pyforge-core/tests/unit/test_flags.py
  - src/shared/packages/pyforge-steward/tests/meta/test_object_store_seam_boundaries.py
  - docs/tutorials/local-platform-development.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** the platform host has no page that says which station portals it runs or why one is missing, and
`/stations/` answers 404.

- **Where the host mounts portals** (on `origin/main` `baf4779b6d`, 2026-10-11):
  - `src/platform/config/urls.py:40` includes `django_pyforge.urls` under `stations/`.
  - `django_pyforge/urls.py:14`-`:17` mounts one `<station_name>/` include per `PortalConfig` that
    `iter_portal_configs()` finds (`discovery.py:12`-`:16`). Nothing is mounted at the prefix itself.
  - So `/stations/` falls to the Lane 1 catch-all (`config/urls.py:142`-`:145`). Wagtail's `serve` raises a bare
    `Http404` when no page has that slug.
- **The baseline,** measured 2026-10-11 for herald Story 37.1 on a fresh test database with an anonymous client
  (`platform-ci-test`, herald present): `/` 200, `/stations/` 404, `/stations/herald/` 403, `/stations/warden/` 403,
  `/cms/` 302.
- **Why a station is missing is recorded, but nobody browsing can see it.**
  - Story 87.1's `config.optional_components.import_optional` (`:28`-`:48`) records `herald is not installed on this
    host: No module named '<name>'` when `config.station_api` seeds herald v1 at import (`station_api.py:125`-`:135`,
    `:186`-`:188`). `absent_reason()` (`:51`-`:53`) returns that string.
  - Its only reader is the station-API 404 in `config/asgi.py:142`-`:147`.
  - Only `config.asgi` imports `config.station_api` (`:56`-`:57`). A process that never imported `config.asgi`, such
    as the Django test client or `manage.py`, holds no record at all.
- **Who may see a portal.**
  - `require_station_role` (`django_pyforge/access.py:15`-`:27`) answers `HttpResponseForbidden()` (403, empty body)
    when the request's IdP roles (`roles_from_request`, `roles.py:200`) lack the station.
  - `pyforge:admin` reaches every known slug (`roles.py:132`-`:135`).
  - The chrome's switcher lists only the portals `is_switcher_tile` admits (`context_processors.py:19`-`:23`): the
    request reaches the station, and its work class is not 01 or 02.
- **The herald gate.** Herald Story 37.1 (`37-1-the-herald-portal-loads-without-herald-and-says-why`, minted
  2026-10-11, landed on `main` 2026-10-11 as PR #2134) keeps every Django page from answering 500 on a host without `pyforge-herald`. Until
  it lands, every Django page on such a host is a 500, this one included.

**The ruling (2026-10-11).**

- Asked "Keep 37.1 as written (`/` answers 200, `/stations/` gives its with-herald answer, never a 5xx)? And do you
  want a stations index page as its own steward story?", the operator chose, verbatim label "Keep 37.1; mint steward
  index (Recommended)":

  > "37.1 ships as staged. Also mint a steward feature story, behind a flag and dark in production first:
  > `/stations/` lists each station portal as mounted or absent with its 87.1 reason. Queued after 37.1."

- The operator then confirmed:

  > "lets do this - If you want /stations/ to answer 200, do it as a separate steward story: a stations index page. It
  > would list every station portal and show each one as mounted or absent with its reason, reusing steward 87.1's
  > absent-reason record. That gives operators one place to see what the host is running and why something is
  > missing. The catch: it's a new feature, so it needs a flag (dark in production at first), a Dream entry and its
  > own review. It isn't needed to fix any bug."

**Approach:**

- **Where it lives.** A host view in `src/platform/config/stations_index.py` (new). One
  `path("stations/", …, name="stations-index")` in `config/urls.py` routes to it, placed just before the `stations/`
  include. Its template, `src/platform/platformapp/templates/stations/index.html` (new), extends the chrome's
  `django_pyforge/base.html`. It lives in the host, not in django-pyforge, for three reasons:
  - with the flag OFF, the view hands the request to the host's own catch-all, `wagtail.views.serve(request,
    "stations/")`, so the answer is today's in every case, including a page published at that slug. django-pyforge
    does not depend on Wagtail, and this story adds no dependency;
  - it reads Story 87.1's record from `config.optional_components`, the host's own module;
  - `django_pyforge` stays untouched, so steward Story 74.1's rule that the chrome never imports `config` holds with no
    new settings seam.
- **The flag comes first.** The view reads `pyforge.steward.stations_index` with
  `django_pyforge.flags.evaluate_boolean(key, default=False)` on every request, before anything else. OFF, or a
  provider that is not ready, returns the catch-all's answer. There is no role check, no method check, no new import
  and no log.
- **Who sees what (flag ON).**
  - The roles are `roles_from_request(request)`. A request with no station role, anonymous included, gets the 403
    `require_station_role` gives (empty body).
  - Any other request gets 200, with one row per discovered portal that `is_switcher_tile` admits for those roles,
    ordered by `station_name`.
  - A method other than GET or HEAD gets what the same method gets on `/stations/warden/` (405, from `require_GET`).
- **Mounted or absent.**
  - On its first ON request the view loads `config.station_api` by module name (`importlib.import_module`). It never
    loads it at import of `config.urls` or of its own module. So the station API's import-time seed has run, and 87.1
    has recorded any absent station, whatever entry point the process used.
  - A row whose `absent_reason(station_name)` is set reads absent, shows exactly that string and has no link.
  - Every other row reads mounted and links to `/stations/<station_name>/`.
  - Only the recorded string is shown: never 87.1's remedy, an exception, a traceback or a path.
- **Read-only.** No model, migration, form or write. No new dependency, setting or environment variable.
- **The flag.** It is registered in the four places `docs/reference/story-spec-flag-block.md` § *Registering a flag*
  names: dev ON, staging and production OFF, so production stays dark first, as the ruling asks.
- **The docs.** The local-platform tutorial's line that lists the portals names the index and its flag.

Ledger key: `91-1-the-stations-index-lists-each-station-portal-as-mounted-or-absent-and-why`.
Type / Effort / Deps: feature / S / — (cross-station gate: herald 37.1, held as this story's `blocked` ledger row).

### Living CAP citations

- **`spec-pyforge-unifying-strategy` UNIFY-CAP-3** (Eight portals, one session). The index is the host's one view of the
  Lane 2 portals. It reads discovery, so adding or removing a portal still changes no host code outside that portal's
  own registration, as STEWRD-CAP-3's success clause requires. No roster is written.
- **STEWRD-CAP-10** (Failure is contained). The absence Story 87.1 contains becomes visible. Nothing new is skipped.
- **STEWRD-CAP-12** (Access is revocable). Who sees a row comes from the request's IdP roles, as for every portal page.
- **STEWRD-CAP-13** (Behaviour flips without a redeploy). The flag is read per request from the one tree (canopy:AD-11).
- **pap:AD-2.** `src/platform/` never imports `pyforge.*`.
- **No CAP is minted,** and no `SPEC.md` text changes. The story is `type: feature`, a new page, so it carries a flag
  under `spec-feature-flag-governance` Q1, and none of the `flag-exempt` values fits.
- **Origin.** The steward Dream's 2026-10-11 (stations index) entry.

## Acceptance Criteria

- **AC1 — the gate.** Given this story is dispatched, When its preflight reads the tree, Then herald Story 37.1 is
  `done` on `main`. Both tests hold:
  - herald's ledger row `37-1-the-herald-portal-loads-without-herald-and-says-why` reads `done`;
  - its landing is an ancestor of `origin/main` (`git merge-base --is-ancestor <37.1 landing> origin/main` exits 0).

  Otherwise the story stops and changes nothing.
- **AC2 — with the flag OFF, nothing changes.** Given the flag OFF, Then:
  - for an anonymous client and for a `pyforge:admin` session, `GET /stations/` and `OPTIONS /stations/` answer a
    status, `Content-Type` and body byte-identical to the same request against a URLconf equal to
    `config.urls.urlpatterns` minus the `stations-index` pattern (`override_settings(ROOT_URLCONF=…)`);
  - this holds on a fresh test database (404), and with a Wagtail page published at slug `stations` under the default
    site's root page (that page's answer);
  - in a fresh interpreter, after `django.setup()` and one flag-OFF `GET /stations/`, `config.station_api` is not in
    `sys.modules`, and no record is logged on 87.1's `config.optional_components` logger.
- **AC3 — who may see it.** Given the flag ON, herald present (`platform-ci-test`), and the Django test client, Then:
  - anonymous `GET /stations/` answers 403 with the body anonymous `GET /stations/warden/` gets (empty);
  - a session whose group claim carries no station role (only `pyforge:tenant:t1`) gets 403;
  - a session with only `pyforge:station:herald` gets 200 and exactly one row: herald, mounted, linking
    `/stations/herald/`;
  - a `pyforge:admin` session gets 200 and exactly the rows `is_switcher_tile` admits for its
    `roles_from_request(request)`, ordered by `station_name`. Each of the eight stations in
    `django_pyforge.events.constants.STATION_TOKENS` is among them, mounted, with its link, and `infra-probe` (work
    class 01) is not;
  - `POST /stations/` for that admin session answers the status `POST /stations/warden/` gets for it (405).
- **AC4 — an absent station reads absent, with 87.1's reason.** Given AC1, and a fresh interpreter whose meta-path
  finder refuses `pyforge.herald` and every `pyforge.herald.*` (Story 87.1's finder), run from `src/platform/` with
  `DJANGO_SETTINGS_MODULE=config.settings.test` against the parent's pytest-django test database, the flag ON, a
  `pyforge:admin` session through the Django test client, and `config.asgi` never imported, Then:
  - `GET /stations/` answers 200, and no response in this child is a 5xx;
  - the herald row reads absent and carries, as text, exactly the string
    `config.optional_components.absent_reason("herald")` returns in that process afterwards, which names `herald` and
    `pyforge.herald`. The row has no link to `/stations/herald/`;
  - every other row reads mounted, with its link;
  - after two `GET /stations/` requests, the child's combined stdout and stderr carry 87.1's reason record exactly
    once;
  - in AC3's herald-present cases, no row reads absent and `absent_reason("herald")` is `None`.
- **AC5 — nothing leaks.** No response body in ACs 2 to 4 contains:
  - 87.1's remedy text (`Install pyforge-herald on this host to enable herald routes.`);
  - the word `Traceback`;
  - `sys.prefix`, or `str(settings.BASE_DIR)`.

  AC3's 403s carry an empty body.
- **AC6 — read-only, with no new dependency.**
  - During a flag-ON request, `django.test.utils.CaptureQueriesContext` records no `INSERT`, `UPDATE` or `DELETE`.
  - The story's diff touches no `pixi.toml`, `pixi.lock`, `environment.yaml`, `pyproject.toml` or `migrations/` path.
  - `python manage.py makemigrations --check --dry-run` exits 0 in `platform-ci-test`.
- **AC7 — the import boundary is pinned where the gate runs.** Given `pixi run --frozen -e pyforge-steward
  pyforge-steward-test`, Then:
  - it includes a new meta-test, `src/shared/packages/pyforge-steward/tests/meta/test_stations_index_boundaries.py`,
    which reads `src/platform/config/stations_index.py` and `src/platform/config/urls.py` with `ast` and never imports
    them;
  - the meta-test fails if either file imports any of these at module scope (including inside a module-level `if`,
    `try` or `with`): `pyforge` or a `pyforge.*` module; a station portal package (the module names in
    `config/settings/base.py`'s `_STATION_PORTAL_PACKAGES`, read with `ast`); or `config.station_api`;
  - it passes on the finished tree;
  - `test_object_store_seam_boundaries.py` passes unedited: there is no new `pyforge.*` importer under
    `src/platform/`, and `django_pyforge` still imports no `config`.
- **AC8 — the flag is registered, and both states are tested.**
  - `pyforge.steward.stations_index` is in `src/platform/config/flags.json` (metadata owner `steward`, story the ledger
    key, created `2026-10-11`) and in `src/platform/config/flag-overlays.json` (`dev` on, `staging` off, `production`
    off).
  - It is in `src/shared/packages/pyforge-core/tests/unit/test_flags.py` and in
    `src/platform/tests/test_openfeature_file_flags.py` (`_SHIPPED_BOOLEANS`).
  - `src/platform/tests/test_stations_index.py` writes one flagd tree with the key `"on"` and one with it `"off"`
    through the FILE provider, and asserts AC3's 200 and AC2's answer respectively.
  - `flag-gate-check` exits 0, and `flag-gate-check -- --spec <this spec>` returns `pass`.
  - `docs/governance/flag-inventory/` is regenerated by `flag-inventory` only.
- **AC9 — mutations fail the tests.** Each of these is expected to fail a named test, and each is restored
  afterwards:
  - checking the roles or the method before the flag fails AC2's anonymous or `OPTIONS` case;
  - answering OFF with a bare `Http404` instead of the catch-all fails AC2's published-page case;
  - answering 200 to a request with no station role fails AC3;
  - reading `absent_reason` without loading `config.station_api` fails AC4 (herald reads mounted);
  - loading `config.station_api` at module scope fails AC7 and AC2's `sys.modules` check;
  - rendering the remedy or the exception text fails AC5.
- **AC10 — the docs name it.** `docs/tutorials/local-platform-development.md`, where it lists the station portals
  (`:59` on `baf4779b6d`), names the index at `http://localhost:8000/stations/`, its flag, and that dev has it ON.
  `pixi run -e pyforge-guild docs-currency-check` exits 0.
- **AC11 — reconcile, review, land.**
  - Every Spec `pixi run -e pyforge-guild spec-surface-check` names gets a dated memlog entry naming its paths and the
    reason, and a scoped stamp (`--spec <project>/<spec>`, after `git add`, from a clean tree). The check exits 0. The
    detector decides the set. On `baf4779b6d` the baseline names `spec-pyforge-unifying-strategy` for
    `src/platform/config/`, `platformapp/templates/` and `src/platform/tests/`, `spec-pyforge-steward` for
    `src/platform/tests/` and steward's package, `spec-pyforge-doctor` for the tutorial, and `spec-pyforge-core` and
    `spec-pyforge-marshal` for `test_flags.py`.
  - `pixi run --frozen -e pyforge-steward pyforge-steward-test` passes. `pixi run -e pyforge-guild platform-ci-local --
    --test` and `pixi run --frozen -e pyforge-guild lint-types` exit 0.
  - The PR carries the `maintenance` label.
  - The landing stops at a draft PR (`landing_review: 'required'`, dispatched with `--hold-landing`) until an
    independent review against this spec passes.
  - On landing, the ledger key becomes `done` through the Tier-3 feed and `sprint-ledger-sync`.

## Boundaries & Constraints

**Always:**
- Check the gate (AC1) before touching any file.
- Change only these paths:
  - `src/platform/config/stations_index.py` (new) and `src/platform/config/urls.py` (one `path` and its import);
  - `src/platform/platformapp/templates/stations/index.html` (new);
  - `src/platform/config/flags.json` and `src/platform/config/flag-overlays.json`, for the flag;
  - `src/platform/tests/test_stations_index.py` (new), and `src/platform/tests/test_openfeature_file_flags.py`
    (`_SHIPPED_BOOLEANS` only);
  - `src/shared/packages/pyforge-core/tests/unit/test_flags.py`, for the flag only;
  - `src/shared/packages/pyforge-steward/tests/meta/test_stations_index_boundaries.py` (new);
  - `docs/tutorials/local-platform-development.md`, the one line of AC10;
  - `docs/governance/flag-inventory/`, through `flag-inventory` only;
  - the memlogs of the Specs `spec-surface-check` names, and `scripts/.spec-surface-baseline.json`.
- Read the flag first, on every request. Load `config.station_api` only inside the ON branch.
- Take the rows from `iter_portal_configs()`, who sees them from `roles_from_request` and `is_switcher_tile`, and the
  reasons from `config.optional_components.absent_reason`.
- Run every pixi task from the repo root, and read every verdict from its exit code, never through a pipe.

**Never:**
- Never write `import pyforge` or `from pyforge` anywhere under `src/platform/`, comments included.
- Never edit `src/shared/packages/django-pyforge/**`, any station portal package, `config/optional_components.py`,
  `config/station_api.py`, `config/asgi.py` or `config/settings/**`.
- Never keep a list of stations in the host. The rows come from discovery.
- Never show a row for a station the request cannot reach, and never answer 200 to a request with no station role.
- Never show 87.1's remedy, an exception, a traceback or a filesystem path.
- Never change `/stations/<name>/`, any portal's answer, the switcher, or 87.1's record or log.
- Never add a model, migration, dependency, setting or environment variable.
- Never turn the flag ON in staging or production.
- Never hand-edit `SPEC.md`, the PRD, the spine or `sprint-status-ledger.yaml`. Never edit herald's code, specs or
  ledger.

## I/O & Edge-Case Matrix

| Flag | Request | State | Expected output | Error handling |
|------|---------|-------|-----------------|----------------|
| OFF | any client, `GET` or `OPTIONS /stations/` | no page at slug `stations` | today's 404 from the catch-all, byte-identical | nothing new imported or logged |
| OFF | any client | a Wagtail page published at `stations` | that page's answer, byte-identical | none |
| not ready | any client | provider not ready | read as OFF (`default=False`) | none |
| ON | anonymous | — | 403, empty body, as `/stations/warden/` | none |
| ON | session with no station role | — | 403, empty body | none |
| ON | `pyforge:station:herald` only | herald present | 200; one row, herald mounted, link `/stations/herald/` | none |
| ON | `pyforge:admin` | herald present | 200; every switcher tile, by station name, all mounted | none |
| ON | `pyforge:admin` | herald absent (after 37.1) | 200; herald absent with 87.1's reason and no link; the rest mounted | 87.1's WARNING once per process |
| ON | `POST /stations/` | any role | what `POST /stations/warden/` gets (405) | none |
| ON | `pyforge:admin` | herald installed, one of its own dependencies missing | the import error propagates, as 87.1 does for the host | not swallowed: only a missing component is skipped |

</intent-contract>

## Binding

- Parent Spec capabilities: `spec-pyforge-unifying-strategy` UNIFY-CAP-3 (the portals), with STEWRD-CAP-10 (the absent reason),
  STEWRD-CAP-12 (who sees a row) and STEWRD-CAP-13 (the flag). No CAP is minted, and no `SPEC.md` text changes.
- Dream: `docs/dreams/pyforge-steward.md` § *Realization log*, the 2026-10-11 (stations index) entry.
- Architecture: pap:AD-2 and canopy:AD-11, unchanged.
- Epic: Epic 91 (new). Epic 87 holds fixes that let the host boot without an optional engine, and this is a feature
  page, so it opens its own epic. `epic-91` and `epic-91-retrospective` are minted with it.
- Ledger key: `91-1-the-stations-index-lists-each-station-portal-as-mounted-or-absent-and-why`.
- Ledger status at mint: `blocked`. It is a cross-station gate: herald Story 37.1
  (`37-1-the-herald-portal-loads-without-herald-and-says-why`) must be `done` on `main` first. The operator
  pre-authorised the queue ("Queued after 37.1"), and flips the key to `backlog` and this spec to `ready-for-dev` once
  37.1 is `done` on `main`.
- Deps: — (cross-station, see above). Marshal's `Deps:` parser is station-local, so the gate is this ledger row.
- Landing: held for an independent review by marshal Story 83.18's mechanism (`landing_review: 'required'` above, and
  `--hold-landing` at dispatch), released only after that review passes.
- Precedent: Story 87.1's absent-reason record and its meta-path finder. Story 85.5 is a flagged feature minted
  `blocked` on another station's story.
- Spec: the `spec-pyforge-unifying-strategy` memlog records the ruling, the confirming text, the design decisions and
  this mint.
- Surface: `marshal-policy.toml` `[epic_surfaces]."91"` (added with this mint) holds every path in the Always list.
- Minted 2026-10-11 in one chain commit.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass, with the AC7 meta-test (the station's `verify_commands`; MRS-GATE-010 binding).

**Run before the push (not dispatch gates):**
- `pixi run -e pyforge-guild platform-ci-local -- --test` — expected: exit 0, including `src/platform/tests/test_stations_index.py` and the unedited `src/platform/tests/test_station_portal_shells.py` and `src/platform/tests/test_host_boots_without_herald.py`.
- `src/platform/tests/test_stations_index.py` — the two-state flag test for `pyforge.steward.stations_index`: one flagd tree `"on"`, one `"off"` (AC8).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.
- `pixi run --frozen -e pyforge-guild flag-gate-check` and `pixi run --frozen -e pyforge-guild flag-gate-check -- --spec <this spec>` — expected: exit 0 and `pass`.
- `pixi run -e pyforge-guild docs-currency-check` — expected: exit 0.
- `python scripts/spec_surface_reconcile.py` and `pixi run --frozen -e pyforge-guild spec-surface-check` — expected: exit 0 after the memlogs and scoped stamps.
- The six mutations of AC9 — expected: each fails its named test.
- `git diff origin/main...HEAD -- src/platform` searched for `import pyforge` and `from pyforge` — expected: no match; `git diff origin/main...HEAD -- src/shared/packages/django-pyforge` — expected: empty.
- AC11: the run's journal holds a `dispatch-land` verdict `held-for-review`, and the PR stays a draft until the independent review's passing entry is recorded in this spec's Review Triage Log.

## Spec Change Log

- 2026-10-11: minted from the operator's ruling "Keep 37.1; mint steward index (Recommended)" and the confirming text
  that asks for a flag, a Dream entry and its own review. `type: feature` behind `pyforge.steward.stations_index` (dev
  ON; staging and production OFF). Minted `blocked` on herald Story 37.1, with `landing_review: 'required'`.
- 2026-10-11: deviation from Boundaries' path list, recorded on landing review iteration 1 (F10).
  `src/platform/tests/_urls_without_stations_index.py` (new, test-only) is not in the Always list. AC2 compares
  against "a URLconf equal to `config.urls.urlpatterns` minus the `stations-index` pattern" through
  `override_settings(ROOT_URLCONF=…)`, and that setting takes an importable module path, so the comparison needs this
  module. It holds no station list and imports nothing from `pyforge`: it filters `config.urls.urlpatterns` by the
  pattern name. No production path moves.

## Review Triage Log

### 2026-10-11 — Orchestrator delta verification of the iteration-2 lows: passed

The orchestrator (not the implementer, not either reviewer) read the L1-L4 delta at 7c9393c941 and re-ran one mutation through the full platform gate: `evaluate_boolean(STATIONS_INDEX_FLAG, default=True)` in `config/stations_index.py` reds `test_flag_provider_not_ready_reads_as_off[anonymous]` and `[admin]` (`platform-ci-local -- --test`: 2 failed, 1286 passed); restored byte-identical. The implementer's gates after the last edit: `pyforge-steward-test` 0 (2366 passed), `lint-types` 0, `platform-ci-local -- --test` 0 (1288 passed, 14 skipped), `spec-surface-check` 0, flag gate `--spec` pass. Story done; landing review passed; landing proceeds.

### 2026-10-11 — Fix pass for landing review iteration 2 lows (implementer)

Implementer session on c325d31ced. L1–L4 are fixed; L5 stays rejected. The view, template and URLconf are unchanged. Only `src/platform/tests/_urls_without_stations_index.py` and `src/platform/tests/test_stations_index.py` changed, plus this entry. Each mutation was applied, run against the whole test file, then restored byte-identical (sha256 checked) with HEAD unchanged at c325d31ced.

- **L1 — the comparison URLconf.**
  - `_urls_without_stations_index.py:12` raises `RuntimeError` unless filtering `config.urls` drops exactly one pattern, so a renamed route can no longer make AC2 compare the index with itself.
  - `test_comparison_urlconf_drops_exactly_the_index_route` (`:515`) pins it directly: `/stations/` resolves to `stations_index` named `stations-index`, and resolves elsewhere under the comparison URLconf.
  - Mutation, `name="stations-index"` renamed in `config/urls.py`: 11 tests fail. These are the 4 AC2 GET/OPTIONS cases, the 4 published-page cases and the 2 not-ready cases (each through the `RuntimeError`), plus the resolve test.
  - With the guard also removed, the resolve test alone still fails: `'stations-home' == 'stations-index'`.
- **L2 — the flag environment.**
  - Tests now configure flags through the `configure_flags` fixture (`:123`). It calls `monkeypatch.setenv` for `FLAGD_OFFLINE_FLAG_SOURCE_PATH` and `PYFORGE_FLAGS_PATH` before `configure_file_provider`, so both keys are restored after every test.
  - The module-scoped autouse `_flag_env_unchanged` (`:109`) asserts that both keys end the module as they began.
  - It is module-scoped because the platform conftest's autouse `real_gh_attempts` takes `monkeypatch` first. A per-test check would run before monkeypatch's undo; a leak in any test persists to the module's end.
  - Mutation, both `setenv` lines removed: the module teardown fails on the changed `FLAGD_OFFLINE_FLAG_SOURCE_PATH`.
- **L3 — the published-page bullet.**
  - `test_flag_off_with_wagtail_page_at_slug_stations` (`:491`) is parametrized over anonymous and admin × GET and OPTIONS. It asserts status 200 both ways, an equal `Content-Type`, and byte-identical bodies; the title is checked on GET only, because Wagtail answers OPTIONS with an empty body.
  - Mutation, a bare `Http404` when the flag is OFF: all 4 cases fail, `404 == 200`.
- **L4 — "provider not ready, read as OFF".**
  - `test_flag_provider_not_ready_reads_as_off` (`:581`, anonymous and admin) registers `_NotReadyProvider` (`:525`). That provider answers every boolean True, but its `initialize` blocks until released, so the SDK holds it at `NOT_READY`.
  - The test asserts `NOT_READY` before and after the requests, and that `/stations/` answers the comparison URLconf's 404 with the same status, `Content-Type` and body.
  - After release it waits until the provider is ready and asserts the same provider reads the flag ON, so the OFF answer is due only to the not-ready state.
  - Mutation, `evaluate_boolean(..., default=True)` in the view: both cases fail (`403 == 404` for anonymous).
- **Gates, after `pixi install --frozen -e platform-ci-test`:**
  - `pyforge-steward-test`: 0 (2366 passed, 3 skipped);
  - `lint-types`: 0;
  - `platform-ci-local -- --test`: 0 (7 of 7 steps; full suite 1288 passed, 14 skipped);
  - `spec-surface-check`: 0, no drift named, so no memlog entry and no stamp; re-run after this entry;
  - flag gate `--spec`: 0, verdict `pass`;
  - `detectors-ci`: 1, only `ledger-direction` on `pyforge-marshal/95-1` (landed but unpromoted: main moved), which clears on merging main;
  - the test file alone, against a private PostgreSQL: 32 passed.

Status stays `in-progress`, and `landing_review` is unchanged. The orchestrator re-verifies this delta before landing.

### 2026-10-11 — Independent landing review, iteration 2: passed (4 low, 1 reject)

Fresh separate agent, review at 3fb365112c against merge-base a21524e9d6. Production code unchanged since iteration 1 (`git diff 548b976af3..HEAD -- src/platform/ ':!src/platform/tests'` empty); F1-F8 and F10 closed: 17 platform, 8 meta and 5 detector mutations all caught (bare `Http404` when OFF; the three module-scope `config.station_api` load forms in both fresh-interpreter cases and the meta-test; portal submodule imports; role/method/flag order; `|safe`; the `is_switcher_tile` filter; the child given the environment `DATABASE_URL`). `test_stations_index.py` 26/26 three times and reversed; the AST detector over 360 files in `src/platform`, pyforge-steward and django-pyforge found no false positive. Frontmatter valid, no duplicate keys. Gates: `pyforge-steward-test` 0 (2366 passed), `lint-types` 0, `spec-surface-check` 0, flag gate `--spec` pass, `docs-currency-check` 0, `platform-ci-local -- --test` 0 (1282 passed, 14 skipped); `detectors-ci` 1 only on `ledger-direction` for marshal 95-1 (main moved; clears on merging main).

- `[low]` `[patch]` L1 `src/platform/tests/_urls_without_stations_index.py:5` the filter silently removes nothing if the route's name changes, so AC2 compares the index with itself (renaming `name="stations-index"` leaves all tests green). Fix: assert exactly one pattern is dropped, or that `/stations/` resolves to `stations-index`.
- `[low]` `[patch]` L2 `test_stations_index.py:85-92` the in-process `configure_file_provider` sets `FLAGD_OFFLINE_FLAG_SOURCE_PATH` (and `PYFORGE_FLAGS_PATH` when unset) in the pytest process and never restores them; later child processes inherit them. Fix: `monkeypatch.setenv` both keys.
- `[low]` `[patch]` L3 `test_stations_index.py:443` AC2's published-page bullet is tested for anonymous GET only; parametrize admin and OPTIONS like `:425`. (Reviewer marked defer; patched here as the fix is one parametrize.)
- `[low]` `[patch]` L4 the I/O-matrix row "provider not ready, read as OFF" has no test; add one. (Reviewer marked defer; patched here.)
- `[low]` `[reject]` L5 the harness-written Auto Run Result section is historical and stale by design.

L1-L4 are fixed in a follow-on pass; the orchestrator re-verifies that delta (mutations and gates) before setting `landing_review: 'passed'` and landing.

### 2026-10-11 — Fix pass for landing review iteration 1 (implementer)

Implementer session on 548b976af3. F1–F8 and F10 are fixed; F9 stays rejected. The view, template and URLconf are unchanged, because no test showed a defect in them. Changed:

- `src/platform/tests/test_stations_index.py`;
- `src/shared/packages/pyforge-steward/tests/meta/test_stations_index_boundaries.py`;
- this spec (the Spec Change Log and this entry);
- the 91.1 team-memory entry and its `MEMORY.md` line.

Each mutation was applied to `config/stations_index.py`, `templates/stations/index.html` or the named test file, then restored byte-identical (sha256 checked) with HEAD unchanged at 548b976af3.

- **F1 — AC2, published page (`test_flag_off_with_wagtail_page_at_slug_stations`, `:443`).**
  - The page is now a child of `Site.objects.get(is_default_site=True).root_page`, so `/stations/` resolves to it.
  - The test asserts 200 with and without the index, the title "Stations landing" in the body, an equal `Content-Type`, and byte-identical bodies.
  - Mutation, a bare `raise Http404` when the flag is OFF: the test fails, `404 == 200`.
- **F2 and F5 — AC2, `sys.modules` (`test_flag_off_fresh_interpreter_loads_no_station_api`, `:463`).**
  - The check now runs in a fresh-interpreter child (`_FLAG_OFF_CHILD`, `:222`): `django.setup()`, flag OFF, one anonymous GET. The child reports the status, whether `config.station_api` is in `sys.modules`, and every record on `config.optional_components`, captured from before setup at every level.
  - It runs twice: once with herald present and once herald-absent behind 87.1's finder. In the herald-absent case, a load of `config.station_api` would also log 87.1's record.
  - Each case asserts 404, no `config.station_api`, and no record.
  - The in-process test that popped `sys.modules["config.station_api"]` and never restored it is gone, which closes F5.
  - Mutations, each failing both cases on `station_api_loaded`:
    - a module-scope `import config.station_api`;
    - a module-scope `from config import station_api`;
    - a module-scope `importlib.import_module("config.station_api")` in the view module.
  - With the `sys.modules` assertion removed as well, `import config.station_api` still fails the herald-absent case on the record list, which holds 87.1's record.
- **F3 — AC7 meta-test (`test_stations_index_boundaries.py`).**
  - `_ModuleScopeImports` (`:66`) collects every module a guarded file imports while it is being imported. That covers top level, module-level `if`/`else`, `try`/`except`/`finally` and `with`, class bodies, decorators and default values; function and lambda bodies are skipped.
  - `from X import a` also yields `X.a`, so `from config import station_api` reads as `config.station_api`. Relative imports resolve against the file's package.
  - A dynamic import with a literal name counts: `importlib.import_module`, bare `import_module`, `__import__`.
  - `_forbidden_module` (`:40`) matches `pyforge`, `config.station_api` and every `_STATION_PORTAL_PACKAGES` module by package prefix on a dotted boundary.
  - New direct cases: 31 must-flag (`test_detector_flags_module_scope_import`) and 14 must-not-flag (`test_detector_ignores_call_time_and_unrelated_imports`). The must-not-flag cases include the view's own function-body load and name-prefix lookalikes (`config.station_api_helpers`, `django_herald_portal_extra`, `pyforgery`).
  - Mutations to `stations_index.py`, each failing `test_stations_index_files_import_nothing_forbidden_at_module_scope`:
    - `from config import station_api`;
    - `import django_herald_portal.views`;
    - `from django_warden_fabric.views import chrome_home`;
    - a module-scope `importlib.import_module("config.station_api")`.
  - Detector mutations, each turning its direct cases red:

    | Detector mutation | Direct cases that fail |
    |---|---|
    | exact-name matching | 6 |
    | no `from`-alias expansion | 6 |
    | no dynamic-call scan | 9 |
    | walking function bodies | 4 cases, plus the real-file test |
- **F4.** The duplicate `review_loop_iteration` was already removed in the send-back commit. Nothing changed here.
- **F6 — AC2 and I/O-matrix gaps.**
  - `test_flag_off_matches_urlconf_without_index` (`:425`) is parametrized over anonymous and admin × GET and OPTIONS. It asserts the same status (404), `Content-Type` and body with and without the index. This replaces the three body-only tests and adds admin OPTIONS.
    - Mutation, the method check before the flag: `[anonymous-options]` and `[admin-options]` fail, `405 == 404`.
  - `test_flag_on_post_answers_what_warden_answers` (`:553`) covers anonymous and admin POST: 405, as `POST /stations/warden/` gets.
    - Mutation, the role check before the method check: `[anonymous]` fails, `403 == 405`.
  - The herald-only test (`:508`) now asserts `_index_rows(...) == [herald / mounted / /stations/herald/ / (/stations/herald/,)]`.
    - Mutation, dropping the `is_switcher_tile` filter: the test fails.
- **F7 — escaping (`test_flag_on_absent_reason_renders_escaped`, `:646`).**
  - `absent_reason` is monkeypatched to return a reason carrying `<script>alert('index')</script>`.
  - The test asserts no raw `<script>alert(` in the body, the escaped `&lt;script&gt;alert(` present, and herald's row text equal to the reason.
  - Mutation, `{{ row.reason|safe }}`: the test fails.
- **F8 — the child's database (`_test_database_url`, `:278`; `_run_child`, `:329`).**
  - The URL is derived only from this run's test-database settings: PostgreSQL, with a name starting `test_` or equal to `TEST.NAME`. Credentials and the database name are percent-quoted, and a socket host goes in `?host=`.
  - Anything else calls `pytest.fail`; there is no fallback to the environment's `DATABASE_URL`.
  - Every child payload reports the database it used, and the parent asserts it equals its own test database (`:347`).
  - New direct tests:
    - `test_child_database_url_refuses_anything_but_the_test_database` (`:379`): not PostgreSQL, not a test name, no name, not the `TEST.NAME`;
    - `test_child_database_url_round_trips_the_test_database` (`:403`) and `test_child_database_url_keeps_a_socket_host` (`:410`), both through `environ.Env.db_url_config`.
  - Mutations:
    - dropping the test-database check: three refusal cases fail;
    - an unquoted password: `[tcp-with-credentials]` fails;
    - the child given `os.environ["DATABASE_URL"]`: all three child tests fail.
- **F10.**
  - The Spec Change Log records `src/platform/tests/_urls_without_stations_index.py` as a deviation, with its reason.
  - The team-memory entry is renamed with `git mv` to `story-91-1-stations-index-is-held-for-its-independent-landin.md` and reworded: it is held for review as draft PR #2137, not landed, and iteration 1 sent it back. Its `MEMORY.md` line was rewritten to match.
- **Surface.** `spec-surface-check` and `spec_surface_reconcile.py` named no drift: the governing memlogs have already moved and name these paths. So there is no memlog entry and no stamp.
- **Environment.** The origin/main merge added `pyforge-warden` to `platform-ci-test` (warden 16.1). This worktree's installed env predated it, and `platform-ci-local` only installs a missing env, so its first run failed 15 `test_warden_fleet_inventory.py` tests with `No module named 'pyforge.warden'`. After `pixi install --frozen -e platform-ci-test` from the committed lock, they pass. No repo file changed for this.
- **Gates, all run after the last source edit:**
  - `pyforge-steward-test`: 0 (2366 passed, 3 skipped; 46 new meta cases);
  - `lint-types`: 0;
  - `platform-ci-local -- --test`: 0 after the env sync (7 of 7 steps; full suite 1282 passed, 14 skipped);
  - `spec-surface-check`: 0, re-run after this entry;
  - `detectors-ci`: 0;
  - flag gate `--spec`: 0, verdict `pass`;
  - the test file alone against a private PostgreSQL: 26 passed.

Status stays `in-progress`, and `landing_review` is unchanged. A fresh independent landing review (iteration 2) gates the landing.

### 2026-10-11 — Independent landing review, iteration 1: sent back (3 medium, 3 low patch; 2 low defer)

Separate agent, review of the story against merge-base 3c85a29a64 at ef261b671c. The production code holds: the flag is read first and OFF hands the request to Wagtail's serve (a fresh-interpreter child answers 404 with no `config.station_api` load and no `config.optional_components` record); a published Wagtail page at `/stations/` is byte-identical with and without the index (checked with a corrected test); anonymous and tenant-only sessions get an empty 403; rows go through `is_switcher_tile`; POST is 405, method before roles; a `<script>` reason renders escaped; the herald-absent child meets AC4/AC5; Boundaries hold (no `pyforge` import under `src/platform`, no settings/asgi/station_api change, no migration); the flag is registered in all four places. The tests do not meet AC9.

- `[medium]` `[patch]` F1 `src/platform/tests/test_stations_index.py:217-221` the published-page test puts the page under the tree root (pk 1), not the default site's root page, so `/stations/` answers 404 with and without the index and the test cannot fail; AC2's second bullet is untested and the "bare `Http404` instead of the catch-all" mutation survives. Fix: `Site.objects.get(is_default_site=True).root_page`; assert 200 and the page title.
- `[medium]` `[patch]` F2 `test_stations_index.py:188-209` AC2's `sys.modules` check runs in-process after `config.urls` is already imported, so a module-scope `config.station_api` load is never seen (three module-scope mutations survive). Fix: a fresh-interpreter child (flag OFF, one GET, then `sys.modules` and the logger), as AC2 says.
- `[medium]` `[patch]` F3 `src/shared/packages/pyforge-steward/tests/meta/test_stations_index_boundaries.py:30-35, :42-44` the AC7 meta-test misses `from config import station_api`, portal submodule imports (`import django_herald_portal.views`, `from django_warden_fabric.views import ...`; it matches names exactly, not by prefix) and a module-scope `importlib.import_module("config.station_api")`.
- `[low]` `[patch]` F4 frontmatter carries `review_loop_iteration` twice (0, then 1); remove the first.
- `[low]` `[patch]` F5 `test_stations_index.py:193` pops `sys.modules["config.station_api"]` and never restores it (order-dependence); `monkeypatch.delitem` or F2's child.
- `[low]` `[patch]` F6 AC2 / I/O-matrix gaps: admin `OPTIONS` untested; admin GET and published-page tests compare body only (add status and Content-Type); anonymous POST to 405 untested (swapping the role and method checks survives); the herald-only test counts "mounted" over the whole body instead of `_index_rows`.
- `[low]` `[patch]` F7 no regression test that the reason stays escaped (a `|safe` mutation survives). Patched rather than deferred: one test.
- `[low]` `[patch]` F8 `test_stations_index.py:342-361` off PostgreSQL the AC4 child falls back to the environment's `DATABASE_URL` and could write a session row to a non-test database; the child must use only the test database or refuse.
- `[low]` `[reject]` F9 `/stations/`'s 405 carries `Allow: GET, HEAD` where warden's carries `Allow: GET`; the spec allows HEAD and compares status only.
- `[low]` `[patch]` F10 `src/platform/tests/_urls_without_stations_index.py` is outside Boundaries' path list (AC2's `override_settings` needs a URLconf): record the deviation in the Spec Change Log; the team-memory entry says "landed draft PR #2137" while the landing is held: correct its wording.

Gates: `pyforge-steward-test` 0 (2320 passed), `lint-types` 0, `spec-surface-check` 0, `platform-ci-local -- --test` 0 (1222 passed), flag gate `--spec` pass, `docs-currency-check` 0, `makemigrations --check` 0; `detectors-ci` 1 only on `ledger-direction` for warden 16-1 (main moved; clears on merging main).

Send-back: F1-F8 and F10 in one pass; a fresh independent landing review (iteration 2) gates the landing.

### 2026-10-11 — Verify-fix completion (implementer)

Implementer session on 850a1fda6c: 00281fa91b, which holds the killed verify-fix turn's edits, merged with origin/main. One file changed, `src/platform/tests/test_stations_index.py`. The view, template, URLconf, flag files and every other path are untouched.

- **Root cause.** `test_flag_on_herald_absent_lists_reason_once` asserted that 87.1's remedy text is absent from the child's whole combined stdout and stderr. The host log carries that text by design, on two records:
  - 87.1's own WARNING on `config.optional_components`, since `import_optional` logs `"%s %s", reason, remedy`;
  - herald 37.1's WARNING on `django_herald_portal`.

  AC5 forbids the remedy in response bodies only, and Boundaries forbid changing 87.1's record or log. So the assertion contradicted the spec, and the implementation was right. The child also never checked AC5 on any response body.
- **Why it surfaced now.** Herald 37.1 was already in this story's base (e4ab638bb6), and the origin/main merge brought nothing under `src/platform/`. The test never passed in this form: the dispatch's verify stopped at the Ruff step (I001) before the full suite ran.
- **AC4 and AC5: `test_flag_on_herald_absent_lists_reason_once` (`:451`).**
  - The child (`_build_herald_absent_index_child`, `:368`) now only gathers facts. It makes two admin GETs, then prints one marker line holding both statuses, both bodies, `absent_reason("herald")`, and whether `config.asgi` was imported.
  - The fix turn's half-done edits are gone: the `html` and `re` imports, the regex over `<tbody>`, the in-process log handler, and an unused `json` import. Every child import is now used.
  - The parent asserts each of these:
    - `config.asgi` was never imported (AC4's precondition);
    - the statuses are `[200, 200]`;
    - the reason names `herald` and `pyforge.herald`;
    - AC5 holds on both bodies (`:495`): no remedy, no `Traceback`, no `sys.prefix`, no `BASE_DIR`;
    - herald's row is exactly herald / absent / the reason / no link (`:500`);
    - every other row reads mounted with its own link, and the seven other `STATION_TOKENS` are among them;
    - the combined output carries exactly one JSON record on logger `config.optional_components` whose event holds the reason (`:515`).
  - That last count is 87.1's record, counted by logger name. Herald's portal record is neither counted nor forbidden.
  - The child env pins the existing settings `DJANGO_LOG_FORMAT=json` and `DJANGO_LOG_LEVEL=WARNING`, so each record is one parseable line whatever the caller's env.
- **AC3: row order (`test_flag_on_admin_lists_switcher_tiles`, `:273`).**
  - The fix turn's `re.findall(r"<tr>\s*<td>([^<]+)</td>", …)` read only the first cell and checked no state or link. It broke on a `<tr>` attribute, and on a reformatted cell because it captured the whitespace.
  - Rows now come from `_index_rows` (`:136`), a stdlib `HTMLParser` over `<tbody>`. It returns each cell's text with entities decoded and the edges stripped, plus the row's link targets.
  - The test asserts `listed == expected_names` (`:292`): exactly the rows `is_switcher_tile` admits for the admin's `roles_from_request`, in sorted `station_name` order. It also asserts that `STATION_TOKENS` is a subset of `listed`, that `infra-probe` is not in it, and that every row is `mounted` with exactly `(/stations/<name>/,)`.
  - These row checks replace the body-wide `count("mounted")` and `in body` checks.
- **Mutations.** Each was applied to `config/stations_index.py` or `templates/stations/index.html`, then restored byte-identical (sha256 checked) with HEAD still at 850a1fda6c:

  | Mutation | Test that fails |
  |---|---|
  | reason rendered twice | `test_flag_on_herald_absent_lists_reason_once`, the herald-row check (`:500`) |
  | reason omitted (`<td></td>`) | same test, `:500` |
  | remedy rendered after the reason | same test, the AC5 check (`:495`) |
  | `importlib.import_module("config.station_api")` removed | same test (the reason is `None`) |
  | the view logs the reason on `config.optional_components` on every request | same test, the record count (`:515`) |
  | rows sorted in reverse | `test_flag_on_admin_lists_switcher_tiles` (`:292`) |
- **Not changed.**
  - `spec-surface-check` named no drift: both governing memlogs have already moved and name this file. So there is no memlog entry and no stamp.
  - The frontmatter's duplicate `review_loop_iteration` key is the harness's shape across the estate and is left as written.
- **Gates, all run after the last source edit:**
  - `pyforge-steward-test`: 0 (2320 passed, 3 skipped);
  - `lint-types`: 0;
  - `platform-ci-local -- --test`: 0 (7 of 7 steps; full suite 1222 passed, 13 skipped);
  - `spec-surface-check`: 0, also re-run after this entry;
  - `detectors-ci`: 0;
  - `flag-gate-check`: 0, and `flag-gate-check -- --spec <this spec>` returns `pass`;
  - the test file alone, against a private PostgreSQL: 14 passed.

Status stays `in-review`, and the landing stays held for the independent review.

### 2026-10-11 — Review pass
- verdicts: 12 findings — high 0, medium 1, low 0, false 0, maybe-false 0, reject 11
- findings:
  - `[medium]` `[patch]` Admin stations index row order was not asserted — extended `test_flag_on_admin_lists_switcher_tiles` with monotonic `body.index(name)` over sorted `expected_names`.
  - `[reject]` `[defer]` Template lacks operator intro copy — AC does not require prose beyond table; out of intent scope.
  - `[reject]` `[defer]` Tutorial omits 403 access rules — AC10 names URL, flag, and dev ON only.
  - `[reject]` `[defer]` Tutorial omits “and why” phrasing — sufficient for AC10 line scope.
  - `[reject]` `[defer]` “Detail” column legend — cosmetic; no AC.
  - `[reject]` `[defer]` Empty rows table state — no role admits zero switcher tiles for admin in practice.
  - `[reject]` `[defer]` Estate overview not updated — not in story Always list.
  - `[reject]` `[defer]` Flag cleanup_by empty — matches existing steward flags pattern; Q4 cleanup is operational follow-up.
  - `[reject]` `[defer]` Spec frontmatter missing updated date — planning hygiene only.
  - `[reject]` `[defer]` No in-product link to index — not in AC.
  - `[reject]` `[defer]` Flag-inventory regen includes unrelated rows — flag-inventory task regenerates all station reports at current SHA.
  - `[reject]` `[defer]` Diff includes baseline hash churn outside 91.1 paths — scoped stamps touch co-governor surfaces only.

## Auto Run Result

Status: in-review (landing held)

Summary: Host `/stations/` index behind `pyforge.steward.stations_index` lists switcher-visible portals as mounted (link) or absent (87.1 reason). Flag OFF delegates to Wagtail unchanged.

Files: `config/stations_index.py`, `config/urls.py`, template, flags + overlays, platform and steward tests, tutorial, flag-inventory regen, spec-surface memlogs and baseline stamps.

Review: 1 medium patch (row-order test); 11 deferred/rejected doc/UX items outside AC.

Follow-up review recommended: false

Verification: `platform-ci-local --test` PASS; `pyforge-steward-test` 2321 passed; `lint-types` PASS; `flag-gate-check` ok; `python scripts/spec_surface_reconcile.py` exit 0; `spec-surface-check` ok; AC1 37.1 merge on `origin/main` verified.

Residual: Independent landing review required (`landing_review: required`); draft PR only.

## Criteria from v6 epics.md (Story 91.1)

As the operator running the platform host, with or without every station's package installed,
I want `/stations/` to list each station portal I may reach, mounted with its link or absent with its reason,
So that one page says what the host is running and why something is missing.

**Type:** feature • **Effort:** S • **Deps:** — (cross-station gate: herald `37-1-the-herald-portal-loads-without-herald-and-says-why`; minted `blocked`, the operator flips it once 37.1 is `done` on `main`) • **FR/AD:** `spec-pyforge-unifying-strategy` UNIFY-CAP-3 (Eight portals, one session), with `spec-pyforge-unifying-strategy` UNIFY-CAP-10, UNIFY-CAP-12 and UNIFY-CAP-13; pap:AD-2; canopy:AD-11 • Dream 2026-10-11 (stations index) • operator ruling 2026-10-11 "Keep 37.1; mint steward index (Recommended)" • landing held for an independent review (marshal Story 83.18: `landing_review: required` in the spec, dispatched with `--hold-landing`)
**Flag:** `pyforge.steward.stations_index` (openfeature-file, global; production off, staging off, dev on; fallback: `/stations/` falls through to the Lane 1 catch-all as today; cleanup 90 days after ON everywhere)
**Surface:** `src/platform/config/stations_index.py` (new), `src/platform/config/urls.py` (one `path` just before the `stations/` include at `:40`), `src/platform/platformapp/templates/stations/index.html` (new), `src/platform/config/flags.json` and `flag-overlays.json`, `src/platform/tests/test_stations_index.py` (new), `src/platform/tests/test_openfeature_file_flags.py` (`_SHIPPED_BOOLEANS`), `src/shared/packages/pyforge-core/tests/unit/test_flags.py`, `src/shared/packages/pyforge-steward/tests/meta/test_stations_index_boundaries.py` (new), `docs/tutorials/local-platform-development.md` (`:59`), `docs/governance/flag-inventory/` (through its tool)
**Spec:** `planning-artifacts/specs/spec-91-1-the-stations-index-lists-each-station-portal-as-mounted-or-absent-and-why.md`
**Given** `baf4779b6d`, where `config/urls.py:40` includes `django_pyforge.urls` under `stations/` and that URLconf mounts only one `<station_name>/` include per discovered `PortalConfig` (`django_pyforge/urls.py:14`-`:17`), so `/stations/` falls to Wagtail's catch-all and answers 404. Story 87.1's `config.optional_components.absent_reason` records why herald is missing, but only the station-API 404 reads it, and only a process that imported `config.asgi` holds the record
**When** a request reaches `/stations/` with `pyforge.steward.stations_index` ON
**Then** a request with no station role, anonymous included, gets the 403 `require_station_role` gives. Any other request gets 200 and one row per discovered portal that `is_switcher_tile` admits for its roles, by station name. Each row is mounted, with a link to `/stations/<name>/`, or absent, with exactly 87.1's recorded reason and no link. The view loads `config.station_api` by module name on its first ON request, so the record exists whatever the entry point. On a host without herald, once herald 37.1 has landed, the herald row reads absent and the page answers 200
**And** with the flag OFF, `GET` and `OPTIONS /stations/` answer byte-identically to a URLconf without the index route, a Wagtail page published at that slug included, and nothing new is imported or logged. No response carries 87.1's remedy, a traceback or a path. The request writes nothing, and the diff adds no dependency or migration. A steward meta-test reads `stations_index.py` and `urls.py` with `ast` and reds a module-scope import of `pyforge.*`, a station portal package or `config.station_api`. The flag is registered in its four places, a two-state test covers it, and `flag-gate-check` passes. The local-platform tutorial names the page and its flag. Moving the flag check after the role check, answering OFF with a bare 404, answering 200 with no role, skipping the `config.station_api` load or rendering the remedy each fails a test (mutation). `pixi run --frozen -e pyforge-steward pyforge-steward-test`, `pixi run --frozen -e pyforge-guild lint-types` and `pixi run -e pyforge-guild platform-ci-local -- --test` are green. Every Spec `spec-surface-check` names gets a memlog entry and one scoped stamp, and the landing stops at a draft PR until an independent review passes
**Status:** done (herald 37.1 landed on `main` 2026-10-11, PR #2134; flipped from `blocked` under the operator's 2026-10-11 pre-authorization "Queued after 37.1")
