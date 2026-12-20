---
title: '72.1: Herald''s test builds copy a build already made from the same inputs'
type: chore
ticket: 1
created: '2026-12-05'
status: done
followup_review_recommended: false
baseline_revision: '3784db5881b6ade36915f5d6c319c157c4539f0a'
story: 72-1-herald-s-test-builds-copy-a-build-already-made-from-the-same-inputs
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 0
declared_low_risk: false
surface: ["src/shared/packages/pyforge-herald/tests/meta/herald_build_cache.py", "src/shared/packages/pyforge-herald/tests/meta/pages_astro.py", "src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py", "src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py", "src/shared/packages/pyforge-herald/tests/conftest.py", "src/shared/packages/pyforge-herald/tests/meta/test_build_cache.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/dreams/pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-site-builds-run-side-by-side-each-worke/tickets/story-herald-s-site-builds-run-side-by-side-each-worke-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-test-builds-keep-the-docs-pages-they-al/tickets/story-herald-s-test-builds-keep-the-docs-pages-they-al-plan.md
warnings: []
deferred:
  - summary: >-
      test_one_generator.py::test_51_1_the_stories_epics_tiles_the_hero_and_the_scale_table_equal_the_planted_counts
      failed once on main's files, without the cache: the counted fixture's build showed the real repository's
      counts (2,105 / 618) instead of the planted 52 / 36.
    evidence: |-
      2026-12-05, herald's live half alone on eight workers with main's test files (Story 72.1's same-day baseline).
      Not reproduced: a build without a root and then the fixture's build, in one copy, showed 52 / 36, and the three
      cache runs passed it. A build whose output depends on what ran before it in its copy (Story 61.1's cacheDir,
      node_modules/.astro-<hash>/, or a race) would, through Story 72.1's cache, reach every test sharing its key.
    location: src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py:509
    severity: medium
---

<intent-contract>

## Intent

**Problem:** herald's live half is the heaviest lane of a full preflight: 1,441 of 4,759 CPU-seconds (30%) on PR
#2495's head. A profile of `pyforge-herald-live-test` alone on `52e5953e03` (2026-12-05, eight workers) took 121 s of
wall and about 1,510 CPU-seconds. A `/proc` sampler that attributed CPU by command line found the Astro builds of the
docs site took 797 to 825 CPU-seconds (57%), and the steps each build runs (pagefind, `verify_claims.py`,
`docs_roadmap.py`, esbuild) 250 more. The run made 49 builds. Fingerprinted by their build variables and a digest of
their inputs directory, they are 18 distinct builds: one made 12 times, one 9 times, one 7 times. Story 59.1's groups
keep each module's builds on one worker, but no module and no worker can use a build another made from the same
inputs. The herald Dream's entry of 2026-11-27 found four such repeats among about 20 builds and left them, because
sharing an output would join tests that each read their own.

**Approach:** cache a build by its inputs, and give each test its own copy.
- A build's key is a digest of three parts:
  - the child's whole environment, less a named ignore list the story writes and a test holds (at least
    `PYTEST_CURRENT_TEST`, `PYTEST_XDIST_WORKER` and pytest-cov's `COV_CORE_*` values). Each value is keyed by what
    it is, except the named path inputs, whose values are per-test temporary paths: `HERALD_PAGES_REPO_ROOT` and
    `PAGES_BUILD_INPUTS_DIR` are keyed by a digest of the contents they name, and a `NODE_OPTIONS`
    `--import=file://...` by a digest of the file (`test_one_generator.py`'s clock file), never by the path, so two
    tests with the same inputs share a key. The build reads `PAGES_BUILD_INPUTS_DIR` only as a location
    (`agent-surface.ts`), so keying it by content is sound. Every other value is keyed literally; this reaches
    `GITHUB_SHA` and `GITHUB_RUN_ID` (`pages_astro.BUILT_FROM_ENV`) and the marketplace rewrite's
    `GITHUB_SERVER_URL` and `GITHUB_REPOSITORY`. No other path is walked: digesting every value that names a path
    would also walk `HOME`, `PWD`, `CONDA_PREFIX`, `TMPDIR` (which holds the cache and every worker's build tree as
    they write) and sockets such as `SSH_AUTH_SOCK`. The story lists every path-valued variable the build helpers
    set, and a test fails when a helper sets one the list lacks;
  - the build's argv less its output path;
  - a digest of the build tree it reads: the process's copy of `docs-site/` without `node_modules/`, `dist/`,
    `.astro/` and the two directories builds write into the copy, `public/` and `build/` (left out of copies at
    `make_build_tree`), so a key never depends on what ran before.

  In every literal value and in the argv, the root of the worker's own copy (`build_site_dir()`'s parent, which
  `build_astro_bin()` names) is replaced by a placeholder, so two workers making the same build share a key. A value
  the key cannot read makes the build uncacheable.
- A build's side effects in the worker's copy are part of its output: the cache stores the copy's `public/` and
  `build/` beside the output and, on a hit, replaces the copy's two directories with them (cleared, then copied, as
  `populatePublic` clears `public/` before every build), so a test that reads `build_site_dir() / "public"` after its
  build (`test_one_generator.py`'s `test_43_3_ac3`) reads what its own build would have written. A hit also returns
  the cached exit code, stdout and stderr.
- The cache lives for one run: under xdist in the controller's base temporary directory (the workers' base
  temporary directories' parent), and without xdist in the process's own base temporary directory, never in
  `pytest-of-<user>/`, which outlives the run and concurrent runs share. The first build under a key takes a file
  lock, builds into the cache, and releases; another build under the key waits on the lock, then copies the cached
  output into its own output directory. A failed build releases the lock and caches nothing.
- Each test reads its own copy, so no test reads another's output, which answers the 2026-11-27 entry.
- `astro_build` and `test_agent_surface_and_changes.py`'s own `_astro` both go through the cache, and the cache logs
  one line per build and per hit, which AC1 counts.

Ledger key: `72-1-herald-s-test-builds-copy-a-build-already-made-from-the-same-inputs`.

### Living CAP citations

- spec-pyforge-steward:STEWRD-CAP-175 (realized here; no text change in this station's Spec).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Key a build on everything it reads; when in doubt, build.
- Copy the cached output; never hand a test the cache's directory.

**Never:**
- Never remove or weaken an assertion, skip or re-mark a test, or change a coverage report or floor.
- Never change the Pages build (`pages-build`), which builds once, in the real tree.
- Never keep the cache past the run.

## Acceptance Criteria

**Given** herald's live half on eight workers
**When** two tests in any modules or workers ask for a build with the same key
**Then** Astro runs once for that key and each test reads its own copy
**And** every test passes with the same assertions

- **AC1: one build per key.** A run of the live half on eight workers, with the docs-site install present
  (`HERALD_DOCS_SITE_REQUIRED=1`, so no built-site test skips), makes no more Astro builds than it has distinct keys,
  counted from the cache's log, and this spec records the count beside the profile's 49.
- **AC2: each test has its own copy.** A test that writes into its build's output leaves the cached output and every
  other test's copy unchanged.
- **AC3: a changed input builds again.** Changing any key input (any environment variable outside the ignore list,
  a file under a named path input, the `--import` file, a file in the build tree) gives a new key and a new build;
  the same build asked for by two workers gives one key (the copy's root is a placeholder), and two tests whose
  inputs directories hold the same files give one key (a named path input is keyed by its contents);
  a build after another in the same copy keeps its key (the directories builds write are not in it); a value the key
  cannot read builds without the cache.
- **AC3a: a build's side effects come with it.** On a hit, the worker copy's `public/` and `build/` hold what the
  cached build wrote, and `test_43_3_ac3` passes on a hit as on a miss; the hit returns the cached exit code, stdout
  and stderr.
- **AC4: the lock holds, and the cache lives one run.** Two workers asking for one key at once make one build; a
  build that fails releases the lock, caches nothing, and the next asker builds; a run without xdist keeps its cache
  in its own base temporary directory.
- **AC5: the saving is measured.** Herald's live half, run alone on eight workers as in the profile, takes less CPU
  than the profile's 1,510 CPU-seconds, and this spec records the CPU and wall it takes.

## Verification

- `HERALD_DOCS_SITE_REQUIRED=1 pixi run --frozen -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/meta/test_build_cache.py -q -n 8 --dist loadgroup`
- `pixi run --frozen -e pyforge-herald pyforge-herald-test-built`

</intent-contract>

## Auto Run Result

**Status:** done

### Summary

Herald's test Astro builds are cached for one run. `tests/meta/herald_build_cache.py` keys a build by its environment
less `ENV_IGNORE` (`PYTEST_CURRENT_TEST`, `PYTEST_XDIST_WORKER`, `COV_CORE_*` and the cache's own
`HERALD_BUILD_CACHE_ROOT`), with `HERALD_PAGES_REPO_ROOT`, `PAGES_BUILD_INPUTS_DIR` and a `NODE_OPTIONS` `--import=`
file keyed by their contents; by its argv less the `--outDir` value; and by a digest of the process's copy of
`docs-site/` less `node_modules/`, `dist/`, `.astro/`, `public/` and `build/`. A tree digest keys each link by where it
resolves, so two roots that differ only in a link's target are two keys. The copy's root is a placeholder in every
literal value, the argv and the stored streams, so workers share keys and a hit's stdout names the asker's own copy
and output. `pages_astro.astro_build` and `test_agent_surface_and_changes._astro` hand their builds to
`run_cached_build`, which takes a per-key file lock, copies a hit's output, restores the copy's `public/` and `build/`
as the cached build left them, and caches no failed build. `tests/conftest.py` sets the run's cache directory: the
controller's base temporary directory under xdist, the process's own without it. A helper or caller that hands a
build an unregistered path-valued variable fails (`UnregisteredPathInputError`), and
`test_every_variable_the_build_helpers_set_is_classified` fails when a helper sets a variable neither
`PATH_VALUED_BUILD_ENV` nor `LITERAL_BUILD_ENV` names. `test_build_cache.py` (23 tests, marked `live_tree`) judges the
cache with a stand-in build and once over Astro; each of thirteen mutations of the cache turns its test red.

### Repair after the refused landing (2026-12-05)

The dispatched run (`pyforge-herald-20261205T072647778Z-5dec918d`) was refused at landing (MRS-DISP-056: red
`steward-live-test (4)` and `scribe-live-test`). An interactive session repaired the branch:
- `test_build_cache.py` had no `live_tree` mark, so herald's package half imported `pages_astro.py`; steward's
  trigger-map tests found it reading `docs-site/` and handing over the repo root. It is now marked.
- The unmarked module also ran Astro builds under the dispatch's tmpfs `TMPDIR`, where they fail (Story 117.13). The
  verify-fix session had moved build trees onto the repository's disk (`_herald_site_mkdtemp`, `_astro_out_dir`) and
  rewritten `test_site_builders_share_a_worker.py`, dropping its non-vacuity assertion. Both are reverted to main.
- An unreadable or non-regular file under a named path input leaves the build uncached; a hit's streams name the
  asker's own path inputs; `astro_build` writes `.pages-build-site-url` after the cache returns; the controller
  removes the run's cache at session end (review nits N1 to N5).
- The cache directory was each worker's own base temporary directory, so no build was shared across workers (AC4).
- The herald memlog line was a decision line; it is now a Surface reconcile line.
- AC1 and AC5 were not measured; they are below.

### AC1 and AC5 records

Herald's live half (`tests/unit` and `tests/meta`, `-m "live_tree and not slow"`, `-n auto` with
`PYTEST_XDIST_AUTO_NUM_WORKERS=8`, `--dist loadgroup`, `--cov`, `HERALD_DOCS_SITE_REQUIRED=1`, `TMPDIR` on disk), run
alone on 2026-12-05 in a systemd scope with a `/proc` sampler counting `astro build` processes:

| Run | Tests | Wall | CPU (user + sys) | Astro runs (sampler) | Cache log |
|---|---|---|---|---|---|
| cache, run 1 | 855 passed | 58.5 s | 370.0 s | 19 | 14 build, 24 hit, 4 failed; 18 distinct keys |
| cache, run 2 | 855 passed | 63.2 s | 387.9 s | 19 | 14 build, 24 hit, 4 failed; 18 distinct keys |
| cache, run 3 | 855 passed | 64.0 s | 412.3 s | 19 | 14 build, 23 hit, 4 failed; 18 distinct keys |
| main's files, same day | 833 passed, 1 failed | 93.3 s | 813.2 s | 44 | none |
| profile, 2026-12-05 (`52e5953e03`) | 834 passed | 118.4 s | 1,510 s | 49 (18 distinct) | none |

- AC1: each run made 18 Astro runs in the run's cache (14 cached builds and 4 builds that fail by design) for 18
  distinct keys, against the profile's 49 builds of 18 distinct fingerprints. The sampler's 19th is
  `test_a_real_build_is_built_once_and_copied`, which builds in its own cache directory.
- AC5: median 387.9 CPU-seconds and 63.2 s of wall, against the profile's 1,510 CPU-seconds and 118 s, and the same
  day's 813 CPU-seconds and 93 s on main's files.
- Two builds of one key in two copies of `docs-site/` at different paths gave byte-identical outputs (478 files), so a
  hit from another worker is what the asker's own build would have written.
- The main's-files run failed `test_one_generator.py::test_51_1_the_stories_epics_tiles_the_hero_and_the_scale_table_equal_the_planted_counts`:
  its fixture build showed the real repository's counts (`2,105 / 618`) instead of the planted `52 / 36`. That run
  had no cache, so the failure predates this story; the three cache runs passed it.

### Verification

- `HERALD_DOCS_SITE_REQUIRED=1 pixi run --frozen -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/meta/test_build_cache.py -q -n 4 --dist loadgroup`: 21 passed.
- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q -n 8 --dist loadgroup`: 64 passed.
- `pixi run --frozen -e pyforge-scribe pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py -q`: 10 passed.
- `HERALD_DOCS_SITE_REQUIRED=1 pixi run --frozen -e pyforge-herald pyforge-herald-test` and `pyforge-herald-live-test`:
  1185 passed and 3 skipped; 857 passed and 5 passed.
- `test_build_cache.py` after the review fixes: 23 passed.

### Review

An independent review (a separate session) of the repaired branch found nothing blocking. It confirmed that no
assertion is removed or re-marked, that xdist gives each worker `<controller>/popen-gwN`, and that the lock, failed-build
and restore tests fail with their mechanism removed. Its should-fix, the unexplained `test_51_1` failure on main's
files, is the deferred entry above. Its nits N1 to N5 are fixed. Not fixed: N6, the path-variable guard reads only
variables whose value differs from this process's own (a test that `monkeypatch.setenv`s a directory and edits it
between two builds would get a stale hit; no test does); N7, the real-build test compares a hit with its own entry,
and the cross-copy identity is the one-off experiment recorded above; N8, the marshal landing line in the herald
memlog names the refused run, as marshal wrote it.

## Criteria from v6 epics.md (Story 72.1)

As the operator whose PR waits on herald's live half,
I want a test build whose inputs match a build already made in the run to copy that build instead of making it again,
So that herald's live half stops spending most of its CPU on repeated Astro builds.

**Type:** chore • **Effort:** M • **Deps:** herald 59.1, herald 61.1 • **FR/AD:** spec-pyforge-steward:STEWRD-CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py` (the build cache beside `astro_build` and `build_site_dir`), `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py` (its own `_astro` call goes through the cache), `src/shared/packages/pyforge-herald/tests/conftest.py`, `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py` (its `public/` reader holds on a hit), `src/shared/packages/pyforge-herald/tests/meta/test_build_cache.py` (new), `planning-artifacts/test-architecture.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-72-1-herald-s-test-builds-copy-a-build-already-made-from-the-same-inputs.md`
**Given** a profile of `pyforge-herald-live-test` alone on `52e5953e03`: 49 Astro builds, 18 distinct by their build variables and a digest of their inputs directory (one made 12 times, one 9 times, one 7 times), the builds taking 797 to 825 CPU-seconds and the steps they run 250 more, of the run's 1,510
**When** a test build's key — the child's environment less a named ignore list, each value keyed literally except the named path inputs (`HERALD_PAGES_REPO_ROOT`, `PAGES_BUILD_INPUTS_DIR`, the `NODE_OPTIONS` `--import` file), which are keyed by a digest of their contents and never by their per-test paths, its argv less the output path, and a digest of the build tree it reads less the `public/` and `build/` directories builds write, with the worker copy's root a placeholder throughout — matches a build already made in the run, in any module and any xdist worker
**Then** the build is copied from the cached output into the test's own output directory, the worker copy's `public/` and `build/` are restored as the build left them, the cached exit code and output are returned, and Astro does not run; the first build under a key holds a lock the others wait on; and a run with the docs-site install present makes no more builds than it has distinct keys, counted from the cache's log
**And** a build whose key cannot be computed builds as before, the cache lives one run (the controller's base temporary directory under xdist, the process's own otherwise), every test passes with the same assertions, and herald's live half takes less CPU than before, measured the same way
**Status:** done
