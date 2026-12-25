# Measuring and speeding up code

Read when: profiling, benchmarking or rewriting code or a test suite for speed.

## Entries

- [profile-before-sharding-or-tuning](../feedback/profile-before-sharding-or-tuning.md) — Profile and find the floor before sharding, tuning or caching; confirm a cProfile gain with wall time
- [prove-a-rewrite-against-origin-main-in-place](../feedback/prove-a-rewrite-against-origin-main-in-place.md) — Prove a rewrite equivalent against origin/main's file, in place, comparing every output or finding
- [cache-pure-parses-by-text-and-hand-out-copies](../feedback/cache-pure-parses-by-text-and-hand-out-copies.md) — Cache a pure parse by its input text, cache refusals too, and hand each caller a deep copy
- [benchmark-by-alternating-runs-and-reading-cpu-time](../feedback/benchmark-by-alternating-runs-and-reading-cpu-time.md) — Benchmark by alternating settings, two runs each, reading CPU beside wall time; never compare a first run to a later one
- [measure-a-detectors-gain-inside-detectors-ci](../feedback/measure-a-detectors-gain-inside-detectors-ci.md) — Measure a detector's speed-up inside detectors-ci, not alone; serial git greps contend with the other detectors
- [run-a-script-in-process-in-call-heavy-tests](../feedback/run-a-script-in-process-in-call-heavy-tests.md) — Run a script in-process in call-heavy tests, swapping cwd, env, argv, stdin and sys.path, with a subprocess parity test
- [keep-measurement-instrumentation-cheap-and-restorable](../feedback/keep-measurement-instrumentation-cheap-and-restorable.md) — Keep measurement instrumentation cheap, and copy a file before instrumenting it so you restore it before commit
- [generate-cpu-load-with-subprocess-on-python-314](../feedback/generate-cpu-load-with-subprocess-on-python-314.md) — Generate CPU load with subprocess.Popen of python -c 'while 1: pass', not multiprocessing, and kill by handle
- [compare-path-prefixes-directly-in-python-314-hot-loops](../feedback/compare-path-prefixes-directly-in-python-314-hot-loops.md) — In Python 3.14 hot loops compare a with_segments prefix instead of PurePath.relative_to or is_relative_to
- [never-put-an-expensive-fallback-in-a-candidate-tuple](../feedback/never-put-an-expensive-fallback-in-a-candidate-tuple.md) — Never build an expensive fallback (resolve()) inside a candidate tuple; a tuple evaluates every element eagerly
- [with-psutil-installed-pytest-xdist-s-n-auto-asks-psutil-cpu](../feedback/with-psutil-installed-pytest-xdist-s-n-auto-asks-psutil-cpu.md) — Size an xdist job with PYTEST_XDIST_AUTO_NUM_WORKERS; -n auto counts physical cores, and judge it by each job's median
- [du-counts-each-inode-once-per-invocation-and-pixi-hardlinks](../feedback/du-counts-each-inode-once-per-invocation-and-pixi-hardlinks.md) — Measure one pixi env's size with du -sm on that env alone; one du over several envs counts shared hardlinks once
- [judge-a-speed-up-against-main-s-files-measured-the-same-day](../feedback/judge-a-speed-up-against-main-s-files-measured-the-same-day.md) — Judge a cut against main's files measured the same day, after reading the code's existing sharing
- [before-minting-or-dispatching-a-cut-that-skips-or-reuses-wor](../feedback/before-minting-or-dispatching-a-cut-that-skips-or-reuses-wor.md) — Compute a cut's ceiling from the work no rule can skip before building it
- [pixi-tasks-set-their-own-pythonpath-in-their-env-tables-so-a](../feedback/pixi-tasks-set-their-own-pythonpath-in-their-env-tables-so-a.md) — Load a measuring pytest plugin into pixi lanes through a .pth file and PYTEST_ADDOPTS, never PYTHONPATH
- [systemd-run-wait-prints-its-summary-as-cpu-time-consumed-2mi](../feedback/systemd-run-wait-prints-its-summary-as-cpu-time-consumed-2mi.md) — Read systemd-run's CPU time with every unit (h, min, s, ms, us)
- [for-a-measurement-whose-verdict-gates-a-story-brief-the-inde](../feedback/for-a-measurement-whose-verdict-gates-a-story-brief-the-inde.md) — Have a measurement's reviewer re-implement its replay from the raw records
- [steward-story-117-55-recorded-717-pre-shell-py-launches-at-7](../feedback/steward-story-117-55-recorded-717-pre-shell-py-launches-at-7.md) — Gate a serial module's saving on a serial measurement; a per-launch cost recorded under xdist overstates it
- [atlas-story-2-5-2026-12-24-had-to-say-what-each-pipeline-fet](../feedback/atlas-story-2-5-2026-12-24-had-to-say-what-each-pipeline-fet.md) — Measure a pipeline's fetches from the logs of runs CI already made, before any live run
- [the-first-design-of-atlas-story-2-5-2026-12-24-recommended-a](../feedback/the-first-design-of-atlas-story-2-5-2026-12-24-recommended-a.md) — Rank a design's options by the seconds each was measured to change, and say what each breaks
