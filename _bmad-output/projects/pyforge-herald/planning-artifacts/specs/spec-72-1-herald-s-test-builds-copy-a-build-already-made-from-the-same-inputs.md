---
title: '72.1: Herald''s test builds copy a build already made from the same inputs'
type: 'chore'
created: '2026-12-05'
status: 'backlog'
story: 72-1-herald-s-test-builds-copy-a-build-already-made-from-the-same-inputs
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-herald/tests/meta/pages_astro.py'
  - 'src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py'
  - 'src/shared/packages/pyforge-herald/tests/conftest.py'
  - 'src/shared/packages/pyforge-herald/tests/meta/test_build_cache.py'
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
- A build's key is a digest of: the build variables `astro_build` and `_astro` set (the `PYFORGE_*`, `PAGES_*`,
  `HERALD_*` and `SITE_URL` values, with a directory value replaced by a digest of its contents), and a digest of the
  build tree the build reads (the process's copy of `docs-site/` without `node_modules/`, `dist/` and `.astro/`, and
  the repository paths the build reads). A value the key cannot read makes the build uncacheable.
- The cache lives in a directory every xdist worker of the run shares (the run's base temporary directory's parent),
  so it lasts one run. The first build under a key takes a file lock, builds into the cache, and releases; another
  build under the key waits on the lock, then copies the cached output into its own output directory.
- Each test reads its own copy, so no test reads another's output, which answers the 2026-11-27 entry.
- `astro_build` and `test_agent_surface_and_changes.py`'s own `_astro` both go through the cache.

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

- **AC1: one build per key.** A run of the live half on eight workers makes no more Astro builds than it has distinct
  keys, counted by `tests/meta/test_build_cache.py`'s probe (or a `/proc` sampler as in the profile), and this spec
  records the count beside the profile's 49.
- **AC2: each test has its own copy.** A test that writes into its build's output leaves the cached output and every
  other test's copy unchanged.
- **AC3: a changed input builds again.** Changing any key input (a build variable, a file under the inputs directory,
  a file in the build tree) gives a new key and a new build; a value the key cannot read builds without the cache.
- **AC4: the lock holds.** Two workers asking for one key at once make one build; a build that fails releases the
  lock, and the next asker builds.
- **AC5: the saving is measured.** Herald's live half, run alone on eight workers as in the profile, takes less CPU
  than the profile's 1,510 CPU-seconds, and this spec records the CPU and wall it takes.

## Verification

- `pixi run --frozen -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/meta/test_build_cache.py -q`
- `pixi run --frozen -e pyforge-herald pyforge-herald-live-test`

</intent-contract>
