---
sources:
  - docs/governance/pin-policy.yaml
  - docs/governance/pin-policy.schema.json
  - docs/governance/realization-register.yaml
  - docs/governance/realization-register.schema.json
  - src/shared/packages/pyforge-steward/src/pyforge/steward/estate.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/estate_realize.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/estate_verify.py
  - scripts/pin_policy_check.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/release-cadence.md
verified: 2027-01-01
---

# How to refresh the estate

Library pins and BMAD floors in `pixi.toml` / `pixi.lock` used to move through a six-step hand
sequence (upgrade, update, install, then regenerate derived files and run suites from memory). That
path is retired: one policy file, one steward duty, and six verbs in order.

This guide is the operator and agent entry point. For BMAD core releases after a refresh, continue
with `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/release-cadence.md`
(steps 1–9); step 7 already hands pixi floor bumps to `estate refresh` and `estate realize`.
The duty that applies a BMAD core release is in [How to upgrade BMAD core](upgrade-bmad-core.md).

## When a refresh is due

Run a dry plan at least monthly, or whenever `pixi.toml` pins need to move:

```bash
pixi run -e pyforge-steward pyforge steward estate plan
```

`plan --due` exits non-zero when the last journal under `.steward/estate-refresh/` is older than
30 days or missing — the cadence gate for scheduled refreshes.

```bash
pixi run -e pyforge-steward pyforge steward estate plan --due
```

Use `plan --json` when you need machine-readable moves, the BMAD table, and days since the last
journal. The BMAD table has one row per BMAD package in `pixi.toml`:

- **pinned** — the package's floor in `pixi.toml`.
- **installed** — for `bmad-method`, the applied core version: `[bmod] version` in
  `.agents/skills/bmod-core-tools/bmod.toml`, else the ref `skills-lock.json` holds the
  BMAD-METHOD skills at. BMAD v7 writes no `_bmad/_config/manifest.yaml`, and the table does not
  read one.
- **locked** — the ref `skills-lock.json` holds the package's skills at, for the source
  `docs/governance/bmad-module-set.toml` names for it (`bmad-method` is
  `bmad-code-org/BMAD-METHOD`); `n/a` for a package the module set names no source for; `mixed`
  when its skills are locked at two refs.
- **latest** — upstream's latest release of that source, asked of GitHub and fail-open
  (`unknown` when the ask fails or the module set names no source).

## Pin policy (`docs/governance/pin-policy.yaml`)

Every held package is declared once: `hold` (`never-move` | `cap` | `channel` | `exact` |
`floor-only`), the clause to keep (`cap: "<3"`, `channel: SelfExplainML`, `exact: "4.2.1.*"`, …),
`features` (`*` or a list), `reason`, `authority`, `owner`, and `until` (condition or date that
retires the row). Defaults: `pinning_strategy: latest-up`, `floors_never_lower: true`.

- **Add a hold** — append a row with a real `authority` (Story, CAP, gotcha, or `CUTOVR-CAP-12`) and
  an `until` that says when the row may leave the file.
- **Retire a hold** — delete the row only after its `until` is satisfied; run
  `python scripts/pin_policy_check.py --check` so nothing still depends on the old exclusion.

The canonical upgrade command is **rendered** from the policy: every held package, whatever its
`hold`, becomes an `--exclude` flag, so the upgrade solves with each cap, exact pin and channel
table still in place. Do not maintain a parallel exclude list in comments:

```bash
python scripts/pin_policy_check.py --render-command
```

`pixi.toml` carries one pointer line at the workspace dependency block; `pin-policy-check` (in
`detectors-ci` and `pr-preflight`) reds a stale pointer or an undeclared hold.

## Realization register (`docs/governance/realization-register.yaml`)

Some packages have side effects beyond the pixi environment (BMAD core apply, caveman
hooks, pre-commit, CLIs, services, import-probed platform libraries). Each row declares `class`
(`installer-tree` | `module` | `harness` | `kit` | `hooks` | `pin-sites` | `cli` | `service` |
`import`), optional `realize` argv (with `operator_gate: true` when it rewrites installer-owned
files or writes in a loop home), `probe`, and `test`.

- **Add a row** when a new library must be re-applied or probed after its pin moves; keep
  `realization-register-check` green.
- **Retire a row** when the library no longer needs a post-refresh realize/probe path.

## The six verbs (order)

All commands use `pixi run -e pyforge-steward pyforge steward estate …` from the repo root on a
**feature branch** with a **clean tree** (refresh refuses `main` or dirty metadata).

| Verb | Who | Purpose |
| --- | --- | --- |
| `plan` | agents and operators | Dry-run moves through the policy; `--due` for cadence |
| `refresh` | agents (in a worktree that lands through a PR, never with `--transitive`) and operators | Rendered upgrade, loss detection + restore, re-lock, fan-out, journal |
| `realize` | operator `--yes`; agents **`--plan` only** | Re-apply register rows whose packages moved |
| `reconcile` | agents and operators | Regenerate derived surfaces, run checks, memlog + scoped spec-surface stamps |
| `verify` | **operator** (default); agents only inside a dispatched landing worktree per station policy | Prove the lock in a **detached worktree** |
| `status` | agents and operators | Read the last journal (or `--all`) |

Session hooks deny agents `pixi update` / `pixi add`; **`estate refresh --transitive`** (which runs
`pixi update`) and **`estate realize --yes`** are operator-only for the same reason.

### 1. `plan`

See above. Resolve any `held-by` rows before an operator runs `refresh`. Estate nodejs is on the 26.x LTS line since 2026-12-27;
[the nodejs 26 blocker list](track-upstream-todos.md#the-nodejs-26-blocker-list) records what held it, and its trial checks the lab. `local-recipes` keeps its own Python and nodejs pins until that lab's blockers clear.

### 2. `refresh`

```bash
pixi run -e pyforge-steward pyforge steward estate refresh
```

After upgrade, `pin_policy_check --diff` judges cap loss, flattened channel tables, lowered floors,
and moved never-move packages. A lowered floor means the upgrade raised another package past what the
old floor allows, so `refresh` resets `pixi.toml` and `pixi.lock` to the base, excludes the package it
lowered, and runs the upgrade again (up to four rounds; the journal's `converge` block names each
package it excluded). `pin_policy_restore` then rewrites any declaration still lost;
`pixi lock` re-solves; **`pin_policy_check --fan-out`** compares station `pyproject.toml` /
package pins to the lock. A red fan-out names the **station and file** — fix that pin on that
station's story; the refresh must not land a lock that violates a station range.

Optional operator-only transitive re-solve:

```bash
pixi run -e pyforge-steward pyforge steward estate refresh --transitive
```

Journal path: `.steward/estate-refresh/<date>.json` (suffix `-2`, … if needed). It records moves,
restored losses, fan-out, `realize_due`, and the plan's `bmad-method` row: pinned, installed,
locked and latest.

### 3. `realize`

List due rows (agents stop here):

```bash
pixi run -e pyforge-steward pyforge steward estate realize --plan
```

Without `--plan` or `--yes`, `realize` runs each due row that has no operator gate, probes every due
row, and prints the BMAD row, read from the lock and the module set: the version `pixi.lock` locks
`bmad-method` at in `pyforge-guild`, the module set's ref and commit for BMAD-METHOD, and the ref
`skills-lock.json` holds those skills at. It exits 0 as before.

Operator re-applies side effects:

```bash
pixi run -e pyforge-steward pyforge steward estate realize --yes
```

Use `--all` to walk every register row (operator gates still apply without `--yes`).

The register's `bmad-method` row targets the module set's ref for BMAD-METHOD (its
`{module_set_ref}` placeholder), never the conda version, which names no upstream tag:
`pyforge steward upgrade bmad-core --target <module-set ref> --apply`, then
`pyforge steward upgrade prove-landed`. Its probe reads `[bmod] version` in
`.agents/skills/bmod-core-tools/bmod.toml`; a file that is not UTF-8 or does not parse reads
`missing`, as an absent one does. When the lock already holds the module set's ref for
BMAD-METHOD's skills, `realize --yes` reports the row `unchanged` and runs neither the apply nor
`prove-landed`, since an apply that changes nothing beside the module set is refused. When
`bmad-method` moved, realize also runs the report-only pre-flight at the same ref. A module set that pins no one ref for BMAD-METHOD fails the
row, and the pre-flight records why.

### 4. `reconcile`

Regenerates, in order: `environment.yaml`, library-catalog floors (`llms_full_check --fix-floors`),
BMAD-estate catalog (`scribe catalog bmad-estate --write`). While `pyforge.steward.derived_registries`
is off, it also regenerates the env matrix and the generated docs (`docs-environments`,
`docs-pixi-tasks`). While that flag is on (the default), those pixi-derived pages render on demand
and reconcile skips them. Then optional `bump-pixi-version` / `generate-bmad-suite` when
the journal says those packages moved — then runs gating checks (`llms-full-check`, `bmad-estate-check`,
`pin-policy-check`, `pixi lock --check`, …). With the flag on, `pixi-env-matrix-check` is not among
them. It appends one **spec-surface memlog event** per governing Spec for every
governed path that moved. WHILE `pyforge.doctor.parallel_planning` is on and this branch
names one Story, that line goes to `story-<slug>-bookkeeping.md` named for that Story
under the Spec's initiative (the writing Story is named across initiatives when the
target initiative holds no unique changed Story); a reader of the initiative memlog
merges those files with `.memlog.md`. WHILE the flag is off, or this branch names no
unique Story, the line still appends to the initiative's `.memlog.md`
(the line names the Spec's slug; a governance Spec's line goes to the guild initiative).
It then runs **scoped** `spec_surface_check.py --write-baseline --spec …` (never a bare
global stamp).

The checks and the BMAD-estate catalog run in the `pyforge-guild` env as it is installed
(`pixi run --as-is`), so install that env first. A generator that fails reds the run (exit 1) after
the other generators, the checks and the stamps have run, and the summary names it first; only a
failed `generate-bmad-suite` stops the run early.

```bash
pixi run -e pyforge-steward pyforge steward estate reconcile
```

For hand-edited docs outside `reconcile`, follow [Reconcile spec surface drift](reconcile-spec-surface.md).

### 5. `verify`

Proves the batch in `.steward/estate-verify/worktree` — never the operator's working tree.

**Default tier** (when `--env` is omitted): Guild, core, testing-kit, all eight station envs,
`platform-ci-test`, `pyforge-foundry-full`. **`--all`** installs every `[environments]` entry;
environments excluded for the current platform are recorded as **lock-solved** (journal names
`osx-arm64` / `win-64` explicitly).

CI lanes for a `pixi.toml` / `pixi.lock` change are selected from workflow path filters; paused
lanes honor repo variables (`PAUSE_CONTAINER_BUILDS`, `PAUSE_PLATFORM_CONTAINER_BUILDS`, …) unless
`--ignore-ci-pauses`. **Manual rows** (not run by default): atlas browser gate (`CI=1` atlas tests),
herald browser check, scribe Postgres (`scribe-pg-up` then scribe tests).

```bash
pixi run -e pyforge-steward pyforge steward estate verify
pixi run -e pyforge-steward pyforge steward estate verify --all
pixi run -e pyforge-steward pyforge steward estate verify --env pyforge-guild --lane detectors-ci
```

`--lane` runs that lane plus every lane it depends on, dependencies first. A register probe whose
env this run did not install reads `skipped`, never red (`--all` installs every env). A red row in the
journal carries the last lines the step printed, without pixi's task banners.

One verify runs at a time: a second run started while one holds `.steward/estate-verify/lock` exits 3
and touches no worktree. Every step the verify starts sees `TMPDIR` on disk, by the preflight's rule
(your `TMPDIR` when it is on disk, else `~/.cache/pyforge-preflight-tmp`): with it on a tmpfs `/tmp`,
herald's built-site tests fail with `No cached compile metadata found`.

The `codegraph` probe reads `stale` whenever HEAD moved after its index was built, so committing the
realize journal makes it stale. After that commit, re-sync the kit, then verify:

```bash
pixi run -e pyforge-guild pyforge marshal seed kit --apply
```

The platform register rows (`kubernetes-helm`, `postgresql`, `redis-server`, `silo`) run
`platform-ci-local-test`, the test stage that boots PostgreSQL and Redis, migrates against them and
runs the chart tests. When that task already ran as a lane, the row reuses the lane's verdict. The
image, container and promotion stages need a running container engine; run them by hand with
`pixi run -e pyforge-guild platform-ci-local`.

After a red run the verify keeps its scratch directory, where a step such as `platform-ci-local`
leaves its logs, and prints its path.

Use `--budget-minutes` to cap long `pixi install --frozen` rows; `--keep` leaves the worktree path
in the summary.

### 6. `status`

```bash
pixi run -e pyforge-steward pyforge steward estate status
pixi run -e pyforge-steward pyforge steward estate status --json
```

Shows the latest journal, fan-out verdict, and per-platform verify summaries when present.

## Landing the PR

Any change outside `recipes/` needs the **`maintenance`** label. Merge with a subject Marshal can
read for landing evidence, for example `Merge pyforge-steward/100-6 into main`.

Before push on a branch that touches shared pins:

```bash
pixi run -e pyforge-guild pyforge-station-tests
pixi run -e pyforge-guild pr-preflight
```

A refresh PR typically carries **lock-solved** confirmation for `osx-arm64` and `win-64` plus a
green **`estate verify`** on the operator's platform (`linux-64` here).

## After a dispatched agent run

Agents may run `plan`, `refresh` without `--transitive` (in a worktree that lands through a PR),
`reconcile` and `realize --plan`; they must not run `realize --yes` or `refresh --transitive`
(`AGENTS.md` § Session guardrails), and they run `verify` only inside a dispatched landing worktree. The operator on the landing
branch finishes: any due `realize --yes`, `reconcile`, full `verify`, fan-out greens, then push and
open the PR with the label and memlog/scoped stamps `reconcile` did not cover (for example
docs-only follow-ups).
