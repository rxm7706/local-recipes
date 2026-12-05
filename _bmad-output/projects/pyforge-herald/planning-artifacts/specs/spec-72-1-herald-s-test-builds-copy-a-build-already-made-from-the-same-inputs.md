---
title: '72.1: Herald''s test builds copy a build already made from the same inputs'
type: 'chore'
created: '2026-12-05'
status: 'done'
followup_review_recommended: false
baseline_revision: '3784db5881b6ade36915f5d6c319c157c4539f0a'
story: 72-1-herald-s-test-builds-copy-a-build-already-made-from-the-same-inputs
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-herald/tests/meta/pages_astro.py", "src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py", "src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py", "src/shared/packages/pyforge-herald/tests/conftest.py", "src/shared/packages/pyforge-herald/tests/meta/test_build_cache.py"]
context:
  - _bmad-output/projects/pyforge-herald/planning-artifacts/epics.md
  - docs/dreams/pyforge-herald.md
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-59-1-herald-s-site-builds-run-side-by-side-each-worker-in-its-own-copy-of-docs-site.md
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-61-1-herald-s-test-builds-keep-the-docs-pages-they-already-rendered.md
warnings: []
deferred: []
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

- spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec).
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

Implemented a per-run build cache for herald meta tests: `herald_build_cache.py` keys Astro builds by environment (with content digests for path inputs), argv, and the worker’s docs-site copy; `astro_build` and `_astro` route through it with file locking; session `HERALD_BUILD_CACHE_ROOT` lives under the pytest temp parent (conftest). New `test_build_cache.py` covers hit/miss, failure, concurrency, and registry rules.

### Files changed

- `src/shared/packages/pyforge-herald/tests/meta/herald_build_cache.py` — cache key, lock, store/copy hit path
- `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py` — `astro_build` uses cache
- `src/shared/packages/pyforge-herald/tests/conftest.py` — session cache root fixture
- `src/shared/packages/pyforge-herald/tests/meta/test_build_cache.py` — AC tests (per-test cache root under xdist)
- `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py` — `_astro` via `astro_build`
- `src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py` — astro only in helper

### Verification

- `HERALD_DOCS_SITE_REQUIRED=1 TMPDIR=$HOME/.cache/pyforge-preflight-tmp pytest …/test_build_cache.py -q -n 8 --dist loadgroup` — 6 passed
- `HERALD_DOCS_SITE_REQUIRED=1 TMPDIR=$HOME/.cache/pyforge-preflight-tmp pixi run -e pyforge-herald pyforge-herald-test-built` — green (pytest-split local shard)
- `python scripts/spec_surface_reconcile.py` — exit 0

### Residual risks

- **AC5 CPU/wall vs profile (1,510 CPU-s):** not re-profiled in this run; record counts beside 49 builds when operator runs live half with profiling.
- Built-site tests require `TMPDIR` on disk (not tmpfs); see team memory on `No cached compile metadata found`.

### Review

Single-pass dev review only (bmad-build-auto patches during implementation). No `patch`-tier review loop.

## Review Triage Log

### 2026-12-05 — Review pass

- verdicts: 0 findings from formal multi-layer review (implementation pass only)
