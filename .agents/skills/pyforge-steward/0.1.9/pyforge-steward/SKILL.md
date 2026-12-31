---
name: pyforge-steward
description: >
  Provisioner's station CLI — keys, deploy, provision, budget, sync,
  workspace, upgrade, suite, and machine bootstrap. Use when running
  steward duties, pyforge steward grammar, or working in
  src/shared/packages/pyforge-steward/. Do not import pyforge.steward
  internals; the CLI is the public contract. Do not use for conda-forge
  recipe authoring (conda-forge-expert). Do not use to author station
  personas; the persona (bmad-agent-steward) consults this skill.
---

# pyforge-steward

## Overview

Compiles `src/shared/packages/pyforge-steward/` (PyPI `pyforge-steward` 0.1.0) as an
agentskills.io content skill for the **steward** station. Source: local path
`src/shared/packages/pyforge-steward` @ commit `4f7bfb3fab` (`source_ref: local`).
Forge tier: **Forge** (SKF `skf-extract-public-api` over ast-grep 0.45.3; T1).
First compiled from `865b95dc951` (Story 33.1); recompiled in place at 0.1.0 on
2026-11-01 (steward Story 29.4) and again on 2026-11-12 (steward Story 29.5, the
fixes the EGM audit of 2026-11-05 accepted: STW-R-F4, STW-R-F7, with STW-R-F5
carried) from the scope widened with `pages_duty.py` and `cutover.py`, the station
contract `contract.md` as a doc source, and the real `steward --help`, the way
Story 29.1 and atlas Stories 33.1 and 33.2 did.
Rebuilt as 0.1.1 on 2026-11-18 with skf-update-skill at Forge tier over ast-grep
0.45.3 (steward Story 126.5): a full re-extraction at `424ce69fc2`.
Updated to 0.1.2 on 2026-11-25 by skf-update-skill at the same tier (steward
Epic 135, spec-pyforge-steward:CAP-183), from the source at `2e2ceaba98`: the
scope gained `bootstrap.py` and `machine.py`, the modules behind `init`,
`shell-init`, `setup`, `initrepo` and `validate-fast`.
Updated to 0.1.3 on 2026-11-28 by skf-update-skill at the same tier (steward
Story 150.1, EGM sample S59), from the source at `1064901bfe`: 21 exports moved in
`cli.py`, `machine.py` and `preflight_verify.py`, none added or removed, and every
citation into those files follows them.
Updated to 0.1.4 on 2026-11-28 by skf-update-skill at the same tier (steward
Story 152.1), from the source at `fc2c3a45a6`: the parser registers 30 duties; six exports
moved in `cli.py`, none added or removed, and every citation into that file follows them.
86 exports documented from 9 modules (`build_parser`, `resolve_duty` and `main`
among them); each is listed in Full API Reference.
The package `__init__.py` exports only `__version__` — other components integrate
via the CLI, never by importing internal modules [SRC:src/pyforge/steward/__init__.py:L10-L22].
Updated to 0.1.5 on 2026-11-30 (after steward Stories 155.2, 155.3 and 156.1 to 156.4) at the same tier,
from the source at `3702fd0459`: exports moved in `cli.py`, `machine.py` and `preflight_verify.py`,
none added to or removed from the extract, and every citation into those files follows them
(re-anchored line by line against the moved source, `skf-update-skill`'s moved-export path).
The `preflight` duty gains the verbs `prove-row` and `receipt post` (new modules `prove_row.py`
and `preflight_receipt.py`, outside the extract), and `steward init` gains the rows
`tmpdir-on-disk`, `hook-python` and `gh-status-write`.
Updated to 0.1.6 on 2026-12-02 (after steward Story 158.6, CAP-183 and CAP-165 as amended
2026-11-30) at the same tier, from the source at `c25e842e91` and the tree as it stands:
exports moved in `machine.py`, none added to or removed from the extract, and every citation
into that file follows them (re-anchored line by line against the moved source,
`skf-update-skill`'s moved-export path). `steward init` gains six advisory desktop rows,
`claude-instruction-mode`, `mcp-conda-forge-server`, `cfe-data`, `gh-token`, `loop-homes` and
`tmux`, each read by presence, and a command check killed by a signal is named by the signal,
never by its output.
Updated to 0.1.7 on 2026-12-03 (after steward Epic 159, Stories 159.1 and 159.4, CAP-187 and
CAP-188) at the same tier, from the source at `09a9bc8b6d` and the tree as it stands: exports moved in
`machine.py`, none added to or removed from the extract, and every citation into that file
follows them (re-anchored line by line against the moved source, `skf-update-skill`'s
moved-export path). The recipe factory moved from the `local-recipes` pixi environment to the
slim `cfe` environment, and `local-recipes` stays defined as the operator's personal lab that
nothing tracked calls. `steward init` gains a fourteenth probe kind, `tool-entries`, behind the
advisory desktop row `tool-entry-in-factory-env`: it reads `~/.claude.json` and names, never
prints, each MCP server entry whose command sits under `.pixi/envs/local-recipes`. The row
`mcp-conda-forge-server` now probes the `cfe` environment and `cfe-data`'s remedy runs in it,
and `estate verify` runs `verify-env` in `cfe` when that environment holds the task.
Re-anchored in place at 0.1.7 on 2026-12-12 after steward Story 165.1 (spec-pyforge-steward
CAP-196), from the source at `48bdb52faf` and the tree as it stands: `resolve_duty` and `main`
moved 9 lines up in `cli.py`, none added or removed, and every citation into that file follows
them. `steward upgrade bmad-core` moves BMAD by pinned refs: its pre-flight takes `--target REF`
(a release tag or a full commit, never a branch), `--source NAME` and `--target-tree DIR`, and
`--apply` runs the Skills CLI's add form, or `--restore` or `--update`, on a review branch; the
6.x installer flags are gone, and the usage line and the `upgrade` row follow the parser.
Re-anchored again after steward Story 165.5 (STEWRD-CAP-197): `cli.py` gained two imports, a
line of the `ledger-query` help and a comment line, so every citation into it moved 2 to 4 lines
down; the ledger query reads the ticket tree and counts `built` and `dropped` apart from done.
Updated to 0.1.8 on 2026-12-16 by skf-update-skill at the same tier, after steward Story 165.10 moved
the brief and the contract to the v7 program store, from the source at `83b378d5d8` and the tree as it stands:
four helpers of the `tmpdir-on-disk` row join the extract in `machine.py` (`read_mounts`, `temporary_directory`,
`mount_of` and `on_memory_filesystem`, which tell a temporary directory held in memory, tmpfs or ramfs, from one
on disk), no export moved or was removed, and the contract now cites the v7 ticket tree.
Re-anchored in place at 0.1.8 on 2026-12-24 after the BMAD v7.3.0 Stories of that date, from the source at
`2eb1b04391` and the tree as it stands: 6 exports moved in `cli.py` (3 of them 11 lines down, 3 one line up),
none added or removed, and the citations into `cli.py`, `machine.py` and `preflight_verify.py` follow the source.
On 2026-12-25 `source_commit` moved to `b61859615c`, a change of capability ids in comments and one help text; no export and
no citation moved.
Updated to 0.1.9 on 2026-12-27 by `skf-update-skill` at the same tier, from the source at
`b61859615c`: no export was added, moved or removed. The parser registers 30 duties.
Re-anchored in place at 0.1.9 on 2026-12-28 after steward Story 22.9 (UNIFY-CAP-5), from `5668161ec0`:
every leaf takes `--json` and `--format json`; 14 exports moved in `cli.py`, `ci.py`, `estate.py`,
`interfaces.py` and `preflight_verify.py`, none added or removed, and every citation follows them.
Re-anchored again the same day after the Story 22.9 review fix, from `4f7bfb3fab`: `main` moved in
`cli.py`, no export was added or removed, and the failure paths under `--json` are restated.

## Description

The Provisioner's CLI — credential lifecycle, deployment, provisioning and budget
duties for the factory's platform layer [SRC:pyproject.toml:L8]. README names the
verbs `steward keys / deploy / provision / budget / sync / workspace` and the estate,
CI pauses, Pages and the preflight [SRC:README.md:L5-L6]; the parser registers 30
duties [SRC:src/pyforge/steward/cli.py:L76-L105]. `main()` is the sole owner of the
process exit code (steward's AD-8) [SRC:src/pyforge/steward/cli.py:L1-L7].

**The public contract** is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md`
(spec-pyforge-steward:CAP-179): every verb path and flag, the retired verbs, the MCP
tools and targets, every feature-flag key, environment variable and exit code
[SRC:README.md:L10-L13]. The MCP tool names, exit codes and flag keys in this skill
are rows of that file; where they differ, the contract and the code win.

## Quick Start

Run from the repository root (never a hardcoded absolute path). `pyforge-guild`,
the session default environment, carries steward; on a laptop the SBOM
`pixi install -e pyforge-foundry-full` includes it too. Unified grammar is
`pyforge steward …`; the console script is `steward`
[SRC:pyproject.toml:L53]:

```bash
pixi run -e pyforge-guild steward --version
pixi run -e pyforge-guild pyforge steward init
pixi run -e pyforge-guild steward keys list
pixi run -e pyforge-guild steward provision --list
pixi run -e pyforge-guild steward budget show
pixi run -e pyforge-guild pyforge steward workspace start <slug>
pixi run -e pyforge-guild pyforge steward estate plan --due
pixi run -e pyforge-guild pyforge steward ci status
pixi run -e pyforge-guild pyforge steward preflight verify-deferred --since YYYY-MM-DD
pixi run -e pyforge-guild pyforge steward cutover plan --check
```

**Keys** (`steward keys`) [SRC:src/pyforge/steward/cli.py:L518]:
encrypt/decrypt/rotate/list/audit/revoke/exec — credential lifecycle. `exec`
runs a command with a scoped GitHub Enterprise token in its environment (the
only delivery path), behind the flag `pyforge.steward.ghe_fleet_credentials`
[SRC:src/pyforge/steward/cli.py:L498-L501]. That flag is off in every
environment, so `keys exec` refuses until the operator flips it.

**Provision** (`steward provision --list`) [SRC:src/pyforge/steward/cli.py:L1217]:
list pixi environments; `--list-modules` / `--module` / `--prove-class-path` /
`--plugin` / `--skill` / `--env` / `--runner` / `--json` / `--verify` are
flags on the duty, not nested verbs.

**Budget** (`steward budget set|show|check`) [SRC:src/pyforge/steward/cli.py:L1291]:
machine-readable ceiling; `check` exits 3 (`EXIT_BUDGET_NOT_CONFIGURED`) when no
metered spend source is configured, the only answer v1 gives
[SRC:src/pyforge/steward/cli.py:L34-L40].

**Estate** (`steward estate plan|refresh|reconcile|verify|realize|status`)
[SRC:src/pyforge/steward/cli.py:L1581]:
policy-driven estate pin refresh [SRC:src/pyforge/steward/estate.py:L1-L6]. `plan` is the dry run: with `--due` it exits 1
when the last journal is older than 30 days or absent (overdue) and 0 within
cadence, and it exits 3 when its pixi upgrade dry run fails, on every path and
ahead of `--due` [SRC:src/pyforge/steward/estate.py:L445-L460]; `refresh` runs the
upgrade, restores losses, re-locks and journals (exit 3 on a dirty tree, on `main`,
or when a step refuses); `reconcile` regenerates the derived surfaces
(`environment.yaml` after a `pixi.toml` change) and reconciles spec-surface drift
(exit 1 when a gating check fails); `verify` installs the default tier in a
detached worktree and runs the CI lanes; `realize` re-applies side-effect installs
(agents: `--plan` only); `status` prints the last journal. Behind the flag
`pyforge.steward.estate_refresh`: every estate verb exits 3 while it is off
[SRC:src/pyforge/steward/estate.py:L27-L28].

**CI** (`steward ci status|vars|pause|resume`) [SRC:src/pyforge/steward/cli.py:L1420]
[SRC:src/pyforge/steward/ci.py:L1-L4]: CI pause visibility. `status` (`--json`)
reports the pause state of every CI surface (exit 1 on a partial read, with the
envelope still printed); `vars` reads or refreshes the gitignored ci-vars snapshot;
`pause` / `resume` are dry runs unless `--yes` (exit 1 when `gh variable set` or
`delete` fails). Behind the flag `pyforge.steward.ci_pause_control`: exit 3 while
it is off, or when gh cannot read [SRC:src/pyforge/steward/ci.py:L22]
[SRC:src/pyforge/steward/ci.py:L31-L32].

**Pages** (`steward pages build|deploy|status`) [SRC:src/pyforge/steward/cli.py:L1462]
[SRC:src/pyforge/steward/pages_duty.py:L1-L5]: the one Pages workflow — `build`
writes the fleet board's input and runs `pages-check`, `deploy` runs `pages.yml`,
`status` reads the live root and the last run. Behind the flag
`pyforge.steward.pages_duty`: exit 3 while it is off, refused before any subprocess
[SRC:src/pyforge/steward/pages_duty.py:L42-L43].

**Preflight** (`steward preflight verify-deferred [--since YYYY-MM-DD] [--json]`)
[SRC:src/pyforge/steward/cli.py:L1509] [SRC:src/pyforge/steward/preflight_verify.py:L1-L13]:
the pre-push preflight's catch-up. Lists every run that left lanes to CI
(touched scope) and every push that skipped the preflight, then runs the full
preflight on HEAD: exit 0 green, 1 red, 3 could not run (no `pixi`, or the
preflight's configuration error), 130 interrupted
[SRC:src/pyforge/steward/preflight_verify.py:L33-L34].

**Cutover** (`steward cutover plan|flip`) [SRC:src/pyforge/steward/cli.py:L659-L698]
[SRC:src/pyforge/steward/cutover.py:L1-L9]: `plan` generates (`--regenerate`,
`--append`, behind the kill switch `pyforge.steward.cutover_ledger_write`) or
validates (`--check`, the default: writes nothing, exits 1 on a finding) the
capability ledger `docs/foundry/capability-ledger.yaml`; `flip --to
{local-recipes,foundry}` sets `pyforge.cutover_root` and is refused while a Marshal
loop runs: a run state under the loop home (`BMAD_LOOP_HOME_ROOT`, else
`~/.bmad-loops`) or under the checkout's own `.bmad-loop/runs/` that does not show
its run over, which the refusal names [AST:src/pyforge/steward/cutover.py:L179].
The operator flips the root by hand; an agent runs `plan --check`. The
verb that copied trees into foundry is retired (Story 121.2): the parser has only
`plan` and `flip`, and a retired verb is a usage error (exit 2).

**Init** (`steward init [--profile NAME] [--class CLASS] [--deep] [--list] [--repo PATH] [--json]`)
[SRC:src/pyforge/steward/cli.py:L418-L452] [SRC:src/pyforge/steward/machine.py:L1-L24]:
machine readiness, one verdict per profile. The profiles are `desktop` (the
default), `container`, `pod`, `ocp` and `nkp`, each run with the profiles it
requires; `--profile` is repeatable and takes `all`. The checks are rows of
`docs/governance/machine-readiness.yaml`, and each one that is not ok prints
`remedy (agent|operator): <command>` [SRC:README.md:L24-L33]. `--class`
(repeatable: `software`, `configuration`, `environment`, `usable`) runs only the
checks of that class with every check one of them needs, and a narrowed run is not
the profile's verdict; `--deep` also runs the checks marked deep (ask a cluster,
start one throwaway linux/amd64 container, which pulls one small image), which
otherwise report skipped and never block; `--list` prints the profiles and their
checks and probes nothing; `--repo` names the checkout to judge. Read-only: it
installs nothing and writes nothing, and a probe inside an environment runs
`pixi run --as-is`. Exit 0 when every chosen profile is ready, 1 when one is not
(or is unsupported on this platform), 2 for an unknown profile, 3 when the data
file is missing or invalid [SRC:src/pyforge/steward/machine.py:L51-L54].
`validate-fast` and `initrepo` gate on the desktop profile's software rows (pixi,
git, gh); a container engine belongs to the `container` profile and is never a
prerequisite of desktop work [SRC:src/pyforge/steward/bootstrap.py:L1-L19]. The
`--json` document is `contract.md` § *The `init` report*; the walk-through is
`docs/tutorials/onboard-a-machine.md`.

**Feature flags.** Each flag above is read through `pyforge.core.flags` from
`src/platform/config/flags.json`; its default per environment (dev, staging,
production) is that tree's `defaultVariant` composed with
`src/platform/config/flag-overlays.json`. A duty whose flag is off stays listed in
`--help`, marked `[disabled: flag … is off]`. Each key, its default and its reader
are rows of `contract.md` § *Feature-flag keys*.

<!-- [MANUAL:additional-notes] -->
**Track** (`steward track assemble --run-dir DIR --out PATH [--json]`) (Story 53.3 / hub:CAP-3):
write one tracked `track.json` from a run dir. Field list is marshal-relayed
(`TRACK_FIELDS`); this duty is the Track writer. Not a detector.
<!-- [/MANUAL:additional-notes] -->

<!-- [MANUAL:station-mcp] -->
Station host: steward's MCP face is `POST /stations/steward/mcp` on the platform host. How to start the host, get the
assertion it accepts and send a request: `docs/how-to/reach-a-station-mcp-endpoint.md`.
<!-- [/MANUAL:station-mcp] -->

## Station MCP runner

What `POST /stations/steward/mcp` runs, as the code stands (`contract.md` § *MCP
face*; the closed verb table is django-pyforge's `station_cli.py`, the host code
django-steward's `mcp_asgi.py`; this package ships no MCP server):

| Name | Kind | Runs |
|---|---|---|
| `start_duty` | MCP tool | Takes `target` and `assertion`; starts a supervised run and returns `{"handle": …}` at once. |
| `get_duty` | MCP tool | Takes `handle` and `assertion`; returns the supervisor's record of that run. |
| `run_duty` | supervisor runner, not an MCP tool | The closed table's steward row, behind the kill switch `pyforge.steward.start_tool_cli`. |
| `ci-status` | target | `steward ci status --json` |
| `estate-plan` | target | `steward estate plan --json` |
| `estate-status` | target | `steward estate status --json` |

It runs those three read-only targets and nothing else, in `pyforge-guild`, and
counts exits 0 and 1 as a result. No other duty or verb is reachable through the
face: no `estate refresh`, `ci pause`, `keys`, `deploy`, `pages` or `cutover`. Any
other target is refused before anything runs.

## Common Workflows

**Dispatch:** `main(argv)` [AST:src/pyforge/steward/cli.py:L2129] parses with
`build_parser()` [AST:src/pyforge/steward/cli.py:L350] then
`resolve_duty(ns.duty).run(ns)` [AST:src/pyforge/steward/cli.py:L1968]. A duty
returns `DutyResult` and never calls `sys.exit()` [SRC:src/pyforge/steward/interfaces.py:L7-L9].

**Machine readiness:** `pyforge steward init [--profile NAME]` → `InitDuty`
[AST:src/pyforge/steward/bootstrap.py:L291], which returns `run_init(ns)`
[AST:src/pyforge/steward/machine.py:L1400]. Each check that is not ok names its
remedy and who may run it (`agent` or `operator`).

**List environments:** `steward provision --list [--json]`.

**Credential list:** `steward keys list`.

**Pipeline truth:** `steward suite` (Epic 15).

**Landing worktree:** `pyforge steward workspace start <slug>` / `status` /
`clean` [SRC:src/pyforge/steward/cli.py:L1344] — preferred over a hand-run
`git worktree add`.

**Estate refresh:** `pyforge steward estate plan --due`, then `refresh`, then
`reconcile` → `EstateDuty` [AST:src/pyforge/steward/estate.py:L751].

**CI pause inventory:** `pyforge steward ci status` → `CiDuty`
[AST:src/pyforge/steward/ci.py:L1409].

**Deferred lanes:** `pyforge steward preflight verify-deferred` → `PreflightDuty`
[AST:src/pyforge/steward/preflight_verify.py:L259].

**Pages:** `pyforge steward pages status` → `PagesDuty`
[AST:src/pyforge/steward/pages_duty.py:L526].

**Capability ledger:** `pyforge steward cutover plan --check` → `CutoverDuty`
[AST:src/pyforge/steward/cutover.py:L265].

## Key API Summary

| Function | Purpose | Key params |
|---|---|---|
| `main` | Argparse entry (`steward` console script); maps DutyResult to exit codes | `argv` |
| `build_parser` | Builds `prog="steward"` parser and duty subparsers | — |
| `resolve_duty` | Returns the Duty implementation for a registered name | `name` |
| `Duty.run` | Execute a duty; must not raise SystemExit | `ns` |
| `EstateDuty` | `estate` duty: plan / refresh / reconcile / verify / realize / status | `ns.estate_verb` |
| `CiDuty` | `ci` duty: status / vars / pause / resume | `ns.ci_verb` |
| `PreflightDuty` | `preflight verify-deferred`: list deferred lanes, run the full preflight | `--since` |
| `PagesDuty` | `pages` duty: build / deploy / status | `ns.pages_verb` |
| `CutoverDuty` | `cutover` duty: plan / flip | `ns.cutover_verb` |
| `InitDuty` | `init` duty: one readiness verdict per chosen profile | `--profile`, `--class`, `--deep`, `--list`, `--repo` |

## Key Exports

Public SKF extract of `cli.py` (Forge tier, ast-grep): `retrofit_help`,
`retrofit_verb_path`, `require_retrofit_flags`, `build_parser`, `resolve_duty`,
`main` [AST:src/pyforge/steward/cli.py:L302]. Console script:
`steward = pyforge.steward.cli:main` [SRC:pyproject.toml:L53].

Registered duties [SRC:src/pyforge/steward/cli.py:L76-L105], one line each from
`steward --help`:

| Duty | Purpose |
|---|---|
| `keys` | credential lifecycle — encrypt / decrypt / rotate / list / audit / revoke / exec |
| `deploy` | perimeter manifests, the static-export publish, and the NKP bring-up on kind (`deploy nic`, behind `pyforge.steward.nkp_deploy`) |
| `provision` | environment and substrate provisioning (flags, not nested verbs) |
| `budget` | cost budgeting and enforcement (`set` / `show` / `check`) |
| `sync` | GitHub Projects V2 ⇄ Jira Cloud reconciliation |
| `workspace` | story-scoped scratch worktrees — `start` / `ls` / `status` / `clean` |
| `upgrade` | BMAD-METHOD move by pinned refs — pre-flight, deliberate `--apply` (add, `--restore`, `--update`), pin fan-out, prove-landed (`bmad-core` / `pin-fan-out` / `prove-landed` / `verify`) |
| `suite` | bmad-suite channel product — `pipeline-truth`, `advance` |
| `init` | machine readiness — one verdict per profile (`desktop`, `container`, `pod`, `ocp`, `nkp`) from the checks of `docs/governance/machine-readiness.yaml`, each failing check with its remedy and who may run it; read-only (`--profile` / `--class` / `--deep` / `--list` / `--repo`; exits 0 / 1 / 2 / 3) |
| `shell-init` | emit an idempotent PATH/completions/env shell snippet |
| `setup` | machine bootstrap — clone, `pixi install`, pre-commit hooks, this clone's untracked `.mcp.json`; behind `pyforge.steward.machine_baseline` also the machine baseline (Claude Code's attribution off by its documented setting; folder trust is reported, never written); `--dry-run` writes nothing |
| `initrepo` | onboard a pixi checkout — scaffold `pyforge.toml`, materialize env, run `validate-fast` |
| `validate-fast` | fast green gate — prerequisites (the desktop profile's software rows: pixi, git, gh), `environment.yaml` sync, steward CLI smoke |
| `restore` | PostgreSQL restore drill — scratch DB plus manifest count assertions (`--drill --backup-path`) |
| `revoke` | stop one runaway subject — revoke its queued Celery tasks, cancel its live supervisor runs (`--sub`) |
| `track` | assemble one tracked `track.json` per run; not a detector |
| `guards` | Hub Guard library — catalog, spec lacking, source-ground; never a PR verdict |
| `cutover` | the capability ledger's generator and validator (`plan`) and the root-of-record flag (`flip`) |
| `ledger-query` | estate sprint-ledger query and telemetry reporting (`--ready` / `--running`) |
| `catalog` | estate BMAD catalog — check / list / render / pointers / ship / publish |
| `measure` | Build League measure catalog — check / list |
| `load` | extract corridor — idempotent inbound / outbound file loads |
| `passport` | vendor work-passport identity — a fresh UUID per inbound key |
| `glass` | as-of glass — standup / shipped freshness over the inbound corridor |
| `quarantine` | shelf for inbound rows without a passport |
| `session` | one verdict for the session preconditions (pixi env, bmad-method drift, the token-economy kit, gh auth, the Tier-3 feed, scribe); behind `pyforge.steward.machine_baseline` three advisory rows on the machine's own harness settings (`machine-allows`, `machine-guards`, `machine-only-denials`) |
| `estate` | policy-driven estate pin refresh — plan / refresh / reconcile / verify / realize / status |
| `ci` | CI pause visibility — status / vars / pause / resume |
| `pages` | the one Pages workflow — build / deploy / status |
| `preflight` | the pre-push preflight's catch-up — `verify-deferred` |

`guards` is a library (catalog / lacking / source-ground), never a PR verdict.
`steward <duty> --help` names each duty's own verbs and flags; a duty whose
feature flag is off stays listed, marked `[disabled: flag … is off]`.

## Usage

Always invoke `steward` (or `pyforge steward`) from repo root. Do not
`from pyforge.steward import KeysDuty` in other stations. Personas act only
through canopy:FR-13 grammar (one entry point) and the canopy:FR-11 station MCP
endpoint — this content skill is consulted, not a license to import internals
(steward's AD-7, the `Duty` protocol).

Exit codes [SRC:src/pyforge/steward/cli.py:L28-L46] [SRC:README.md:L40-L43], the rows
of `contract.md` § *Exit codes*:

| Code | Meaning |
|---|---|
| `0` | the duty ran and reported ok (also `--help`, `--version`) |
| `1` | a duty ran and reported not ok — the only legitimate 1: `init` with a chosen profile not ready (or unsupported on this platform), `estate plan --due` overdue, `ci status` on a partial read, `cutover plan --check` with a finding, `estate reconcile` with a failed gating check, `ci pause`/`resume --yes` when gh fails |
| `2` | usage: an argparse error, a retired verb, `init --profile` with a profile the data file does not define, a kill switch or other flag-gated verb whose flag is off (`ci`, `pages` and `estate` refuse with `3` instead) |
| `3` | a duty's documented refusal: `init` when `docs/governance/machine-readiness.yaml` is missing or invalid; `budget check` not configured; `ci` with `ci_pause_control` off or gh unable to read; `pages` with `pages_duty` off; `estate` with `estate_refresh` off, a failed `plan` dry run, or a refused `refresh`; `preflight verify-deferred` could not run |
| `70` | internal error — an exception escaped a duty, or a `SystemExit` carried an integer outside this table; a crash is never reported as `1` |
| `130` | interrupted (128 + SIGINT) |

`steward deploy nic` and `steward keys exec` pass their child's own non-zero exit
through.

Every leaf but `keys exec` takes `--json`, and a verb that takes `--json` also takes
`--format json`: the parser gains the twin spelling once it is built
(pyforge-core's `align_json_options`, Story 144.1) [SRC:src/pyforge/steward/cli.py:L494].
`ledger-query --format` and `glass export --format` name other formats, so they
get no twin and take `--json` beside them (`ledger-query --json` is `--format
json`); `contract.md` § *CLI verbs and flags* lists each verb's flags. Under
JSON a verb prints the data its text prints as one object on stdout, and what a
child process prints goes to stderr; a failure is one line on stderr,
`{"tool": "steward", "error": "DutyFailed", "message": …}`, or the verb's own
failure object on that line (`load`, `passport`, `quarantine`, `glass`);
`"FlagOff"` names a kill switch that is off and `"FlagConfigError"` an unreadable
flags tree. A failing verdict, `deploy nic` and `sync reconcile` runs among them,
prints its object on stdout with the failing exit code (steward Story 22.9)
[SRC:src/pyforge/steward/cli.py:L2110-L2192].

## Key Types

**`DutyResult`** [AST:src/pyforge/steward/interfaces.py:L25] — frozen
`ok`, `summary`, `details`. Optional `details["exit_code"]` is a request;
only `main()` acts on it.

**`Duty`** [AST:src/pyforge/steward/interfaces.py:L34] — Protocol with
`name` and `run(ns) -> DutyResult`.

**`NullDuty`** [AST:src/pyforge/steward/interfaces.py:L44] — seam for an
unregistered name; registered duties are real implementations
[SRC:src/pyforge/steward/cli.py:L2129].

## Architecture at a Glance

- **CLI** — sole public contract and sole exit-code owner
  [SRC:src/pyforge/steward/cli.py:L1-L7].
- **Duty** — unit of platform work; returns evidence, never exits
  [SRC:src/pyforge/steward/interfaces.py:L1-L9].
- **Resolve** — lazy imports so `steward --help` does not load keys/sync
  checkout guards [SRC:src/pyforge/steward/cli.py:L498-L498].

## CLI

```text
steward --version
steward keys encrypt --recipient RECIPIENT --output OUTPUT [--json] file
steward keys decrypt --identity IDENTITY --output OUTPUT [--json] file
steward keys rotate --scope SCOPE --new-identity NEW_IDENTITY [--inventory INVENTORY] [--json]
steward keys list [--inventory INVENTORY] [--json]
steward keys audit [--drift] [--path PATH] [--secrets PATH] [--inventory INVENTORY] [--json]
steward keys revoke --scope SCOPE [--inventory INVENTORY] [--json]
steward keys exec --scope {ghe-fleet-read,ghe-fleet-pr-draft} [--approval REF] [--inventory INVENTORY] ...
steward deploy …
steward provision [--list-modules] [--module NAME] [--prove-class-path] [--plugin NAME] [--skill NAME] [--env NAME] [--runner {bmad-loop}] [--list] [--json] [--verify]
steward budget set --cap CAP [--json]
steward budget show [--json]
steward budget check [--json]
steward sync …
steward workspace start [--from BRANCH] [--json] slug
steward workspace ls [--json]
steward workspace status [--json] [slug]
steward workspace clean [--merged-only] [--delete] [--json] [slug]
steward upgrade bmad-core [--target REF] [--source NAME] [--target-tree DIR] [--apply] [--restore] [--update] [--branch NAME] [--skills-cli PATH] [--json] [--repo-root DIR]
steward upgrade pin-fan-out --package {bmad-loop,bmad-method} --from X.Y.Z --to X.Y.Z [--repo-root DIR] [--loops-home DIR] [--json]
steward upgrade prove-landed [--repo-root DIR] [--loops-home DIR] [--no-init] [--json]
steward upgrade verify [--repo-root DIR] [--loops-home DIR] [--no-init] [--json]
steward suite …
steward init [--json] [--profile NAME] [--class {software,configuration,environment,usable}] [--deep] [--list] [--repo PATH]
steward shell-init [--json]
steward setup [--json] [--url URL] [--dest PATH] [--env NAME] [--dry-run]
steward initrepo|validate-fast [--json] [--repo PATH] [--env NAME]
steward restore [--drill] --backup-path PATH [--json]
steward revoke --sub ID [--python BIN] [--json]
steward estate {plan [--json] [--due],refresh [--transitive] [--json],reconcile [--json],verify [--env NAME] [--lane NAME] [--probe PACKAGE] [--all] [--keep] [--ignore-ci-pauses] [--budget-minutes N] [--json],realize [--plan] [--yes] [--all] [--journal PATH] [--json],status [--json] [--all]}
steward ci {status [--json],vars [--refresh] [--json],pause --reason REASON --review-by YYYY-MM-DD [--yes] [--i-am-removing-a-merge-gate] [--json] <target>,resume [--yes] [--json] <target>}
steward preflight verify-deferred [--since YYYY-MM-DD] [--json]
steward pages build [--json] [--dry-run] [--stamp] [--site-url URL]
steward pages deploy [--dry-run] [--wait] [--json]
steward pages status [--json] [--site-url URL]
steward cutover {plan [--regenerate|--append|--check] [--ledger PATH] [--json],flip --to {local-recipes,foundry} [--flags PATH] [--json]}
steward guards|ledger-query|catalog|measure|load|passport|glass|quarantine|session …
```

<!-- [MANUAL:api-notes] -->
steward track assemble --run-dir DIR --out PATH [--json]
<!-- [/MANUAL:api-notes] -->

> See [Full API Reference](references/full-api-reference.md)
