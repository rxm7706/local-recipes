---
sources:
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_verify.py
  - scripts/pre_push_preflight.sh
  - pixi.toml
  - src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/contract.md
  - docs/governance/ci-surfaces.yaml
  - scripts/platform-ci-local.sh
verified: 2026-12-04
---

# How to run and read the pre-push preflight

Use the `pr-preflight` task to run, on your machine, the lanes CI would run for your diff, and use `pyforge steward preflight verify-deferred` to catch up on anything an earlier run left to CI.

## When to use this

- Before you push a branch that touches anything outside `recipes/`.
- A push was refused by the pre-push hook and you want to know why.
- Earlier pushes ran a reduced preflight, or skipped it, and you want everything verified before a landing.
- You need to choose between the fast run and the full one.

## When to skip this

- You only need the detector suite. See [How to run and understand Detectors](run-and-understand-detectors.md).
- A lane is paused in CI and you want to know how preflight treats it. See [How to pause and resume CI surfaces](pause-ci.md) § *Local twins and preflight*.

:::note
**Prerequisites.** Run from the repository root with your changes committed or in the working tree. Run one full preflight at a time per machine: every run's scribe lane uses the one shared Postgres cluster on `127.0.0.1:5433`, so two runs fail each other.
:::

### What a full run needs on your machine

A full-scope run includes three lanes that need something a fresh checkout does not have. Without them the lane is red for a reason that is not your change. `pixi run -e pyforge-guild pyforge steward init` checks all three, and every environment a lane runs in, before you start; see [Onboard a machine](../tutorials/onboard-a-machine.md).

| Lane | Needs | Get it |
| --- | --- | --- |
| `pyforge-scribe-live-test` | The per-user PostgreSQL + pgvector cluster on `127.0.0.1:5433` | `pixi run -e pyforge-scribe-pg scribe-pg-up` (stop it with `scribe-pg-down`, check it with `scribe-pg-status`) |
| `pyforge-atlas-test` (its two dashboard tests) | Playwright's Chromium for the atlas environment | Nothing: the environment carries it (`playwright-chromium-headless-shell`, from the `SelfExplainML` channel; steward Story 131.1, and Story 117.32 kept the headless shell alone, which every headless launch runs) |
| `pyforge-steward-live-test` (`test_adoption_register.py::test_wired_column_agrees_with_live_pipeline_truth_for_every_row`) | Herald's manticore studio at `$PYFORGE_STUDIO_ROOT` (default `~/pyforge-studio`) | Install it once per machine: [Herald's manticore studio](manticore-studio.md) |

The third row holds wherever the environment variable `CI` is unset. The adoption register records `bmad-manticore` as `wired`, the test compares that with what `steward suite pipeline-truth` finds on this machine, and a machine with no studio answers `unwired`. A CI runner sets `CI` and is exempt; a laptop is not.

The suites probe the host for anything else they need. A test that cannot run here (for example one that needs a file name the filesystem refuses) reports a skip whose reason names the missing capability. It never fails for that, and it never skips by platform name.

### What the preflight cannot see: a lock written by a newer pixi

The preflight runs with the pixi installed on your machine. CI runs the version the workspace pins (`requires-pixi` in `pixi.toml` and the `pixi-version` of each workflow; `pixi run -e pyforge-guild pixi-version-check` lists every site). A `pixi.lock` written by a newer pixi can pass every local lane and still fail CI in seconds with "lock file not up-to-date with the workspace".

When you change dependencies, write the lock with the pinned version and prove it the way CI does:

```bash
pixi exec --spec "pixi=<pinned version>" pixi lock
git clone --shared . /tmp/lock-proof && cd /tmp/lock-proof
pixi exec --spec "pixi=<pinned version>" pixi install -e pyforge-guild --locked
```

The second command must exit 0 in the clean clone. A check in your working checkout proves nothing here, because a cached environment hides the mismatch.

## How the pieces fit

| Piece | What it is |
| --- | --- |
| `pr-preflight` | A pixi task in `pyforge-guild`. It selects the lanes CI would run for the diff, runs them, and journals each lane. |
| The pre-push hook | `scripts/pre_push_preflight.sh`, wired in `.pre-commit-config.yaml`. It runs `pr-preflight` before a push leaves the machine and refuses the push when it is red. |
| `steward preflight verify-deferred` | The catch-up. It lists what earlier runs deferred or skipped, then runs the full preflight on `HEAD`. |

## Steps

### 1. Choose the scope

A run has one of two scopes, chosen by the variable `PYFORGE_PREFLIGHT_SCOPE`:

| Scope | What runs |
| --- | --- |
| `full` | Every lane CI selects for the diff, and `preflight-prove-rows`, which proves every fixed deferred-work row the branch resolves, hunk by hunk, in the station environments the run installs first (steward Story 157.2). It has no CI counterpart, so the full scope always runs it, and the `pyforge/preflight-full` receipt requires it green. This is the merge bar. |
| `touched` | Only the lanes the diff changes, five fast detectors in place of `detectors-ci`, and lint and types when Python under `src/` changed. Every other lane is journaled as deferred: CI arbitrates it. |

When the variable is unset, the feature flag `pyforge.steward.preflight_ci_arbitrates` decides: on means `touched`. The flag is on in the `dev` environment, so a bare run on a laptop is a `touched` run.

### 2. Run it

```bash
PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
pixi run -e pyforge-guild pr-preflight                       # follows the flag
```

The run prints its scope, what chose it, and one line for each deferred lane. Options go after `--`:

| Option | Effect |
| --- | --- |
| `--jobs JOBS` | The most lanes to run at once (default: the logical CPU count). |
| `--keep-going` | Run every selected lane even when one fails. |
| `--ignore-ci-pauses` | Run lanes that are paused in CI anyway. |

A run on a commit that is already green runs nothing. When the checkout is clean (no changed tracked file, no untracked file that is not ignored), the run looks in its journal for a green run of the same state that ended no more than half an hour ago. The state is the commit and its tree, `origin/main`, the local day, the `PYFORGE_`, `HERALD_` and `CI` variables, `PYTEST_ADDOPTS`, and whether a GitHub token is set. If that run passed every lane this run selects, the run prints the earlier run's id, journals a `reuse` record and exits `0`. A green full run covers a `touched` run of the same commit, because `detectors-ci` runs each of the five detectors a `touched` run keeps. The pre-push hook gets the same answer, so a push straight after a green run does not run the lanes a second time.

Anything else runs the lanes again: a dirty tree, a new or reworded commit, a moved `origin/main`, another day, a lane the earlier run did not pass, or a later run of the same state that was red. The half hour is there because some lanes read more than the tree: loop homes under your home directory, refs, what GitHub answers. Within it, that state is taken as it was when the lanes ran. To run the lanes again on a green commit:

```bash
PYFORGE_PREFLIGHT_REUSE=0 PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
```

A full run on a clean tree also reuses single lanes. When the whole tree differs but an earlier full run of a commit your `HEAD` descends from was green on a clean tree, on the same local day, against the same `origin/main` commit, with the same gate variables and the same `pixi.lock`, the run asks CI's own rules which lanes they select for the change since that commit. A lane they leave out, and that passed in that run, is not run again: the journal gives it status `reused` and `reused_from`, the earlier run's id, and the run prints how many lanes it reused. These always run: `preflight-prove-rows`, every lane a later run left red or unfinished, a lane CI's rules select for the change since, and the lanes whose tests read past the tree (git refs and history, your home directory outside the checkout, the network; `src/shared/packages/pyforge-steward/tests/meta/test_preflight_lanes_reading_past_the_tree.py` derives them). A lane that was itself `reused` is never a source: reuse does not chain. A run that cannot read the change since reuses nothing, and neither does `PYFORGE_PREFLIGHT_REUSE=0`.

### 3. Read the verdict

| Exit | Meaning |
| --- | --- |
| `0` | Every selected lane passed. |
| `1` | A lane failed. |
| `2` | The lane graph or the scope could not be read. |
| `130` | Interrupted; running lanes are stopped. |

Read the exit code directly (`echo $?`), or write the output to a file and read it back. Never read it through a pipe such as `| tail`: a pipe reports the last command's status and turns a red run green.

A green `touched` run is not the merge bar. Its deferred lanes have not run anywhere yet.

### 4. Let the hook run it on push

The hook runs `pixi run --frozen -e pyforge-guild pr-preflight` on every push and refuses a red one. It skips, and journals the skip, for a branch delete, a `dispatch/*` branch, and a push proved to carry only `preserve/` or `archive/` tags.

### 5. Skip it only on purpose

```bash
PYFORGE_PREFLIGHT_SKIP=1 PYFORGE_PREFLIGHT_SKIP_REASON="<why>" git push
```

This is the one opt-out. It writes the time, the pushed refs and commits, and your reason to `.steward/preflight-skips.log`, then lets the push through. Give a reason; without one the journal reads "no reason given".

### 6. Catch up on what was deferred

```bash
pixi run -e pyforge-guild pyforge steward preflight verify-deferred
pixi run -e pyforge-guild pyforge steward preflight verify-deferred --since 2026-11-01
```

The duty lists every journaled run that left lanes to CI and every push that skipped the preflight, then runs the full preflight on `HEAD`. `--since YYYY-MM-DD` limits the list to that UTC date and later; the default is everything journaled.

| Exit | Meaning |
| --- | --- |
| `0` | The full preflight is green. |
| `1` | It is red. |
| `2` | A bad `--since` value. |
| `3` | It could not run: no `pixi` on `PATH`, or the preflight's own configuration error. |
| `130` | Interrupted. |

Run this before a landing when any push since the last full run used the `touched` scope or the skip.

## What you get

| File | Content |
| --- | --- |
| `.steward/preflight-runs.jsonl` | One JSON line per lane and run: wall time, exit code, the workers an xdist lane ran on, the tree the run judged, and the deferred lanes of a `touched` run. A run that reused a green verdict writes one `reuse` line that names the run it reused; a lane it took from an earlier run has status `reused` and a `reused_from` run id. |
| `.steward/preflight-skips.log` | One line per skipped push: time, refs, commits, reason. |

Both are gitignored and local to the checkout.

## Tips

- `pr-preflight` does not cover the container lanes, atlas's browser gate, herald's browser check or scribe's Postgres bring-up. Run those by hand when your diff touches them.
- A lane that `docs/governance/ci-surfaces.yaml` names as a CI job's `local_twin` runs, in a full run, whenever CI's own rules would run that job for your diff. Platform CI's `checks` and `test` jobs name `platform-ci-local-test` (`platform-ci-local --test`), so a full run covers them for a `src/platform`, `pixi.toml`, steward, core or django-* diff, and you need not run the twin by hand beside it.
- Some CI jobs run on the push to `main` after a merge and never on a pull request: the full CFE net, the image builds, the golden-path jobs, `pages.deploy` and the `kedro-viz-publish` jobs. Their registry rows say `trigger: main`, and a steward meta-test holds those marks to the workflows. A twin of such a job is judged as that push: it runs, in a full run and a `touched` run alike, whenever the diff fires the workflow's `on.push` paths. The full net's twin is `test-ci` in `cfe`, so a CFE, `pixi.toml` or `pixi.lock` diff runs the full net locally beside `test-ci-meta`, the pull request's own CFE lane. Each other main-only job's row gives a `local_twin_waived` reason no lane runs it: a container engine it needs, or something it publishes.
- A `touched` run keeps a twin only when the diff touches its CI job's working directory (the job's `defaults.run.working-directory`, `src/platform` for Platform CI), and keeps the `lint-types` legs when the diff touches `src/platform`, which their ruff verbs check. A steward, core or django-* diff leaves the twin to CI there; `verify-deferred` runs it before a landing.
- The twin's own environments (`platform-ci-test`, `platform-dev`: its rows' `local_twin_environments`) install with the others, one at a time, before any lane starts. It starts its own PostgreSQL and Redis on ports 15432 and 16379 under one lock for the whole machine (`/tmp/platform-ci-local.lock`, whatever `TMPDIR` a lane has; `PLATFORM_CI_LOCAL_LOCK` overrides it), so a second run waits for the first. It needs no container engine.
- When a scribe lane is red while another preflight is running, rerun it alone before you treat it as a real failure: `pixi run -e pyforge-scribe pyforge-scribe-live-test`, the half that holds the Postgres tests, after `pixi run -e pyforge-scribe-pg scribe-pg-up`.
- Every lane writes Python bytecode into `__pycache__/` beside its sources, which git ignores, even when the shell that starts the run sets `PYTHONDONTWRITEBYTECODE` (an agent session does). Without it, every test worker compiled every module again on every run.
- Doctor's live half (`pyforge-doctor-live-test`) ends with the five-second speed-budget test, which measures the CPU a `doctor check` run spends and spends more when other lanes share the cores. The run starts that last segment only after every other lane has finished, and starts nothing beside it, so the run's own load never decides the test's verdict. The journal still has one line for the lane, and its `alone_tail` field gives that segment's own time.
- The run starts the longest lanes first and gives an xdist lane workers in proportion to its expected work. It reads each lane's time from the journal; in a worktree with no journal yet it reads `docs/governance/preflight-budgets.toml`, so the first run in a fresh worktree is ordered like the later ones.
- `pixi run -e pyforge-guild preflight-budget` reads the journal and reports lanes whose median time is over 1.5 times their budget in `docs/governance/preflight-budgets.toml`. It is a warning, never the preflight's verdict.
- `steward preflight verify-deferred` was not executed for this page, because it runs the full preflight; its behaviour is taken from `--help`, the module and the station contract.
- CI's own detectors check is advisory, so a green CI tick is not evidence that the full preflight would pass. The local full run is.
