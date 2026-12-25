---
name: pyforge-herald
description: >
  Derives, checks, publishes and exports the decks tracked under
  presentations/ via the herald CLI. Use when running herald deck sync-all,
  qa or publish, or working in src/shared/packages/pyforge-herald/. Do not
  import pyforge.herald internals; the CLI is the public contract. Do not use
  for conda-forge recipe authoring (conda-forge-expert) or Lane 1 CMS
  (steward).
---

# pyforge-herald

## Overview

Compiles `src/shared/packages/pyforge-herald/` (PyPI `pyforge-herald` 0.1.0) as an
agentskills.io content skill for the **herald** station. Source: local path
`src/shared/packages/pyforge-herald`, read as it stands on `edef7ec09d`
(`source_ref: local`). Forge tier: **Forge** (SKF `skf-extract-public-api`
over ast-grep 0.45.3; T1).
First compiled from `865b95dc951` (Story 29.1); recompiled in place at 0.1.0 on
2026-11-12 (steward Story 29.5, the EGM audit of 2026-11-05); rebuilt with
`skf-update-skill` as 0.1.1 (steward Story 126.5), 0.1.2 (steward Story 134.3), 0.1.3
(steward Story 136.10) and 0.1.4 (herald Story 66.1, EGM sample S59).
Updated to 0.1.5 on 2026-11-28 (herald Story 67.3) by `skf-update-skill` at the same
tier: the Claude Design bridge retired (spec-pyforge-herald:CAP-4), and with it 32 of
the 49 exports 0.1.4 documented, the `transport/` package, five deck verbs and exit
codes `3` and `4`; `sync_all.py` joins the scope. Updated in place within the same
change for herald Stories 67.4, 67.5 and 67.7: `deck currency`, `deck hand-merge` and
`deck record-publish` join the deck verbs, `sync-all` derives only where an input hash
moved behind `pyforge.herald.deck_refresh`, and `deck-trio` writes no Design-wrapped head.
Rebuilt as 0.1.6 on 2026-11-28 by `skf-update-skill` at the same tier, from the source at
`7f7282a814`, where herald Stories 67.4, 67.5 and 67.7 landed: 13 exports moved in
`cli.py`, `deck_pipeline.py` and `sync_all.py`, `select_exporter` takes `force`,
`skipped_targets` is new in `deck_pipeline.py`, and every citation is read at its
current line.
Rebuilt as 0.1.7 on 2026-11-28 by `skf-update-skill` at the same tier, from the source at
`7888b4e731`, on the operator's ruling of 2026-11-28 that widened the scope: `currency.py`,
`refresh.py` and `published.py` join it, and their 25 exports (22 functions, 3 classes)
join the extract; no export of the other modules moved.
Rebuilt as 0.1.8 on 2026-11-28 by `skf-update-skill` at the same tier, from the source at
`78c2f24ecb`, the final build of herald Epic 67 after the review rounds (0.1.7 was never
merged, and `skf-update-skill` writes each version into a folder of its own):
`published.py` gains `check_slug`, `check_artifact_name`, `check_version` and
`check_url`, `refresh.py` gains `module_digest`, `html_tools`, `target_tools`,
`bundled_font_inputs` and `marp_inputs`, `tool_versions` takes `modules`, and 29 exports
moved. `record-publish` takes only a plain `https://claude.ai/<path>` url and refuses a
slug, artifact name or version id outside its rule; stamps never write `uncommitted`;
every stamp hashes the bundled fonts and records herald's own modules by content hash.
Rebuilt as 0.1.9 on 2026-11-29 by `skf-update-skill` at the same tier, from the herald
Story 69.1 working tree on `6591bea0c0` (spec-pyforge-herald:CAP-67): `history.py` joins
the scope with its 12 exports (8 functions, 4 classes), `herald deck history` joins the
deck verbs (eleven now), and `main` and `dispatch` moved in `cli.py`; no export of the
other modules moved.
Rebuilt as 0.1.10 on 2026-12-17 by `skf-update-skill` at the same tier, from the source as
it stands on `0502d09f65` (herald Story 74.5, which moved the station contract to the v7
program store): no export was added, moved or removed, and the contract is cited at its v7
ticket-tree path, `initiative-pyforge-herald/contract.md`.
Rebuilt as 0.1.11 on 2026-12-17 by `skf-update-skill` at the same tier, from the source as it stands on
`edef7ec09d` (herald Story 74.7, so that skill-check passes the body): no export was added, moved or removed.
Quick Start keeps the entry points, the grammar and one line per verb with its gotcha; the verb-by-verb contracts
(§ *Full Verb Contracts*), § *Full API Reference* and § *Full Type Definitions* are in `references/`, each linked
from the body, which fits 500 lines and 5000 tokens.
On 2026-12-24 `source_commit` moved to `ca9c1759fc`, the last commit that changed this package's source: this
repository's history was restarted on 2026-12-20, and the commit it named before is not in it. No export and
no citation moved.
On 2026-12-25 it moved to `b61859615c`, a later change of comments and capability ids; again no export and no citation
moved.
73 exports documented (46 functions, 27 classes; all T1): `main` and `dispatch` in
`cli.py`, the rest in `currency.py`, `deck_pipeline.py`, `errors.py`, `history.py`,
`published.py`, `refresh.py` and `sync_all.py`.
The package `__init__.py` exports only `__version__` — other components integrate
via the CLI, never by importing internal modules [SRC:src/pyforge/herald/__init__.py:L1-L9].

## Description

Herald's CLI derives, checks, publishes and exports the decks tracked under
`presentations/` through the `herald deck` subcommands [SRC:pyproject.toml:L8]; it is
also the Herald Moments 2-4 CLI (`progress`, `success`, `notice`) and the `scheduler`
[SRC:src/pyforge/herald/cli.py:L210-L228].

**The repository is the only source of every deck.** Each deck's sources are tracked
under `presentations/<slug>/`, and every derived file derives from them in the
repository (spec-pyforge-herald:CAP-1, CAP-30) [SRC:src/pyforge/herald/deck_pipeline.py:L1-L21].
The Claude Design round trip (the `seed`, `pull`, `status`, `watch` and `push` verbs,
the `claude-design` MCP transport and the bridge state) retired on 2026-11-28 with
spec-pyforge-herald:CAP-4: standalone Claude Design closes on 2026-12-14
[SRC:src/pyforge/herald/cli.py:L6-L10]. Herald has no verb that publishes to
claude.ai; that is the operator's act [SRC:src/pyforge/herald/sync_all.py:L31-L34].

**The public contract** is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md`
(spec-pyforge-herald:CAP-62): every CLI verb with its arguments and the capability it
realizes, the MCP tools, the feature-flag keys, the environment variables, the error
classes and the exit codes. The MCP tool names, exit codes, flag keys and capability
ids in this skill are rows of that file; where they differ, the contract and the code
win. `bridge-protocol.md` in the same initiative folder is only the record of the retired
Design loop.

## Quick Start

Run from the repository root (never a hardcoded absolute path)
[SRC:src/pyforge/herald/cli.py:L268-L364]:

```bash
pixi run -e pyforge-herald herald deck sync-all --dry-run
pixi run -e pyforge-herald herald deck sync-all --slug <slug>
pixi run -e pyforge-herald herald deck qa <slug>
```

Unified grammar for Path B is `pyforge herald …` (same argv after `pyforge`).

The eleven `herald deck` verbs, one line each. Each verb's arguments, output, side effects and exit
codes are in § *Full Verb Contracts* ([references/full-verb-contracts.md](references/full-verb-contracts.md)):
read the verb's paragraph there before you run a verb you have not run.

| Verb | What it does | Gotcha |
|---|---|---|
| `sync-all [--slug SLUG] [--repo-root PATH] [--dry-run]` | Refresh then derive every deck under `presentations/`, or one `--slug` [SRC:src/pyforge/herald/cli.py:L268-L290] | One deck's failure is on its own line and the run still exits `0`; only an unknown `--slug` is exit `1` [SRC:src/pyforge/herald/sync_all.py:L36-L49]. It has no pull, push or publish leg [SRC:src/pyforge/herald/sync_all.py:L31-L34] |
| `qa <slug> [--repo-root PATH]` | Runs the visual-QA gates on a deck on disk, prints one JSON report [SRC:src/pyforge/herald/cli.py:L291-L301] | A gate's findings and errors are in the report, not in the exit code [SRC:src/pyforge/herald/cli.py:L1014-L1026] |
| `currency [--deck SLUG ...] [--root PATH] [--json]` | Judges every deck and herald's docs pages for structural drift [SRC:src/pyforge/herald/cli.py:L341-L364] | A `drifted` verdict is exit `0`: read `verdict` and `findings`; exit `2` is that the check could not run [SRC:src/pyforge/herald/currency.py:L38-L40]; never a pull-request gate |
| `history <slug> [--kind KIND] [--json]`, and `history <slug> --at COMMIT --out DIR` | Lists every commit that changed a deck's tracked outputs, or writes them as they were at one commit [SRC:src/pyforge/herald/cli.py:L365-L395] | Behind `pyforge.herald.deck_history`; `--out` is never `presentations/` or inside it; a git failure is exit `1` |
| `hand-merge <slug> [--fetched DIR] [--json]` | Names each artifact `published.json` records `unchanged`, `edited` or `not-fetched` [SRC:src/pyforge/herald/cli.py:L302-L340] | Behind `pyforge.herald.deck_refresh`; herald never calls claude.ai: publishing a deck as a Claude artifact is the operator's act [SRC:src/pyforge/herald/published.py:L1-L8] |
| `record-publish <slug> --artifact NAME --source PATH --url URL --version ID` | Records a published artifact in `presentations/<slug>/published.json` [SRC:src/pyforge/herald/cli.py:L996-L1011] | `--url` is a plain `https://claude.ai/<path>`: a query, fragment, credentials, port or whitespace is exit `2` and nothing is written [SRC:src/pyforge/herald/published.py:L18-L23] |
| `publish <slug> [--repo-root PATH] [--dry-run]` | Uploads a deck's current exports to object storage [SRC:src/pyforge/herald/cli.py:L233-L249] | Behind `pyforge.herald.deck_publish`; an unknown slug is exit `2`, an unconfigured or unreachable store exit `1` |
| `exports <slug> --json` | Reads a deck's published export records from the store [SRC:src/pyforge/herald/cli.py:L250-L267] | `--json` (or `--format json`) is required today: without it the verb exits `2` [SRC:src/pyforge/herald/cli.py:L901-L926] |
| `pptx-spec`, `pptx-fill`, `pptx-native <slug>` | Parse a `.pptx`/`.potx` template, fill a `content_plan.json` into one, export a deck's Marp source as an editable `.pptx` [SRC:src/pyforge/herald/cli.py:L396-L451] | `pptx-native` is behind `pyforge.herald.deck_export_native` |

A verb whose flag is off (`publish`, `exports`, `pptx-native`, `hand-merge`,
`record-publish`, `history`) stays listed in
`--help`, marked disabled, and exits `2` [SRC:src/pyforge/herald/cli.py:L843-L849]
[SRC:src/pyforge/herald/cli.py:L959-L965] [SRC:src/pyforge/herald/cli.py:L1121-L1127]
[SRC:src/pyforge/herald/cli.py:L1056-L1060].

<!-- [MANUAL:additional-notes] -->
<!-- Add custom notes here. This section is preserved during skill updates. -->
<!-- [/MANUAL:additional-notes] -->

## Station MCP runner

What `POST /stations/herald/mcp` runs, as the code stands (`contract.md` § *MCP
tools*; the host face is django-herald's `mcp_asgi.py`, the runner a row of
django-pyforge's closed verb table; this package ships no MCP server):

| Tool | What it does |
|---|---|
| `start_notice` | Takes a `target` and an `assertion`; returns a handle at once. |
| `get_notice` | Takes a `handle` and an `assertion`; returns that supervised run. |

Behind them the supervisor runs herald's row under the runner key `run_notice` (not
an MCP tool): `herald notice get <target>` in `pyforge-guild`, where the target is
one name. It runs that read and nothing else: no `deck` verb, no `success`,
`progress` or `scheduler`, and no notice write.

## Common Workflows

**Refresh every deck (the refresh run):** first the hand merge -- an operator session
reads each artifact `published.json` records and its comments, saves each artifact's
file into one directory, and `herald deck hand-merge <slug> --fetched <dir>` lists what
changed since the recorded version; re-apply each wanted edit to the repository source
by hand. Then `herald deck sync-all --dry-run` to list the decks, `herald deck
sync-all`; read each deck's line, review the regenerated files under `presentations/`,
and commit them yourself. Publishing is the operator's act; after it, `herald deck
record-publish` records the new version id. A publish the artifact refuses over a newer,
unmerged version stops there: merge that version first, never force over it.

**Recover an older version of a deck's output:** `herald deck history <slug> --kind poster`
to list the commits, then `herald deck history <slug> --at <sha> --out <dir> --kind poster`
with a `<dir>` outside `presentations/`; the file lands there byte for byte, and the
tracked tree is untouched.

**Check currency:** `herald deck currency --json`, and read `verdict` and `findings`; exit
`0` is either verdict, `2` that the check could not run.

**Check one deck:** `herald deck sync-all --slug <slug>`, then `herald deck qa <slug>`
and read the JSON report.

**Publish a deck's exports:** `herald deck publish <slug> --dry-run`, then without
`--dry-run`; read the records back with `herald deck exports <slug> --json`.

**Fill a template:** `herald deck pptx-spec --template <path> -o spec.json`, write a
`content_plan.json` against it, then `herald deck pptx-fill content_plan.json --template <path> -o out.pptx`.

## Key API Summary

| Function | Purpose | Key params |
|---|---|---|
| `main` | Argparse entry (`herald` console script) [AST:src/pyforge/herald/cli.py:L754] | `argv` |
| `dispatch` | Sole `HeraldError` catch point (AD-6) [AST:src/pyforge/herald/cli.py:L1776] | `operation`, `json_output` |
| `sync_all` | Refresh then derive every deck, or one; per-deck failures are reported, not raised [AST:src/pyforge/herald/sync_all.py:L370] | `slug`, `repo_root`, `dry_run`, `facts_refresher`, `deriver` |
| `deck_slugs` | The decks `sync-all` runs over without `--slug` [AST:src/pyforge/herald/sync_all.py:L310] | `repo_root` |
| `select_exporter` | Pick a deck's derive path (`.potx` template fill or `deck-export`) [AST:src/pyforge/herald/deck_pipeline.py:L222] | `slug`, `repo_root` |
| `exit_code_for` | Project a `HeraldError` to its exit code; sole owner of the map [AST:src/pyforge/herald/errors.py:L114] | `error` |
| `run` (`currency.py`) | Run `scripts/deck_currency.py` once; return its `0`/`2` [AST:src/pyforge/herald/currency.py:L77] | `root`, `cwd`, `json_output`, `decks` |
| `stale_steps` | The derive steps of a deck whose targets are not current [AST:src/pyforge/herald/refresh.py:L374] | `repo_root`, `slug` |
| `record_publish` | Record a published artifact in `published.json` [AST:src/pyforge/herald/published.py:L241] | `repo_root`, `slug`, `name`, `source`, `url`, `version` |
| `check_url` | The plain `https://claude.ai/<path>` link `record-publish` writes, or `DeckUsageError` [AST:src/pyforge/herald/published.py:L203] | `url` |
| `changes_since` | The hand merge's list: each artifact's state [AST:src/pyforge/herald/published.py:L276] | `repo_root`, `slug`, `fetched` |
| `deck_history` | Every version git holds of a deck's outputs of one kind, newest first [AST:src/pyforge/herald/history.py:L259] | `repo_root`, `slug`, `kind` |
| `write_at` | Write a deck's outputs as they were at one commit, bytes unchanged, outside `presentations/` [AST:src/pyforge/herald/history.py:L317] | `repo_root`, `slug`, `commit`, `out`, `kind` |

## Key Exports

Public SKF extract (`skf-extract-public-api`, ast-grep): `main` [AST:src/pyforge/herald/cli.py:L754]
and `dispatch` [AST:src/pyforge/herald/cli.py:L1776] in `cli.py`; the other 71 exports are in
§ *Full API Reference* and § *Full Type Definitions*. Console script:
`herald = pyforge.herald.cli:main` [SRC:pyproject.toml:L64-L65].
Top-level commands: `deck`, `progress`, `success`, `notice`, `scheduler`
[SRC:src/pyforge/herald/cli.py:L90].

## Usage

Always invoke `herald` from repo root. Do not `from pyforge.herald import …`
in other stations or under `src/platform/`. Agents acting as the herald
persona must emit canopy:FR-13 `pyforge herald …` or canopy:FR-11
`POST /stations/herald/mcp`. Lane 1 CMS stays steward. `deck sync-all` without
`--dry-run` regenerates tracked files under `presentations/`, `deck record-publish`
writes `presentations/<slug>/published.json`, `deck history --at` writes files into its
`--out` directory (never under `presentations/`), and `deck publish` writes to object
storage: run them when the operator asks.

Exit codes (`contract.md` § *Exit codes*; `exit_code_for` is the one owner of the
projection) [AST:src/pyforge/herald/errors.py:L114] [SRC:src/pyforge/herald/errors.py:L106]:
`0` success, `--help`, `--version` · `1` no command given, or any `HeraldError` the
map does not name (an unknown `deck sync-all --slug` and a git failure under
`deck history` included) · `2` usage
(argparse's own exit: an unknown verb or flag, a missing argument; `DeckUsageError`;
a verb whose flag is off; `deck exports` without `--json` (or `--format json`) or on
an unknown slug; a `deck record-publish` or `deck hand-merge` slug, deck directory,
artifact name, version id or url its checks refuse; a `deck history` unknown slug or
commit, `--out` inside `presentations/`, kind with no output at that commit, or `--at`
without `--out`; `progress --update` without a
station; `deck currency` when
`scripts/deck_currency.py` cannot run, its own `2` passed through). That is the closed set: exit
codes `3` and `4` retired with the Design bridge [SRC:src/pyforge/herald/errors.py:L10-L15].
A `KeyboardInterrupt` returns `130`, outside the closed set
[SRC:src/pyforge/herald/cli.py:L781-L784]. `dispatch` writes one line to stderr (one
JSON object with `--json`) and returns the code [AST:src/pyforge/herald/cli.py:L1776].

## Key Types

**`TOOL_NAME`** [SRC:src/pyforge/herald/cli.py:L88] — `"herald"`.

**`TOP_LEVEL_COMMANDS`** [SRC:src/pyforge/herald/cli.py:L90] —
`deck`, `progress`, `success`, `notice`, `scheduler`.

**`DeckSyncReport`** [AST:src/pyforge/herald/sync_all.py:L99] — one deck's `sync-all`
outcome: `slug`, `dry_run`, `overrode`, `derived`, `exported`, `skipped`, `would_sync`,
`error`, `published`; `labels()` gives `overrode`, `derived`, `exported` and
`skipped: no chrome (...)` (any together), `unchanged` alone, `would-sync` or
`would-sync (facts)` on a dry run,
or `failed`.

**`DECK_REFRESH_FLAG`** [SRC:src/pyforge/herald/refresh.py:L51] --
`"pyforge.herald.deck_refresh"`: on, `sync-all` re-derives only where an input hash
moved, and `hand-merge` and `record-publish` run; off, every step runs on every run.

**`PublishedArtifact`** [AST:src/pyforge/herald/published.py:L68] -- one `published.json`
row: `name`, `source`, `url`, `version`, `sha256`.

**`DECK_HISTORY_FLAG`** [SRC:src/pyforge/herald/history.py:L45] --
`"pyforge.herald.deck_history"`: on, `deck history` lists and writes the versions git holds
of a deck's outputs; off, the verb stays listed in `--help`, marked disabled, and exits `2`
[SRC:src/pyforge/herald/history.py:L54-L55].

**`DeckHistory`** [AST:src/pyforge/herald/history.py:L110] -- `deck history`'s listing:
`slug`, `kind`, `outputs` (`OutputHistory`: `kind`, `path`, `tracked`, `versions`, each a
`Version`: `sha`, `commit`, `date`, `subject`, `path`).

## Architecture at a Glance

- **Deck** — eleven verbs, none of them reaching Claude Design or claude.ai: publish /
  exports / sync-all / qa / hand-merge / record-publish / currency / history /
  pptx-spec / pptx-fill / pptx-native
  [SRC:src/pyforge/herald/cli.py:L231-L456].
- **Refresh run** — `sync_all`: refresh, then derive, per deck, each through an
  injectable seam whose real implementation shells a pixi task in `pyforge-guild`
  (spec-pyforge-herald:CAP-51) [SRC:src/pyforge/herald/sync_all.py:L1-L16].
- **Derive path** — `select_exporter` routes a deck to its `.potx` template fill or to
  `deck-export` [AST:src/pyforge/herald/deck_pipeline.py:L222].
- **Derive plan** — `refresh.py`: each derived file's targets, inputs and tools, the
  pinned headless shell and the bundled fonts; `stale_steps` is what `sync-all` asks
  [SRC:src/pyforge/herald/refresh.py:L1-L36].
- **Publish record** — `published.py`: `published.json` (a plain `https://claude.ai/<path>`
  url per artifact) and the hand merge, every slug, artifact name and version id
  checked before it names a path or is written; herald never calls claude.ai
  [SRC:src/pyforge/herald/published.py:L1-L40].
- **Deck history** — `history.py`: every version git holds of a deck's outputs, and one
  version written outside `presentations/`; git is read only through `pyforge.core.process`
  (spec-pyforge-herald:CAP-67) [SRC:src/pyforge/herald/history.py:L1-L28].
- **Currency wrapper** — `currency.py`: runs `scripts/deck_currency.py` and keeps its
  exit code inside the closed set [SRC:src/pyforge/herald/currency.py:L1-L19].
- **CLI** — sole public contract; `__init__` exports `__version__` only
  [SRC:src/pyforge/herald/__init__.py:L1-L9].

## CLI

```text
herald --version
herald deck publish <slug> [--repo-root PATH] [--dry-run]
herald deck exports <slug> [--repo-root PATH] [--json] [--format {text,json}]   # --json (or --format json): bracketed in --help, required today (exit 2 without it)
herald deck sync-all [--slug SLUG] [--repo-root PATH] [--dry-run]
herald deck qa <slug> [--repo-root PATH]
herald deck hand-merge <slug> [--fetched DIR] [--repo-root PATH] [--json] [--format {text,json}]
herald deck record-publish <slug> --artifact NAME --source PATH --url URL --version ID [--repo-root PATH]
herald deck currency [--deck SLUG ...] [--root PATH] [--json] [--format {text,json}]
herald deck history <slug> [--kind {poster,deck,summary,infographic-deck,marp,pptx,all}] [--repo-root PATH] [--json] [--format {text,json}]
herald deck history <slug> --at COMMIT --out DIR [--kind KIND] [--repo-root PATH] [--json]
herald deck pptx-spec [--template PATH] [-o PATH]
herald deck pptx-fill <content_plan> [--template PATH] -o PATH
herald deck pptx-native <slug> [--repo-root PATH]
herald progress|success|notice|scheduler …
```

Parser `prog` is `herald` [SRC:src/pyforge/herald/cli.py:L212]. The deck group's help
lists its verbs from the parser, `manage decks (publish/exports/sync-all/qa/hand-merge/record-publish/currency/history/pptx-spec/pptx-fill/pptx-native)`
[SRC:src/pyforge/herald/cli.py:L452-L456].

Every verb that takes `--json` also takes `--format {text,json}`, and `--format json`
is `--json`: the parser gains the twin spelling once it is built (pyforge-core's
`align_json_options`, Story 144.1) [SRC:src/pyforge/herald/cli.py:L750].

<!-- [MANUAL:api-notes] -->
<!-- Add custom notes here. This section is preserved during skill updates. -->
<!-- [/MANUAL:api-notes] -->

> See [Full Verb Contracts](references/full-verb-contracts.md)
> See [Full API Reference](references/full-api-reference.md)
> See [Full Type Definitions](references/full-type-definitions.md)
