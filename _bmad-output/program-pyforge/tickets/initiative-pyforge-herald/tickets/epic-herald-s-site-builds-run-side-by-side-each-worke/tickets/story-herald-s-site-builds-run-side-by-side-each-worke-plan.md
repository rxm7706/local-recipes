---
title: '59.1: Herald''s site builds run side by side, each worker in its own copy of docs-site'
type: chore
ticket: 1
created: '2026-11-26'
status: done
story: 59-1-herald-s-site-builds-run-side-by-side-each-worker-in-its-own-copy-of-docs-site
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-herald/tests/meta/pages_astro.py'
  - 'src/shared/packages/pyforge-herald/tests/conftest.py'
  - 'src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py'
  - 'src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py'
  - 'src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/dreams/pyforge-herald.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `pyforge-herald-live-test` takes 189 s alone and 465 s inside a full preflight, where it is the critical path; its CI shards take 132 to 148 s of tests. Its site builds, 162 s alone, all run in one xdist worker, because every build writes the one `docs-site/` tree (`public/`, `.astro/`, Astro's cache under `node_modules/`). The modules whose fixtures build are also built again in each worker that runs one of their tests.

**Approach:** `pages_astro` gives each worker its own copy of the repository for building: every top-level entry a link to the real one, `docs-site/`'s sources copied, and `node_modules/` a directory of links, so a build writes only its worker's copy. Every build helper runs Astro there. `tests/conftest.py` groups the tests of a module that builds by the module-scoped fixtures they use, so a module fixture is built in one worker and the modules' builds spread over the workers.

Ledger key: `59-1-herald-s-site-builds-run-side-by-side-each-worker-in-its-own-copy-of-docs-site`.

### Living CAP citations

- spec-pyforge-steward:STEWRD-CAP-175 (realized here; no text change in this station's Spec).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe.
- Measure before and after with the harness that measured the baseline.
- Build from a copy of `docs-site/` taken when the worker starts; the real tree is read, never written, by a test's build.

**Never:**
- Never delete, skip or re-mark a test to gain time.
- Never lower a coverage floor.
- Never change the preflight's docs-site mutex or its lane order (steward Story 105.1).

## Acceptance Criteria

**Given** herald's live half with every build in one worker
**When** each worker builds in its own copy and a builder module's tests are grouped by the module fixtures they use
**Then** the live half passes with the counts it had and takes under 90 s alone on 16 threads

- **AC1 — Herald's live half passes.** Expected: exit 0; `812 passed`.

  ```bash
  HERALD_DOCS_SITE_REQUIRED=1 pixi run --frozen -e pyforge-herald pyforge-herald-live-test
  ```

- **AC2 — The build-isolation tests pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py -q
  ```

</intent-contract>

## Evidence (2026-11-26)

Three builds in three private copies ran side by side in 7.5 s where one build in the real tree takes 6.4 s (`astro build`, 109 pages, 461 files). The three copies wrote identical sites; against the real tree's build, 95 HTML files differ only in Astro's scoped class names (`astro-g5ptsecz` against `astro-ck64acg7`), which Astro derives from file paths. Single-process module times: `test_one_generator.py` 57 s, `test_site_shell.py` 37 s, `test_agent_surface_and_changes.py` 36 s, `test_pages_artifact.py` 25 s, `test_docs_site_nav.py` 7 s.

## Review round (2026-11-26)

The independent review found a blocker: `test_43_3_ac3_public_serves_the_twins_downloads_exports_and_licences` built in its copy and then read the real `docs-site/public/`, which no test's build writes any more. In a fresh CI checkout that directory does not exist, and on a laptop it held an old build's output, so the test passed without checking anything; a full preflight then reddened it once `pages-build` had rewritten the real tree. It now reads `build_site_dir() / "public"`, and `test_no_test_reads_a_build_output_of_the_real_tree` reds any test that joins `DOCS_SITE` with `public`, `build` or `.astro`. Also from the review: the copy keeps links (`src/content/docs` links to `docs/` as in the real tree); the tests sharing any module fixture form one group (the connected parts), so a fixture used with another is built once; the build-isolation module imports the helper, so it runs in the live half, and the trigger map declares the helper's root handoff.

Measured: `pyforge-herald-live-test` alone 52 to 58 s on 16 threads, 822 passed (189 s before); in a full preflight 105 to 118 s on 6 workers.

## Criteria from v6 epics.md (Story 59.1)

As the operator whose preflight and PR wait on herald's live half,
I want each xdist worker to build the site in its own copy of `docs-site/`, and the tests of a module that builds to share a worker by the module fixtures they use,
So that herald's 25 or so builds run side by side instead of one after another.

**Type:** chore • **Effort:** M • **Deps:** herald 58.1 • **FR/AD:** spec-pyforge-steward:STEWRD-CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py`, `src/shared/packages/pyforge-herald/tests/conftest.py`, `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py`, `src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py`
**Spec:** `planning-artifacts/specs/spec-59-1-herald-s-site-builds-run-side-by-side-each-worker-in-its-own-copy-of-docs-site.md`
**Given** `pyforge-herald-live-test` takes 189 s alone and 465 s in a full preflight, its builds (162 s alone) in one worker because each writes the one `docs-site/` tree; three builds in private copies ran side by side in 7.5 s where one takes 6.4 s, and wrote identical sites
**When** `pages_astro` gives each worker a copy of the repository for building (links, `docs-site/`'s sources copied, `node_modules/` a directory of links), every build helper runs Astro there, and `tests/conftest.py` groups a builder module's tests by the module-scoped fixtures they use
**Then** the live half passes with the counts it had and takes under 90 s alone on 16 threads
**And** no test's build writes the real `docs-site/`, two builds never share a copy at once, and a test holds that every build helper runs in the worker's copy
**Status:** done
