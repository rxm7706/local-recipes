---
sources:
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_verify.py
  - scripts/pre_push_preflight.sh
  - src/shared/packages/pyforge-steward/src/pyforge/steward/pre_push_gate.py
  - scripts/preflight_receipt_check.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py
  - pixi.toml
  - src/shared/packages/pyforge-steward/tests/meta/test_adoption_register.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md
  - docs/governance/ci-surfaces.yaml
  - scripts/platform-ci-local.sh
  - scripts/precommit_ruff_fix.py
  - .pre-commit-config.yaml
verified: 2027-01-02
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

The third row holds wherever the environment variable `CI` is unset. The adoption register records the studio's member, Manticore, as `wired`, the test compares that with what `steward suite pipeline-truth` finds on this machine, and a machine with no studio answers `unwired`. A CI runner sets `CI` and is exempt; a laptop is not.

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
| The commit hook | `scripts/precommit_ruff_fix.py`, the `ruff-fix-staged` hook in `.pre-commit-config.yaml` (steward Story 169.1). On every commit it runs `ruff check --fix` and `ruff format` on the staged Python files that `lint-types` lints, each with its own package's configuration, and fixes them in the working tree. It stages nothing (operator ruling (fe), 2026-12-20): a file it changed is named, and the hook fails the commit with "files were modified: add them and commit again", so run `git add` on those files and commit again. Lint ruff cannot fix fails the commit too and names `path:line:col`. If your unstaged edit sits next to a line the hook fixed, `pre-commit` prints "Stashed changes conflicted with hook auto-fixes" and rolls the fix back: your edit is in the working tree as you left it, so `git add` the whole file, or run `pr-preflight --fix`, and commit again. `pre-commit run --files` stashes nothing and the hook stages nothing there either. It finds ruff in the `pyforge-guild` environment, the primary checkout's when you commit from a worktree, and never starts pixi; with no ruff anywhere (a fresh clone before `pixi install -e pyforge-guild`) it exits 2 and refuses a commit that holds Python, and `SKIP=ruff-fix-staged` is pre-commit's own way past it. |
| The pre-push hook | `scripts/pre_push_preflight.sh`, wired in `.pre-commit-config.yaml`. It runs `pr-preflight` before a push leaves the machine and refuses the push when it is red. After a green run it prints two advisory reports, `preflight-budget` and `scribe-promotion-lag`, and ignores their exit codes. |
| `steward preflight verify-deferred` | The catch-up. It lists what earlier runs deferred or skipped, then runs the full preflight on `HEAD`. |

## Steps

### 1. Choose the scope

The merge bar is green required CI checks. The local preflight switch is `PYFORGE_PREFLIGHT=off|touched|full`. A green full run and its `pyforge/preflight-full` receipt are optional local evidence.

A run has one of two scopes, chosen by the variable `PYFORGE_PREFLIGHT_SCOPE`:

| Scope | What runs |
| --- | --- |
| `full` | Every lane CI selects for the diff, the `lint-types` lanes whatever the diff touches, and `preflight-prove-rows`, which proves every fixed deferred-work row the branch resolves by reverting that row's whole fix, in the station environments the run installs first (steward Stories 157.2 and 241.2). Behind `pyforge.steward.gate.prove_rows`: off skips the lane and records the skip, and a green full run still records its receipt. The full scope always runs it, and the `pyforge/preflight-full` receipt requires it green or skipped by its switch. CI's Detectors sweep is the merge enforcement (steward Story 241.3); a green full run and its receipt are optional local evidence. |
| `touched` | Only the lanes the diff changes, five fast detectors in place of `detectors-ci` (`spec-surface-check`, `flag-gate-check`, `story-status-check`, `ledger-regression-check` and `chain-completeness-check`; `ticket-trace` and `spec-lint` also fail a pull request, but neither is among the five, so they run only in `detectors-ci`), and the `lint-types` lanes whatever the diff touches. Every other lane is journaled as deferred: CI arbitrates it. |

`lint-types.yml` reports on every pull request, though its `changes` job can still skip the lint job when no listed path changed; the merge CI tests can touch what your branch tip does not, and ruff and mypy are cheap, so the local run is stricter than CI by design and neither scope skips the `lint-types` lanes (`ruff`, `ruff-format`, both `mypy` lanes, `target-version-check`, `precommit-config-check`) by path (steward Story 169.1). A lane paused in CI stays paused.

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
| `--fix` | Run no lane. Apply the commit hook's ruff fixes to every Python file the branch changes against `origin/main` (committed, staged, unstaged or untracked) and stop. It stages nothing, as the commit hook does, and names each file it changed: review them, `git add` them and commit. |

A run reads its diff against `origin/main` unless `PYFORGE_PREFLIGHT_BASE` names another branch (steward Story 71.15). Set it to the branch your pull request targets when that is not `main`, and the run selects the lanes CI selects for a pull request into that branch: the diff against `refs/remotes/origin/<branch>`, and the workflows' rules read for that branch. The run prints the base it used and journals it as `base`. A value that is not a branch name, or a branch whose `refs/remotes/origin/<branch>` does not exist here (run `git fetch origin <branch>`), refuses the run with exit `2`; it never falls back to `main`.

```bash
PYFORGE_PREFLIGHT_BASE=<branch> PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
```

CI tests your pull request's merge into its base, never the branch tip alone. A full run on a head that does not contain the tip `origin` serves for `main` (`git ls-remote origin refs/heads/main`, then `git merge-base --is-ancestor`), or for another base's branch, warns when it starts, and even when green it posts no receipt and says to merge first: `git fetch origin main && git merge origin/main`, then run it again (steward Story 169.1). The comparison is against `origin` itself, never your local `refs/remotes/origin/main`, which is only as new as your last fetch. Only when `origin` cannot be read (offline, a timeout) does the local ref stand in, and the run says so with a line beginning "origin could not be read": treat that verdict as possibly stale.

A green full run posts its receipt as a commit status on `HEAD`: `pyforge/preflight-full` for a run against `main`, `pyforge/preflight-full:<branch>` for a run against another branch. The receipt is optional evidence (steward Story 241.3): the Detectors job no longer waits for it, and a pull request with green CI and no receipt can merge. `pyforge steward preflight receipt post --sha <sha>` posts a recorded receipt by hand; for a run against another branch, set the same `PYFORGE_PREFLIGHT_BASE` for it.

A run on a commit that is already green runs nothing. When the checkout is clean (no changed tracked file, no untracked file that is not ignored), the run looks in its journal for a green run of the same state that ended no more than half an hour ago. The state is the commit and its tree, the base branch's commit (`origin/main` unless `PYFORGE_PREFLIGHT_BASE` names another), the local day, the `PYFORGE_`, `HERALD_` and `CI` variables, `PYTEST_ADDOPTS`, and whether a GitHub token is set. The seven `PYFORGE_PREFLIGHT_` variables that steer the hook and the runner (`REUSE`, `SCOPE`, `SKIP`, `SKIP_REASON`, `PRESERVE_TAGS_PROOF`, `RUN_ID`, `BASE`) are not part of it: no lane sees the caller's value of them, so a push that differs in them alone reuses the verdict (the base branch's commit is part of the state, so naming `main` reuses a run that left `BASE` unset, and another base does not). If that run passed every lane this run selects, the run prints the earlier run's id, journals a `reuse` record and exits `0`. A green full run covers a `touched` run of the same commit, because `detectors-ci` runs each of the five detectors a `touched` run keeps. The pre-push hook gets the same answer, so a push straight after a green run does not run the lanes a second time.

Anything else runs the lanes again: a dirty tree, a new or reworded commit, a moved base branch, another base, another day, or a lane the earlier run did not pass. A later run of the same unchanged state that was red reruns only the lanes that were not green WHILE `pyforge.steward.lane_cache` is on, and only while that red run is within the same half-hour window as whole-run reuse, measured from the run that actually ran each lane (a chain of partial reruns does not refresh the clock); a red lane is never skipped, and `preflight-prove-rows` is never cached — it always reruns, so its receipt report stays under the run that ran it. Nothing is skipped and the whole selection runs again when no selected green lane remains to skip, or when every selected lane was green and none must rerun — a run that was not green is never treated as a green one. When a selected lane must rerun, the green lanes beside it are skipped, not the whole selection; `preflight-prove-rows`, which is never cached, always reruns, so a selection that holds it skips the green lanes beside it. WHILE `pyforge.steward.lane_cache_producers` is on (it ships off, so the default retry keeps that speed), a rerunning not-green lane also reruns each green *selected* producer it depends on, walking the lane graph's depends-on edges (a producer of a producer that itself reruns reruns too); a producer the run did not select stays out. While that flag is off, a green producer is skipped like any other green lane. WHEN the lane-cache flag is off, when `PYFORGE_PREFLIGHT_REUSE=0` turns reuse (and with it the lane cache) off, or when the tree changed since the red run, every selected lane runs. When the only difference is the environment, the run says which variable: it prints the earlier run's id and each variable that differs, and its journal line carries the same under `reuse_miss`. A variable whose name may hold a secret is journaled as `set` and nothing more, so when only its value differs the line says `a secret-like input may differ` and names it. The half hour is there because some lanes read more than the tree: loop homes under your home directory, refs, what GitHub answers. Within it, that state is taken as it was when the lanes ran. To run the lanes again on a green commit:

```bash
PYFORGE_PREFLIGHT_REUSE=0 PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
```

### 3. Read the verdict

| Exit | Meaning |
| --- | --- |
| `0` | Every selected lane passed. With `--fix`: nothing needed a fix. |
| `1` | A lane failed. With `--fix`: it changed a file, or left lint ruff cannot fix; each is named. |
| `2` | The lane graph, the scope or the base could not be read. With `--fix`: the fixes could not run (no ruff, no base ref). |
| `130` | Interrupted; running lanes are stopped. |

Read the exit code directly (`echo $?`), or write the output to a file and read it back. Never read it through a pipe such as `| tail`: a pipe reports the last command's status and turns a red run green.

A green `touched` run is not merge evidence. Its deferred lanes have not run anywhere yet. CI's Detectors sweep is the merge enforcement.

### 4. Let the hook run it on push

The hook runs `pixi run --frozen -e pyforge-guild pr-preflight` on every push and refuses a red one. Behind `pyforge.steward.gate.pre_push` (steward Story 241.4), `PYFORGE_PREFLIGHT=off|touched|full` chooses the local run: unset runs the `touched` scope, `full` runs the full scope, and `off` lets the push through. `PYFORGE_PREFLIGHT_SKIP=1` is an alias of `off`. Any other value refuses the push and names the three values. Each opt-out is journaled in `.steward/preflight-skips.log`. With the gate off, the hook runs as before: the `full` scope unless `PYFORGE_PREFLIGHT_SCOPE` is set. It skips, and journals the skip, for a branch delete, a `dispatch/*` branch, and a push proved to carry only `preserve/` or `archive/` tags.

The hook neither sets nor drops `PYFORGE_PREFLIGHT_BASE`. A push runs against `main` unless the environment you push from names a base, which `pr-preflight` reads as step 2 says.

Until the BMAD v7 move merged into `main` on 2026-12-18 (`abee5b826d`), the hook had two cases for the move's execution branch, `refs/heads/bmad-v7-execution-2026-12-11` ([the procedure](build-a-story-on-the-bmad-v7-execution-branch.md)). A push of that branch alone ran the `touched` scope. A push of one branch bound for it, by `git config branch.<name>.pyforge-base` or by the base of its open pull request (read with `gh pr list`), exported `PYFORGE_PREFLIGHT_BASE=bmad-v7-execution-2026-12-11` for the run (steward Story 71.15), and a push of `main` or of the execution branch dropped a base the environment carried. `DW-steward-165-9-2` removed both cases.

### 5. Skip it only on purpose

```bash
PYFORGE_PREFLIGHT=off PYFORGE_PREFLIGHT_SKIP_REASON="<why>" git push
PYFORGE_PREFLIGHT_SKIP=1 PYFORGE_PREFLIGHT_SKIP_REASON="<why>" git push
```

`PYFORGE_PREFLIGHT=off` is the opt-out; `PYFORGE_PREFLIGHT_SKIP=1` stays as its alias. Either writes the time, the pushed refs and commits, and your reason to `.steward/preflight-skips.log`, then lets the push through. Give a reason; without one the journal reads "no reason given".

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
| `.steward/preflight-runs.jsonl` | One JSON line per lane and run: wall time, exit code, the workers an xdist lane ran on, the tree the run judged, `env_inputs` (each variable of the environment digest by name and a hash of its value, never the value; a name holding `TOKEN`, `SECRET`, `KEY`, `PASSWORD`, `PASSWD`, `CREDENTIAL`, `PRIVATE` or `AUTH` is just `set`; the digest in `tree` holds such a value only keyed with the salt in `.steward/preflight-digest.salt`, made on first use, mode `0600`, never tracked), and the deferred lanes of a `touched` run. A run that reused a green verdict writes one `reuse` line that names the run it reused. |
| `.steward/preflight-skips.log` | One line per skipped push, including `PYFORGE_PREFLIGHT=off` and its `PYFORGE_PREFLIGHT_SKIP=1` alias: time, refs, commits, reason. |

Both are gitignored and local to the checkout.

## Tips

- `pr-preflight` does not cover the container lanes, atlas's browser gate, herald's browser check or scribe's Postgres bring-up. Run those by hand when your diff touches them.
- A lane that the CI surface registry names as a CI job's `local_twin` runs, in a full run, whenever CI's own rules would run that job for your diff. While `pyforge.steward.derived_registries` is on, that registry is assembled from one file per workflow under `docs/governance/ci-surfaces/`; the assembled `docs/governance/ci-surfaces.yaml` stays tracked for readers. Platform CI's `checks` and `test` jobs name `platform-ci-local-test` (`platform-ci-local --test`), so a full run covers them for a `src/platform`, `pixi.toml`, steward, core or django-* diff, and you need not run the twin by hand beside it.
- Some CI jobs run on the push to `main` after a merge and never on a pull request: the full CFE net, the image builds, the golden-path jobs, `pages.deploy` and the `kedro-viz-publish` jobs. Their registry rows say `trigger: main`, and a steward meta-test holds those marks to the workflows. A twin of such a job is judged as that push: it runs, in a full run and a `touched` run alike, whenever the diff fires the workflow's `on.push` paths. The full net's twin is `test-ci` in `cfe`, so a CFE, `pixi.toml` or `pixi.lock` diff runs the full net locally beside `test-ci-meta`, the pull request's own CFE lane. Each other main-only job's row gives a `local_twin_waived` reason no lane runs it: a container engine it needs, or something it publishes.
- A `touched` run keeps a twin only when the diff touches its CI job's working directory (the job's `defaults.run.working-directory`, `src/platform` for Platform CI). A steward, core or django-* diff leaves the twin to CI there; `verify-deferred` runs it before a landing.
- A lane gets what its CI job installs and sets before it: herald's live-tree half (`pyforge-herald-live-test`) runs after `docs-site-install` in the `site` environment and with `HERALD_DOCS_SITE_REQUIRED=1`, as CI's `herald-live-test` job runs it, so a built-site test whose install is missing fails here as it would in CI instead of skipping. The table is `CI_LANE_SETUP` in `preflight.py`, and a steward meta-test holds it to the workflows.
- A run prints one `WARN` line, with a count and the first few names, when your checkout holds branches or tags `origin` lacks (`git for-each-ref` against `git ls-remote origin`; the branch you have checked out is not counted). A check that reads git history sees them here and never in CI's checkout, so a lane can pass here on history CI does not have. It changes neither what runs nor the exit code.
- The twin's own environments (`platform-ci-test`, `platform-dev`: its rows' `local_twin_environments`) install with the others, one at a time, before any lane starts. It starts its own PostgreSQL and Redis on ports 15432 and 16379 under one lock for the whole machine (`/tmp/platform-ci-local.lock`, whatever `TMPDIR` a lane has; `PLATFORM_CI_LOCAL_LOCK` overrides it), so a second run waits for the first. It needs no container engine.
- When a scribe lane is red while another preflight is running, rerun it alone before you treat it as a real failure: `pixi run -e pyforge-scribe pyforge-scribe-live-test`, the half that holds the Postgres tests, after `pixi run -e pyforge-scribe-pg scribe-pg-up`.
- Every lane writes Python bytecode into `__pycache__/` beside its sources, which git ignores, even when the shell that starts the run sets `PYTHONDONTWRITEBYTECODE` (an agent session does). Without it, every test worker compiled every module again on every run.
- Doctor's live half (`pyforge-doctor-live-test`) ends with the speed-budget test, which measures the CPU a `doctor check` run spends, warns when the median of the five timed runs is over five seconds, fails when that median is over ten seconds, and spends more when other lanes share the cores. The run starts that last segment only after every other lane has finished, and starts nothing beside it, so the run's own load never decides the test's verdict. The journal still has one line for the lane, and its `alone_tail` field gives that segment's own time.
- The run starts the longest lanes first and gives an xdist lane workers in proportion to its expected work. It reads each lane's time from the journal; in a worktree with no journal yet it reads the tracked budgets, so the first run in a fresh worktree is ordered like the later ones. While `pyforge.steward.derived_registries` is on, those budgets live one file per station under `docs/governance/preflight-budgets/`; the assembled `docs/governance/preflight-budgets.toml` stays tracked for readers.
- `pixi run -e pyforge-guild preflight-budget` reads the journal and reports lanes whose median time is over 1.5 times their budget in those same tracked budgets. It is a warning, never the preflight's verdict.
- `pixi run -e pyforge-guild scribe-promotion-lag` lists the private auto-memory notes that `scribe capture --promote` would propose to team memory, with their age in days (the oldest ten; `-- --limit 0` lists every note). It is advisory too: it writes nothing, never changes the push's verdict (the hook ignores its exit code and cuts it off after 60 seconds, `PYFORGE_PROMOTION_LAG_TIMEOUT`), and runs in no CI job.
- `steward preflight verify-deferred` was not executed for this page, because it runs the full preflight; its behaviour is taken from `--help`, the module and the station contract.
- CI's Detectors job fails on a red repo-scope sweep (steward Story 241.3; see [How to run and understand Detectors](run-and-understand-detectors.md)). A green full `pr-preflight` still posts `pyforge/preflight-full` as optional evidence.
