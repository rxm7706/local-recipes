---
name: pyforge-marshal
description: "Deterministic BMAD-loop supervisor via the marshal CLI: factory dispatch (one story), factory loop (parked: it refuses while the loop homes are parked), factory challenge (an EGM chain review), the context layer (advisory, retrieve), fleet status, loop homes, detector check and Genesis seed. Use when running marshal factory / context / status / homes / check / seed, or working in src/shared/packages/pyforge-marshal/; for the gate, land and watch verbs read the station contract, _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md. Do not import pyforge.marshal internals; the CLI is the public contract. Do not use for conda-forge recipe authoring (conda-forge-expert) or to author station personas; the persona (bmad-agent-marshal) consults this skill."
---

# pyforge-marshal

## Overview

Compiles `src/shared/packages/pyforge-marshal/` (PyPI `pyforge-marshal` 0.1.0) as an
agentskills.io content skill for the **marshal** station. Source: local path
`src/shared/packages/pyforge-marshal` @ commit `07080201fa` (`source_ref: local`; marshal
Story 142.5 changed the land gate after it, and its citation in the reference follows that change).
Forge tier: **Forge** (SKF `skf-extract-public-api` over ast-grep 0.45.3; 167 exports, all T1).
First compiled from `865b95dc951` (Story 29.1); recompiled in place at 0.1.0 on
2026-11-01 (steward Story 29.4) from the widened scope (`cli/loop_run.py`,
`cli/dispatch.py`, `cli/context.py`, `cli/challenge.py`), and again on 2026-11-12
(steward Story 29.5, the fixes the EGM audit of 2026-11-05 accepted: MAR-R-F1,
MAR-R-F2, MAR-R-F20, MAR-R-F47, MAR-R-F49) from the scope widened with
`mcp/tools.py`, `mcp/server.py`, `seed/errors.py` and `core/verdict.py`, the station
contract `contract.md` as a doc source, and the real `marshal --help`, the way
Story 29.1 and atlas Stories 33.1 and 33.2 did.
Rebuilt as 0.1.1 on 2026-11-18 (steward Story 126.5) with `skf-update-skill` at Forge
tier over ast-grep 0.45.3, a full re-extraction at `424ce69fc2`.
Updated to 0.1.2 on 2026-11-25 (steward Story 136.10) by `skf-update-skill` at the same
tier, from the source at `5f22584869`: no export changed; `main` now returns usage for a
flag tree that cannot be composed and the error code for any other exception (marshal
Story 121.1), and the citations into `cli/main.py` follow its lines.
Updated to 0.1.3 on 2026-11-28 (marshal Story 131.1, EGM sample S59) by `skf-update-skill`
at the same tier, from the source at `c41c199d2b`: 12 exports moved in `cli/main.py`,
`core/verdict.py` and `seed/errors.py`, none added or removed, and every citation into
those files follows them; each verb that takes `--json` takes `--format json` too, and
the reverse.
The extract documents 167 exports (145 functions, 22 classes) in 13 modules; `main` is the console script
(`marshal = pyforge.marshal.cli.main:main`) [AST:src/pyforge/marshal/cli/main.py:L363]
[SRC:pyproject.toml:L55]. The package `__init__.py` is empty — other
components integrate via the CLI, never by importing internal modules
[SRC:src/pyforge/marshal/__init__.py].
Updated to 0.1.4 on 2026-11-30 (marshal Story 135.1, spec-pyforge-marshal CAP-306) at the same
tier, from the source at `3702fd0459`: exports moved in `cli/dispatch.py` and `core/verdict.py`,
none added or removed, and every citation into those files follows them (re-anchored line by
line against the moved source); the harness walk skips a dispatch profile with no
`hook_live_verified` record (`MRS-DISP-068`), before its binary check.
Re-anchored in place at 0.1.4 on 2026-12-17 after the change that made `marshal check` read an
advisory detector as a note (`MRS-CHECK-006`), from the source at `a0db20d803` and the tree as it
stands: 6 exports moved in `cli/check.py` (by 6 lines) and `core/verdict.py` (by 4), none added or
removed, and every citation into those files follows them; `marshal check` reports an advisory
detector as an INFO note that names its count, and that note exits 0, as a WARN does.
Updated to 0.1.5 on 2026-12-17 (marshal Story 139.20, spec-pyforge-marshal MARSHL-CAP-157,
MARSHL-CAP-159, MARSHL-CAP-229, MARSHL-CAP-307, MARSHL-CAP-309 and MARSHL-CAP-312, after
Stories 139.1 to 139.19, 139.21 and 139.22) by `skf-update-skill` at the same tier, from the
source at `ea2538589c`: the extract is read again over the whole scope, 19 exports added, 7
modified, 41 moved and none removed from the provenance map (`append_memlog` and
`epic_drift_paths`, which marshal Story 139.12 took out of the source and which 0.1.4's
`metadata.json` `exports[]` still listed with no provenance entry, are dropped from it). The skill now describes marshal as the BMAD v7 move left
it: the station's stories come from its initiative in the ticket tree, the loop homes are
parked (`factory loop`, `attach` and `resume` refuse with `MRS-LOOP-019`), and the contract
and the glossary sit in the initiative's ticket tree.
Corrected in place at 0.1.5 on 2026-12-22 (marshal Story 141.1, MARSHL-CAP-313): a dispatch launches
`bmad-agent-dev` in auto mode, the skill BMAD v7.3.0 builds with; no export or cited line moved.
Corrected in place at 0.1.5 on 2026-12-24 (marshal Story 142.3, MARSHL-CAP-313), from the source at
`07080201fa`: the park gives both causes and the whole condition that ends it, a session's result is in the
ticket's plan or its result file, each verb of the parser has a row and a paragraph, and four citations of
`pyproject.toml` name the lines they are about. The extract at that source has the same 167 exports at the
same lines. On the same day marshal Story 142.6 corrected where a follow-up is read (a plan a v7.3.0 build
wrote into, too), added which file a launch reads in a reused worktree, and moved each citation, and each
`source_line` of the provenance map, whose line it had moved. The exports are the same 167. Marshal bug
139.31 then corrected where `adapters matrix` and `adapters models --write` write; no cited line moved.
Re-anchored in place at 0.1.5 on 2026-12-28 (steward Story 22.6, UNIFY-CAP-5), from the source at `dee5fe9a25`:
`factory checkpoint`, `factory challenge resolve` and `preserve tag`, `push` and `retire` take `--format text|json`
and `--json`, their default output unchanged; 46 exports moved in `cli/challenge.py` and `cli/loop_run.py`, none
added or removed, and every citation into those files and `cli/checkpoint.py` follows them.

## Description

Deterministic BMAD-loop supervisor: wraps bmad-loop with gates-as-objects,
run supervision, landing, fleet status, and adapter portability
[SRC:pyproject.toml:L8]. Genesis (`marshal seed …`) installs the operating
model; Marshal operates it [SRC:README.md:L10-L13].

**The public contract** is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md`
(spec-pyforge-marshal:MARSHL-CAP-304): every CLI verb path and flag, both MCP surfaces, every
feature-flag key, environment variable, diagnostic code and exit code. The MCP tool
names, exit codes and flag keys in this skill are rows of that file; where they
differ, the contract and the code win. The glossary (`glossary.md`) is its neighbour in the
same folder.

**Where the stories are.** Marshal reads which stories exist, their order and their status from
the station's initiative in the ticket tree (`pyforge.core.ticket_tree`, through
`pyforge.core.planning_store`), never from a sprint feed or a tracked ledger twin. A story is
addressed `<station>:<epic>.<entry>`, where one string carries both its station (the short
form, `marshal`) and its reference in that station's initiative: every initiative holds its own
`1.1`, so a bare reference is ambiguous and is never resolved
[SRC:src/pyforge/marshal/core/identity.py:L420-L439]. Where a verb takes the station as
`--project` or a `<slug>` argument, its story argument is the reference `<epic>.<entry>` (`context retrieve`
takes its two parts as `--epic N --story M`).
One table maps each ticket status to what marshal does with it (`core/ticket_status.py`): a
prerequisite is met only by `done`, and `built`, which the build ends at, is a count of its own
(shown as awaiting landing, added to no `done` figure): work marshal still owes a verification and
a landing [SRC:src/pyforge/marshal/core/ticket_status.py:L102-L118].

## Quick Start

Run from the repository root (never a hardcoded absolute path)
[SRC:README.md:L118]. `pyforge-guild`, the session default environment,
carries marshal; the station's own suite runs in `-e pyforge-marshal`:

```bash
pixi run -e pyforge-guild marshal status
pixi run -e pyforge-guild marshal homes
pixi run -e pyforge-guild marshal check
pixi run -e pyforge-guild marshal seed check --repo-root .
pixi run -e pyforge-guild marshal factory dispatch <station> <story>
pixi run -e pyforge-guild marshal context advisory
```

A verb that takes a project resolves it from `--project`, then `BMAD_ACTIVE_PROJECT`; the
active-project marker a loop home carries is not read
[SRC:src/pyforge/marshal/cli/seed.py:L210-L228].

The marshal verbs, one line each. Each verb's arguments, output, side effects, flags and refusals are in
§ *Full CLI Contracts* ([references/full-cli-contracts.md](references/full-cli-contracts.md)): read the verb's
paragraph there before you run a verb you have not run. `marshal <verb> --help` names each verb's own flags.

| Verb | What it does | Gotcha |
|---|---|---|
| `status [--project SLUG] [--run RUN_ID] [--escalations] [--reconcile-ledger]` | One row per loop home (runtime state, current story, elapsed, budget) from journals, and a `data.tickets` board per station read through the ticket tree [AST:src/pyforge/marshal/cli/status.py:L486] [AST:src/pyforge/marshal/cli/status.py:L1831] | `--run` and `--reconcile-ledger` need `--project` and exclude each other; a `built` ticket shows as awaiting landing, never as `done`; `--reconcile-ledger` compares the tickets that read `done` with git's merged story keys and writes nothing [SRC:src/pyforge/marshal/cli/status.py:L2847-L2936]; each home shows `home_state: parked` |
| `homes` | Lists every discovered `loop/<slug>` worktree and verifies isolation, read-only [AST:src/pyforge/marshal/cli/init.py:L328] | Each home is `home_state: parked` while the loop homes are parked |
| `check [--scope repo\|runtime\|all]` | Routes to `scripts/detectors.py`, the detector registry [AST:src/pyforge/marshal/cli/check.py:L90] | An advisory detector is one INFO note naming its count (`MRS-CHECK-006`), exit `0` |
| `seed check\|init\|adopt\|update\|accept\|kit\|explain\|version` | Genesis scaffold, adopt, conformance check and update of a project from marshal's seed templates; `check` is the read-only report [SRC:src/pyforge/marshal/cli/seed.py:L1355] | `accept` and `kit` are dry runs without `--apply`, and `accept --apply` needs `--reason` and a clean worktree [SRC:src/pyforge/marshal/cli/seed.py:L1381]; the project comes from `--project`, then `BMAD_ACTIVE_PROJECT`, and no active-project marker is read [SRC:src/pyforge/marshal/cli/seed.py:L210-L228] |
| `factory dispatch <slug> <story>` or `--stories K1,K2` | Launches one detached `bmad-agent-dev` session in auto mode on one ticket of the station's initiative, in a fresh worktree from `origin/main` [AST:src/pyforge/marshal/cli/dispatch.py:L272] [AST:src/pyforge/marshal/cli/dispatch.py:L2961] | The run lands what it built: it pushes the branch, opens a pull request and merges it, unless `--hold-landing` keeps a draft; the reference says what else it writes. Refuses before any worktree: `MRS-DISP-005` for a reference `tickets.py find` cannot resolve, `MRS-DISP-070` for a ticket the feed does not list as startable, `MRS-DISP-032` for both or neither of `story` and `--stories`; the session's result is in the ticket's plan where it has one, else in its `story-<slug>-result.md`, and a landing marks that file `done` through the ticket tree, writes no feed, and can push the station's `deferred-work-ledger.md` to `origin/main` in a commit of its own [SRC:src/pyforge/marshal/cli/dispatch.py:L3604-L3640] |
| `factory drain --mode drain_to_zero\|leave_one\|skip_on_blocked` | One story per station from each initiative's ordered backlog, detached, chained once the predecessor's landing marks it `done` [AST:src/pyforge/marshal/cli/dispatch.py:L4579] [AST:src/pyforge/marshal/cli/dispatch.py:L6776] | `--mode` is required and never defaulted; `--plan` launches nothing (exit `4` when a station's next story would not dispatch cleanly, `1` when a plan cannot be computed); a station with no ticket breakdown is reported and no v6 ledger is read [AST:src/pyforge/marshal/cli/dispatch.py:L5556] |
| `factory dispatch-attach`, `dispatch-resume`, `checkpoint` | Follow a live dispatch session log, re-spawn its supervision without blocking, and commit a local-only WIP checkpoint of the latest run's worktree | A supervisor that `dispatch-attach` or `dispatch-resume` starts again lands the story and merges its pull request; `checkpoint` takes the loop home where it finds no dispatch run with a recorded session |
| `factory loop`, `attach`, `resume` | Parked: listed with help that starts `[parked]`, each refuses before any launch with one line on standard error, `MRS-LOOP-019 <reason>`, and exit `2` | Why: the loop homes are parked: the released bmad-loop reads a story feed the ticket tree no longer writes, and its ticket mode is unreleased; it also drives a build skill the estate no longer carries. They un-park after (1) a released bmad-loop whose ticket mode marshal has verified against its harness range and which drives `bmad-agent-dev`, and then (2) one Story that proves `marshal factory loop` in one home. [SRC:src/pyforge/marshal/core/status.py:L426-L455] [AST:src/pyforge/marshal/cli/loop_run.py:L1148]; never describe spin as a launch that works today |
| `factory challenge [--stage mint\|decompose\|readiness\|drift\|rules]` | A fresh-context EGM review of one file of the `--project` station's initiative, or of a slice of it (`--section`, `--dream-section`), or a sweep (`--audit`) [AST:src/pyforge/marshal/cli/challenge.py:L140] [AST:src/pyforge/marshal/cli/challenge.py:L954] | A paid session behind the `pyforge.marshal.egm_*` switches, off by default, and run only when asked; `challenge resolve` writes the report and nothing else, handing each accepted finding to `bmad-agent-po` [AST:src/pyforge/marshal/cli/challenge.py:L1097]; prerequisites, exit codes and report path are in the notes below |
| `context advisory\|retrieve\|refresh\|bundle\|bootstrap\|pack` | The derived-context layer on the ticket tree: `advisory` reports lapsed `[context]` layers, `retrieve --epic N [--story M]` answers for one ticket [AST:src/pyforge/marshal/cli/context.py:L114] [SRC:src/pyforge/marshal/cli/context.py:L172] | `refresh` declares nothing (`none-declared`, exit `0`), `bundle` carries the empty declaration, and a station with no initiative folder is `MRS-CTX-001`; `--project` defaults to `BMAD_ACTIVE_PROJECT`, no marker is read |
| `deploy land-story\|batch-pr\|reconcile-completions` | Merge one story under the full gate, open or update a wave's pull request, mark `done` a ticket landed by a route marshal did not drive [SRC:src/pyforge/marshal/cli/deploy.py:L259] | `land-story` merges the loop branch `loop/<slug>`, with every commit it holds, into the local `main` of the checkout, with no pull request and no push; `reconcile-completions` pushes each mark to `origin/main`; `promote`, `recover-spec` and `refresh-feed` are retired |
| `init`, `preflight`, `refresh`, `teardown`, `retire` | The loop homes: provision one, check it before a launch, fast-forward each from `main` and push its `loop/<slug>` branch, remove one, delete the per-story branches of finished runs | `teardown` deletes the `loop/<slug>` branch, also one whose home is gone, and refuses uncommitted or unmerged work without `--force`; `preflight` starts the declared MCP servers, and `--check` starts none and writes nothing; `retire` is a dry run without `--execute` |
| `gate evaluate`, `land`, `watch` | Run a project's verify commands, merge a loop home's wave, report what moved in one run, a station or the fleet | `land` merges a pull request, pushes the `done` marks to `origin/main` and keeps the loop branch; `gate evaluate --story` also holds the file the build wrote to its proof |
| `config`, `adapters …`, `upstream`, `benchmark …`, `login`, `preserve …` | Print the composed policy; project and check each adapter's skill tree; list the upstream gaps; compare two recorded legs; mint a local-dev bearer; keep unmerged work in tags | `adapters smoke` runs a model session; each `preserve` verb refuses while `pyforge.marshal.preserve_refs` is off, and `preserve push` writes to the remote |

<!-- [MANUAL:additional-notes] -->
<!-- Persona grammar is `pyforge marshal …` (canopy:FR-13), not the `marshal` binary. -->
<!-- Track writer is `steward track assemble` (Story 53.3); marshal supplies field enumeration, not track.json. -->
<!-- Session-close ritual, every harness: `scribe capture` and `marshal context advisory` (AGENTS.md § Team memory), not restated here. -->
**One CLI, two spellings** (EGM audit 2026-11-05 MAR-R-F1, MAR-R-F20, MAR-R-F47). `pyforge marshal …` forwards to the
same `marshal` console script: the verb paths, flags and exit codes are one CLI. The examples in this skill use the
console script; a persona writes the `pyforge marshal …` spelling (canopy:FR-13). The MCP faces below are transports
onto the same verbs, not a third grammar.

**Before `marshal factory challenge`** (MAR-R-F2, MAR-R-F49). Each run is a paid Claude Code session, and `--audit`
runs one per review it sweeps: run it only when asked. A review refuses with exit 2, naming the cause, unless the
switches `pyforge.marshal.egm_challenge` and `pyforge.marshal.egm_policy_block` are on (`--audit` also needs
`pyforge.marshal.egm_audit`, `--stage drift` `pyforge.marshal.egm_retro_drift`; all default off), the `--project`
policy has an enabled `[challenge]` block whose `model` is an `anthropic` entry of marshal's own
`model_cost_catalog`, the plugin `egm@egm` is installed and enabled at the pinned `[challenge].plugin_version`
(default `0.1.0`), and `claude --version` is 2.1.271 or later. The `model` must not be one a station session authors
with (an alias counts as the model it names), and `--stage drift` also refuses a model a `marshal factory loop`
session runs on (EGM sample 2026-11-28 S25). `resolve` starts no session: it needs only
`pyforge.marshal.egm_challenge` and `pyforge.marshal.egm_resolve_bridge`.
Exit 0 means a report was written (a finding never changes the code); 1 is unevaluable (a session failed or timed
out past `[challenge].timeout_s`, or left no valid report; for `--audit`, any review that did not report); 2 is a
refusal. Reports land under Tier 3, `_bmad-output/projects/<slug>/implementation-artifacts/egm/<run>/report.json`.
`resolve` writes the report and nothing else (marshal Story 139.12): each accepted and rejected finding is recorded in
the report, each accepted finding is printed with the hand-off to `bmad-agent-po`, the one route by which a ticket's
requirement lines change, and no memlog line is appended (EGM sample 2026-11-28 S29). The vocabulary is `glossary.md`
§ *Challenger vocabulary* in `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/`; the
switch matrix is spec-pyforge-marshal:CAP-299.
<!-- [/MANUAL:additional-notes] -->

<!-- [MANUAL:station-mcp] -->
Station host: marshal's MCP face is `POST /stations/marshal/mcp` on the platform host. How to start the host, get the
assertion it accepts and send a request: `docs/how-to/reach-a-station-mcp-endpoint.md`.
<!-- [/MANUAL:station-mcp] -->

## Station MCP faces

Marshal has two MCP surfaces, as the code stands (`contract.md` § *MCP tools*).

**`marshal-mcp` (stdio)** — the console script `marshal-mcp`
[SRC:pyproject.toml:L59], `build_server()` [AST:src/pyforge/marshal/mcp/server.py:L30],
registers exactly the tools `TOOL_SPECS` lists [SRC:src/pyforge/marshal/mcp/tools.py:L22-L82].
Each tool but `list_marshal_tools` runs the `marshal` CLI in-process and returns its
JSON report: `list_marshal_tools` (runs no CLI), `marshal_check`, `marshal_homes`,
`marshal_preflight` (`{slug}`), `marshal_preserve_list`, `marshal_preserve_push`,
`marshal_preserve_retire` (`{tag, evidence}`), `marshal_refresh`, `marshal_status`,
`marshal_upstream` and `marshal_watch`. The three preserve tools refuse with the usage
code while `pyforge.marshal.preserve_refs` is off. Nothing else is reachable: no
`factory`, `seed`, `gate`, `land`, `deploy` or `context` verb.

**Station face (`POST /stations/marshal/mcp`)** — django-marshal's `mcp_asgi.py`
on the platform host; every call carries a signed assertion. Its tools: `start_loop`,
`get_loop`, `run_loop` (the supervisor runner `start_loop` hands its work to),
`publish_loop_run`, `heartbeat_loop_run`, `complete_loop_run`,
`list_loop_story_tasks` and `marshal_watch`. Its runner runs one verb and nothing
else: `marshal factory dispatch <slug> <story> --format json` in `pyforge-guild`, at
most once per run, only for a `pyforge:admin` caller and only while
`pyforge.steward.start_loop_dispatch` is on — that flag ships off, so today
`start_loop` refuses every caller before a run row exists. `marshal_watch` returns
`marshal watch --format json`'s report.

## Common Workflows

**Fleet snapshot:** `run_status` [AST:src/pyforge/marshal/cli/status.py:L1974]
via `_build_parser` → `status` handler [SRC:src/pyforge/marshal/cli/main.py:L260-L297].

**Isolation audit:** `run_homes` [AST:src/pyforge/marshal/cli/init.py:L1052]
after `add_homes_subparser` [AST:src/pyforge/marshal/cli/init.py:L328].

**Detector front door:** `run_check` [AST:src/pyforge/marshal/cli/check.py:L201]
with `--scope` mirrored from `scripts/detectors.py`.

**Genesis conformance:** `marshal seed check --repo-root .` then optional
`marshal seed adopt` / `marshal seed update` [SRC:README.md:L49-L61]; an
intended edit to a tool-owned file is recorded with `marshal seed accept`.

**Loop-home kit:** `marshal seed kit --repo-root <home> --apply` (or let
`marshal preflight` do it) -- Story 28.3's per-home token-economy kit.

**One story, measured:** `marshal factory dispatch <station> <story>` →
`run_dispatch` [AST:src/pyforge/marshal/cli/dispatch.py:L2961]; follow it with
`marshal factory dispatch-attach`. Many stories on one station:
`marshal factory dispatch <station> --stories K1,K2,…` or `marshal factory drain --mode …`
[AST:src/pyforge/marshal/cli/dispatch.py:L6776]. A loop-home run (`marshal factory loop <station>` →
`run_loop` [AST:src/pyforge/marshal/cli/loop_run.py:L1607]) is parked and refuses with `MRS-LOOP-019`.

**Session close:** `marshal context advisory` → `run_context_advisory`
[AST:src/pyforge/marshal/cli/context.py:L712].

**Chain review:** `marshal factory challenge --project <station> --stage <stage>
--target <path> [--section SELECTOR] [--dream-section SELECTOR]` → `run_challenge`
[AST:src/pyforge/marshal/cli/challenge.py:L1144], then `marshal factory challenge resolve`.

**Ledger check:** `marshal status --project <station> --reconcile-ledger` → `_reconcile_ledger`
[SRC:src/pyforge/marshal/cli/status.py:L2847].

## Key API Summary

| Function | Purpose | Key params |
|---|---|---|
| `main` | argparse entry (`marshal` console script) | `argv` |
| `run_status` | Fleet-wide runtime status and ticket boards | `--project`, `--run`, `--escalations`, `--reconcile-ledger` |
| `run_homes` | List loop homes + isolation (each `home_state: parked`) | `--format` |
| `run_check` | Detector registry front door | `--scope`, `--project` |
| `run_check` (seed) | Genesis read-only check | `--repo-root`, `--project`, `--strict` |
| `run_kit` (seed) | Provision a loop home's token-economy kit | `--repo-root`, `--project`, `--apply` |
| `run_dispatch` | `factory dispatch`: one detached ticket session | `slug`, `story`, `--stories`, `--harness`, `--hold-landing` |
| `run_fleet_drain` | `factory drain`: one story per station, chained | `--mode`, `--station`, `--stories`, `--plan` |
| `run_loop` | `factory loop`: parked, refuses with `MRS-LOOP-019` | `slug`, `--epic`, `--story`, `--max-count`, `--foreground` |
| `run_challenge` | `factory challenge`: fresh-context EGM review | `--project`, `--stage`, `--target`, `--section`, `--dream-section`, `--epic`, `--audit` |
| `run_resolve` | `factory challenge resolve`: records findings in the report only | `--project`, `--report`, `--accept`, `--reject` |
| `run_context_advisory` | `context advisory`: lapsed `[context]` layers | `--project`, `--format` |
| `run_context_retrieve` | `context retrieve`: scoped context for one ticket | `--project`, `--epic`, `--story` |
| `run_context_refresh` | `context refresh`: reports `none-declared`, exit 0 | `--project`, `--epic` |

## Key Exports

Public SKF extract (Forge tier, ast-grep): 167 exports in 13 modules, listed under
Full API Reference and Full Type Definitions below; `main`
[AST:src/pyforge/marshal/cli/main.py:L363]. Console scripts:
`marshal = pyforge.marshal.cli.main:main` [SRC:pyproject.toml:L55] and
`marshal-mcp = pyforge.marshal.mcp.server:main` [SRC:pyproject.toml:L59].
Handlers used by the CLI tasks come from the same extract
(`run_status`, `run_homes`, `run_check`, `run_dispatch`, `run_fleet_drain`, `run_loop`,
`run_challenge`, `run_resolve`, `run_context_advisory`, `run_context_retrieve`,
`run_context_refresh`).

## Usage

Run `marshal` from the repository root. `pyforge marshal …` and `marshal …` are one
CLI: the examples here use the console script, and a persona uses the `pyforge
marshal …` spelling (canopy:FR-13). Do not `from pyforge.marshal import …` in other
stations. Do not implement bmad-loop → supervisor ingest here. The persona `bmad-agent-marshal`
consults this skill and is not compiled into it; nor is the `marshal-run-watch` skill, which
`marshal watch` ports into a verb.

## Key Types

**`MarshalContext`** [SRC:src/pyforge/marshal/core/context.py:L48-L65] —
resolved once at the front door when `--project` is present (`slug`,
`loop_home`, composed `policy`, optional `story`)
[SRC:src/pyforge/marshal/cli/main.py:L309-L359].

**Exit domain** [AST:src/pyforge/marshal/cli/main.py:L363]
[SRC:src/pyforge/marshal/core/verdict.py:L464-L468] — `main` returns an int in the frozen
`{0, 1, 2, 3, 4, 130}` set (marshal's AD-7), the rows of `contract.md` § *Exit codes*:
`0` ok (`clean`, `warn`; a warning never changes the code) · `1` unevaluable ·
`2` usage (an argparse error, a verb whose switch is off or that is parked; also `scope-violation`) ·
`3` a gate failed · `4` an operation was attempted and failed or was blocked ·
`130` interrupted. Any other value a handler returns is clamped to `2`. A flag tree
that cannot be composed (a bad `PYFORGE_ENVIRONMENT`, say) is usage, `2`, with one
stderr line; any other exception leaves as `4` with one `marshal: internal error: …`
line, never a traceback [SRC:src/pyforge/marshal/cli/main.py:L446-L501].

**Seed exit domain** [SRC:src/pyforge/marshal/seed/errors.py:L201-L207] — a `seed`
verb may also return one code per `SeedError` leaf: `1` `ConformanceFailure` (HARD
findings) · `2` `UsageError` · `3` `PreconditionFailure` (dirty worktree, not a git
repository, hand-edited managed content) · `4` `NeverWriteViolation` · `5`
`StateInvalid` (`.marshal/seed-state.yml` missing, unreadable or off-schema) · `10`
`InternalError`.

## Architecture at a Glance

- **CLI front door** — `main` builds the subparser tree and relays handler
  exit codes [SRC:src/pyforge/marshal/cli/main.py:L260-L297].
- **Status** — runtime state from journals, not a story feed; each station's tickets from the
  ticket tree [SRC:src/pyforge/marshal/cli/status.py:L1-L9].
- **Homes** — structural isolation of loop worktrees, shown as parked
  [AST:src/pyforge/marshal/cli/init.py:L328].
- **Check** — existing detector registry, not a second engine
  [SRC:src/pyforge/marshal/cli/check.py:L1-L10].
- **Factory** — detached launches: `dispatch` (one `bmad-agent-dev` ticket session) and
  `drain` (a chained campaign); `loop` (bmad-loop) is parked
  [SRC:src/pyforge/marshal/cli/dispatch.py:L1-L28].
- **MCP** — `marshal-mcp` wraps the CLI one tool per verb, no craft logic
  [SRC:src/pyforge/marshal/mcp/tools.py:L1-L6].
- **CLI** — sole public contract [SRC:src/pyforge/marshal/cli/main.py:L1-L12].

## CLI

```text
marshal --version
marshal status [--project SLUG] [--run RUN_ID] [--escalations] [--reconcile-ledger] [--format text|json]
marshal homes [--format text|json]
marshal check [--scope repo|runtime|all] [--project SLUG] [--format text|json]
marshal seed check [--repo-root PATH] [--strict] [--project SLUG] [--json] [--quiet]
marshal seed init <PATH> [--slug SLUG] [--agents LIST] [--force] [--dry-run] [--json] [--quiet]
marshal seed adopt [--repo-root PATH] [--apply] [--yes] [--agents LIST] [--skip GLOB] [--force] [--project SLUG] [--dry-run] [--json] [--quiet]
marshal seed update [--repo-root PATH] [--run] [--force] [--include-seeded] [--skip GLOB] [--yes] [--project SLUG] [--dry-run] [--json] [--quiet]
marshal seed accept <ARTIFACT-ID>[#<REGION>] [--repo-root PATH] [--apply] [--reason TEXT] [--dry-run] [--json] [--quiet]
marshal seed kit [--repo-root PATH] [--apply] [--project SLUG] [--dry-run] [--json] [--quiet]
marshal seed explain <ARTIFACT> [--json] [--quiet]
marshal seed version [--repo-root PATH] [--json] [--quiet]
marshal factory dispatch <SLUG> [<STORY>] [--stories K1,K2] [--harness H] [--hold-landing] [--format text|json]
marshal factory drain --mode drain_to_zero|leave_one|skip_on_blocked [--station S] [--stories K1,K2] [--leave-remaining N] [--once] [--max-cycles N] [--tick-seconds N] [--campaign ID] [--harness H] [--max-in-flight N] [--retry-environment-blocks] [--plan [--all-stories] [--check-env]] [--format text|json]
marshal factory dispatch-attach <SLUG>
marshal factory dispatch-resume <SLUG> [--format text|json]
marshal factory checkpoint <SLUG>
marshal factory loop <SLUG> [--epic N] [--story KEY] [--max-count N] [--foreground] [--format text|json]   # parked: MRS-LOOP-019, exit 2
marshal factory attach <SLUG>                                                                                 # parked
marshal factory resume <SLUG> [--format text|json]                                                            # parked
marshal factory challenge [--project P] [--stage mint|decompose|readiness|drift|rules] [--target PATH] [--section SELECTOR] [--dream-section SELECTOR] [--epic N] [--audit [--force]] [--format text|json]
marshal factory challenge resolve [--project P] --report REPORT [--accept ID[:NOTE]] [--reject ID[:REASON]]
marshal deploy land-story <SLUG> <KEY> [--justification TEXT] [--since REF] [--format text|json]
marshal deploy batch-pr <SLUG> [--format text|json]
marshal deploy reconcile-completions [--project SLUG] [--format text|json]
marshal land <SLUG> [--retire-live-branch] [--format text|json]
marshal context advisory [--project SLUG] [--root PATH] [--format text|json]
marshal context retrieve [--project SLUG] --epic N [--story M] [--root PATH] [--format text|json]
marshal context refresh [--project SLUG] --epic N [--root PATH] [--format text|json]
marshal context bundle [--project SLUG] --epic N [--root PATH] [--expect-digest SHA256] [--format text|json]
marshal context bootstrap [--from DIR | --offline] [--tag TAG] [--repo OWNER/NAME] [--root PATH] [--format text|json]
marshal context pack [--out DIR] [--source-commit SHA] [--root PATH] [--format text|json]
marshal config|init|preflight|teardown|gate|retire|watch|adapters|upstream|refresh|login|benchmark|preserve …
```

Bare `marshal` prints usage and exits 0 [SRC:src/pyforge/marshal/cli/main.py:L400-L407].
A verb that takes `--json` also takes `--format {text,json}`, and a verb that takes
`--format text|json` also takes `--json`: the parser gains the twin spelling once it is
built (pyforge-core's `align_json_options`, Story 144.1)
[SRC:src/pyforge/marshal/cli/main.py:L296].
`marshal <verb> --help` names each verb's own flags; a verb whose feature
flag is off stays listed, marked `[disabled: flag … is off]`, and a parked verb is marked `[parked]`.

<!-- [MANUAL:api-notes] -->
<!-- Add custom notes here. This section is preserved during skill updates. -->
<!-- [/MANUAL:api-notes] -->

> See [Full CLI Contracts](references/full-cli-contracts.md)
> See [Full API Reference](references/full-api-reference.md)
## Full Type Definitions

Every public class the extract found, by module, in source order.

### `cli/challenge.py` types

- `class ChallengeRunner(Protocol)` — Runs one session on ``root``'s files; ``target`` is the artifact under review, which the session's Read denies leave readable (Story 113.10). [AST:src/pyforge/marshal/cli/challenge.py:L114]
- `class ChallengeRefused(PyforgeError, Exception)` — A refusal the verb reports with the usage code; never a finding. [AST:src/pyforge/marshal/cli/challenge.py:L124]
- `class RunOutcome` [AST:src/pyforge/marshal/cli/challenge.py:L129]
- `class AuditRun` — One review the sweep makes. [AST:src/pyforge/marshal/cli/challenge.py:L905]
- `class ReadinessResult` — What the dispatch hook journals and reports. [AST:src/pyforge/marshal/cli/challenge.py:L1318]

### `cli/dispatch.py` types

- `class DispatchPreflightConflict` — A dispatch refusal with its registered finding code (Story 22.2/22.5). [AST:src/pyforge/marshal/cli/dispatch.py:L206]
- `class DispatchAttempt` — One ``dispatch_once`` outcome: envelope ``data`` plus its findings. [AST:src/pyforge/marshal/cli/dispatch.py:L216]
- `class FleetCycleReport` — One fleet-drain cycle's per-station results, findings, and data. [AST:src/pyforge/marshal/cli/dispatch.py:L233]
- `class Cap4VerificationResult` — Independent verify outcome for the harness-done land-only path (Story 22.17). [AST:src/pyforge/marshal/cli/dispatch.py:L361]
- `class StructureGraphSeed` — ``_seed_dispatch_structure_graph``'s outcome for ONE dispatch (Story 77.1, CAP-282), the ``structure-graph`` twin of ``harness_profile.WireWrap``. [AST:src/pyforge/marshal/cli/dispatch.py:L883]
- `class DispatchWorktreeResolution` — A provisioned dispatch worktree, or the refusal that stopped it (22.9). [AST:src/pyforge/marshal/cli/dispatch.py:L1739]
- `class CycleSlugs` — The stations one drain cycle walks (Story 65.1: extracted from ``execute_fleet_cycle`` so ``factory drain --plan`` resolves them the same way). [AST:src/pyforge/marshal/cli/dispatch.py:L5203]
- `class FollowupPlan` — What a drain campaign does about the follow-up reviews landed stories recommended (Story 73.2, CAP-281). [AST:src/pyforge/marshal/cli/dispatch.py:L5256]
- `class StationCyclePlan` — One station's queue computation for one drain cycle (Story 65.1). [AST:src/pyforge/marshal/cli/dispatch.py:L5474]
- `class DispatchTicket` — The one ticket a dispatch runs on the ticket tree (marshal Story 139.2, MARSHL-CAP-159). [AST:src/pyforge/marshal/cli/dispatch.py:L5664]

### `seed/errors.py` types

- `class SeedError(PyforgeError, Exception)` — Root of every `seed` exception. [AST:src/pyforge/marshal/seed/errors.py:L76]
- `class ConformanceFailure(SeedError)` — A target repo failed conformance (HARD findings). [AST:src/pyforge/marshal/seed/errors.py:L138]
- `class UsageError(SeedError)` — A caller-supplied argument or flag was invalid. [AST:src/pyforge/marshal/seed/errors.py:L148]
- `class PreconditionFailure(SeedError)` — A required precondition did not hold: a dirty worktree, a target that is not a git repo, or hand-edited managed content. [AST:src/pyforge/marshal/seed/errors.py:L158]
- `class NeverWriteViolation(SeedError)` — A write target matched the never-write set (Tier-0 Dreams, Tier-2 planning artifacts, Tier-3, legacy specs, BMAD installer files; architecture AD-61). [AST:src/pyforge/marshal/seed/errors.py:L169]
- `class StateInvalid(SeedError)` — `.marshal/seed-state.yml` (or other persisted `seed` state) was missing, unreadable, or failed its schema. [AST:src/pyforge/marshal/seed/errors.py:L180]
- `class InternalError(SeedError)` — An unanticipated internal failure -- the catch-all for anything not covered by the five leaves above. [AST:src/pyforge/marshal/seed/errors.py:L190]
