# Parallel performance kit

Measures how long the PyForge local preflight takes on a machine, alone and with up to four running at once, so that machines and code changes can be compared (steward Story 117.59, STEWRD-CAP-175). It is a measurement, not a gate: nothing in CI or the preflight runs it.

Two kinds of difference are kept apart:

- **Hardware:** two machines, the same commits. Compare wall time.
- **Code or process:** one machine, two commits. Compare CPU-seconds first, then wall time.

`compare.py` refuses to compare two folders when both the machine and the commits differ. A power mode counts as another machine.

## What is here

| Path | Content |
| --- | --- |
| `PROMPT.md` | The prompt for an agent that runs the measurement and writes the report |
| `kit/inputs.toml` | The frozen commits: `main` and four pull requests |
| `kit/all.sh` | Runs everything, about 2.5 hours on an 8-core laptop |
| `kit/setup.sh`, `kit/to-main.sh` | Make the four scratch clones, and move them to `main` for the full runs |
| `kit/run.sh` | Runs one experiment |
| `kit/collect.py`, `kit/compare.py` | Write the results, compare two result folders |
| `results/<label>/<date>/` | `machine.json`, `runs.json`, `summary.md`, and where one was written `report.md` with the `prompt.md` it answered |

Results hold lane names, times and exit states. Raw logs stay in `~/.cache/parallel-perf/` on each machine, because they contain home paths.

The "Decisions" in a report are its proposals, not rulings. The operator rules on them, and a ruling is recorded on the Dream of the station it concerns.

## Run it on another Linux machine

1. The machine needs Linux 5.19 or newer and a systemd user session. Install `git`, Python 3.11 or newer and the pixi version the workspace pins. Start scribe's Postgres in a checkout: `pixi run -e pyforge-scribe-pg scribe-pg-up`.
2. Work in this folder of that checkout, or copy the folder to the machine. The four clones took 21 GB on the Framework 16, beside pixi's own package cache.
3. Plug a laptop in, keep it awake and choose the power mode you want to measure. Put the mode in the label, for example `framework16-performance`.
4. Close anything heavy, and start no other preflight, test suite or install until it ends. The kit stops if it finds one.
5. Run it:

   ```bash
   ./kit/all.sh <label>
   ```

6. Add `results/<label>/` to the repository through a pull request. Check it for private data first.
7. Compare:

   ```bash
   python3 kit/compare.py results/framework16-power-saver/2026-12-31 results/<label>/<date>
   ```

Each run may use its equal share of the free memory. When fewer than four runs fit, the kit starts as many as fit and names them `...-only3` or `...-only2`, so that they are never compared with four. A run that dies has no result, and the summary names it.

The scratch clones stay in `~/.cache/parallel-perf/<round>/clone-*`. Delete all four together when you are done, because three of them borrow objects from the first. The runs' temporary files are in `~/.cache/pyforge-preflight-tmp/perf-*`.

## Measure a fix

Edit `kit/inputs.toml`, which is the only file the scripts read: change `round` and `main` to the new commit. Then run `all.sh` on the same machine in the same power mode. The four pull-request heads are old commits and do not contain a later fix, so only the full runs show it. For the `touched` runs, choose four newer pull requests and measure them before and after.

## Limits

- **macOS:** the timed runs need Linux with `systemd`, cgroups and `/proc`. On a Mac, `kit/machine.py` works and `run.sh` stops with a message. A Mac version needs another way to cap memory and sample CPU, and a full preflight there is untested.
- **Switch:** the scripts stop when the flag `pyforge.steward.parallel_perf_kit` is off in the checkout they sit in. `scripts/parallel_perf_switch.py` reads it. A copy of this folder outside a checkout has no such script and runs.
- **Known red lanes:** every full run at the frozen `main` is red in four lanes (`detectors-ci`, `test-ci`, `test-ci-meta`, `pyforge-scribe-live-test`). They come from the uncommitted line that selects every lane and from two problems on `main` at that commit. The times stay comparable, because every run uses `--keep-going`.
- **2026-12-31 results:** taken before this kit existed, with the scripts it grew from. The power mode was read at the end of the day, not during each run. `touched-four-with-fixes` ran patched clones that the kit cannot repeat.
- **Interruptions:** when the machine gets busy partway, the kit stops and writes no results. The raw files stay in `~/.cache/parallel-perf/<round>/runs/`. Start again from the beginning.
- **Warm-up:** the first run in a new clone is slower (161 s against a median of 106 s for PR 89). `all.sh` runs each clone once before it counts; do the same when you call `run.sh` yourself.
- **Not yet proven:** `kit/all.sh` has run end to end only in its test, where stand-ins replace the preflight, pixi and systemd. `setup.sh` and one `touched` run have run for real.
