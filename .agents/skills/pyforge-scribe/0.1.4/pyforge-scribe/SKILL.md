---
name: pyforge-scribe
description: >
  Captures team-memory decisions into .agents/memory, compiles the scribe
  knowledge graph, and recalls cited answers via the scribe CLI. Use when
  writing or retrieving team memory, running scribe capture / graph compile /
  recall, or working in src/shared/packages/pyforge-scribe/. Do not import
  pyforge.scribe internals; the CLI is the public contract. Do not use for
  conda-forge recipe authoring (conda-forge-expert). Do not use to author
  station personas; the persona (bmad-agent-scribe) consults this skill.
---

# pyforge-scribe

## Overview

Compiles `src/shared/packages/pyforge-scribe/` (PyPI `pyforge-scribe` 0.1.0) as an
agentskills.io content skill for the **scribe** station. Source: local path
`src/shared/packages/pyforge-scribe` @ commit `29b1fd70cd` (`source_ref: local`).
Forge tier: **Forge** (SKF `skf-extract-public-api` over ast-grep 0.45.3; T1).
First compiled from `a5e9dad59ab` (Story 29.1); recompiled in place at 0.1.0 on
2026-11-01 (steward Story 29.4) from the widened scope (`catalog.py`, the
`scribe catalog` command's module), and again on 2026-11-12 (steward Story 29.5,
the fixes the EGM audit of 2026-11-05 accepted: SCR-R-F3, with SCR-R-F1 carried)
from the scope widened with `models.py` and `graph_store_plane.py`, the staleness
docstrings scribe Story 33.2 corrected, the station contract `contract.md` as a doc
source, and the real `scribe --help`, the way Story 29.1 and atlas Stories 33.1
and 33.2 did.
Rebuilt as 0.1.1 on 2026-11-25 (steward Story 134.3) with `skf-update-skill` at Forge
tier over ast-grep 0.45.3, at `21087f55c9`: the first Forge-tier build, over the whole
scope the brief names, and the compile time every shipped store keeps, after scribe
Story 35.1.
Updated to 0.1.2 on 2026-11-25 (steward Story 136.10) by `skf-update-skill` at the same
tier, from the source at `5f22584869`: no export and no in-scope file changed; the brief
this skill is built from cites the capability id in qualified form.
Updated to 0.1.3 on 2026-11-28 (scribe Story 38.1) by `skf-update-skill` at the same tier,
from the source at `479b25f3a6`, after scribe Stories 37.3 and 37.4 (closes DW-scribe-37-3-1
and the EGM sample's S45 and S47): `scribe capture`
appends each record's index line to a hub under `.agents/memory/hubs/` (`--hub`, default the
type's own hub), never writes `MEMORY.md`, and takes `--description`; `capture()` gains `hub`,
and `capture.py` gains the export `hub_names`.
Re-anchored in place at 0.1.3 on 2026-12-12 after scribe Story 44.3
(spec-pyforge-scribe:CAP-32), from the source at `a58d1bbe6b` and the tree as it stands:
24 exports moved in `catalog.py`, none of those this skill documented added or removed, and
every citation into that file followed them: the catalog had begun to read `skills-lock.json`,
each module's record (`bmod.toml`) and each git-listed `SKILL.md` in `.agents/skills/`.
Updated to 0.1.4 on 2026-12-17 (scribe Story 44.11; spec-pyforge-scribe:CAP-2, CAP-16, CAP-32
and CAP-4) by `skf-update-skill` at the same tier, from the source at `29b1fd70cd`, after scribe
Stories 44.1 to 44.7 and 44.12; no export of the nine CLI verbs was added or removed.
The station contract is cited at its place in the initiative's ticket tree,
`_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md`, and nowhere else.
`scribe graph compile` reads the planning store as the BMAD v7 ticket tree through
`pyforge.core.planning_store` and `pyforge.core.ticket_tree` (§ *Quick Start*); `scribe recall
--scope` admits a station's initiative in that store; and `scribe catalog bmad-estate` reads
the v7 sources through the readers `read_lock`, `read_skf`, `read_skills`, `read_records`,
`read_installed(records, lock)` and `read_help(records, skills)` and the records `LockEntry`,
`Module`, `LockedSource`, `Skill`, `PhaseRow` and `Estate` (§ *Catalog*, § *Full API Reference*,
§ *Full Type Definitions*), never a v6 manifest or help table.
Re-anchored in place at 0.1.4 on 2026-12-20 after scribe Story 46.5 (SCRIBE-CAP-43), from the source at
`75c30616f4` and the tree as it stands: 3 exports moved in `models.py` (by 7 lines: `CaptureRecord`,
`GraphNode` and `parse_capture_file`), none added or removed, and every citation into that file follows
them (`skf-update-skill`'s moved-export path); `models.py` gains `TEAM_MEMORY_DIR` and `TEAM_MEMORY_ROOT`,
the one declared home of checked-in team memory, `.agents/memory`, which capture, compile, promote and
the CLI read.
Re-anchored in place at 0.1.4 on 2026-12-24 after scribe Story 49.1: the citation of the README's compile extras
moved one line down; no export moved. The source record names `372fdd3935`, which re-words
`catalog.py` for Skill Forge 14 and moves no export.
Re-anchored in place at 0.1.4 on 2026-12-28 after steward Story 22.7 (UNIFY-CAP-5), from the source at `eba288f491`:
every verb takes `--format text|json` and `--json` and prints one JSON object of the data its text prints, the text
unchanged (`capture` refuses JSON with `--promote` or `--transcripts`, which ask before they write); 10 exports moved
in `cli.py`, none added or removed (`OutputFormat`, the two options' choice type, is not an export), and every
citation into that file follows them.
Re-anchored again in place the same day, from the source at `e9779501f2`, after the Story's review: under JSON the
graphify- and cocoindex-backed work runs with stdout sent to stderr, so graphify's own progress line cannot precede the
object; 10 exports moved, none added or removed, and the eight commands' `params` name `output_format` and `as_json`.
62 exports documented (42 functions, 20 classes; T1 by ast-grep, with `GraphSchemaMissing`
read by eye at T1-low): the nine CLI functions
(`capture_cmd`, `graph_compile`, `recall_cmd`, `index_build`, `index_report`,
`index_move_list`, `index_refresh`, `catalog_bmad_estate`, `main`) and
`mark_retrofit_help` in `cli.py`, the rest in `capture.py`, `catalog.py`, `compile.py`,
`graph_store_plane.py`, `graph_store_plugins.py`, `models.py`, `recall.py` and `__init__.py`
(§ *Full API Reference*, § *Full Type Definitions*).
The package `__init__.py` exports `__version__` and, lazily, `GraphSchemaMissing` (the error a
durable graph store raises when Liquibase has not provisioned its relations); everything else
stays behind the CLI, and other components integrate via the CLI, never by importing internal
modules [SRC:src/pyforge/scribe/__init__.py:L8-L23].

## Description

Direct-capture CLI for checked-in team memory (`.agents/memory/`) — append-only
write path for team-relevant decisions, ADRs, and project state
[SRC:pyproject.toml:L8].

**The public contract** is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md`
(spec-pyforge-scribe:CAP-4), in scribe's initiative of the program store, where
`pyforge.core.planning_store` finds it: every CLI verb path and flag, the MCP tools, the
feature-flag key, every environment variable and every exit code. The MCP tool
names, exit codes and flag key in this skill are rows of that file; where they
differ, the contract and the code win.

## Quick Start

`scribe` and `pyforge scribe` are one command tree: the console script `scribe`
[SRC:pyproject.toml:L38] and pyforge-core's `pyforge` dispatcher reach the same verbs,
flags and exit codes (`contract.md` § *CLI verbs and flags*). This skill writes `scribe …`.

Run from the repository root (never a hardcoded absolute path)
[SRC:src/pyforge/scribe/cli.py:L90-L93]. `scribe capture`, `scribe recall` and
`scribe catalog` run from the session default environment, `pyforge-guild`,
which carries the core package; `scribe graph compile` with an extra, `scribe
index …` and the station suite run in `-e pyforge-scribe`, which adds the heavy
compile extras [SRC:README.md:L35-L40]:

```bash
pixi run -e pyforge-guild scribe capture --type project --text "..."
pixi run -e pyforge-scribe scribe graph compile
pixi run -e pyforge-guild scribe recall "why did we pin typer"
pixi run -e pyforge-scribe scribe index build            # graphify extra, explicit
pixi run -e pyforge-scribe scribe index report            # GRAPH_REPORT + God nodes
pixi run -e pyforge-scribe scribe index refresh           # cocoindex incremental refresh
pixi run -e pyforge-guild scribe catalog bmad-estate --write   # regenerate the BMAD-estate catalog
pixi run -e pyforge-guild scribe catalog bmad-estate --check   # exit 1 on drift
```

The scribe verbs, one line each. Each verb's arguments, output, side effects, flags and exit codes, the staleness
rule and the call paths are in § *Full CLI Contracts* ([references/full-cli-contracts.md](references/full-cli-contracts.md)):
read the verb's paragraph there before you run a verb you have not run.

| Verb | What it does | Gotcha |
|---|---|---|
| `capture --type feedback\|project\|reference --text TEXT [--hub NAME] [--description RULE] [--enforcement "TIER — ENFORCER"]`, or `--promote`, or `--transcripts` | Writes one record under `.agents/memory/<type>/`. WHILE `pyforge.scribe.gate.bmad_estate` is on, that is the only write; WHILE it is off, capture also appends the hub line [SRC:src/pyforge/scribe/cli.py:L142-L260] | An unknown hub, a hub with no `## Entries` heading, or a `--description` that is blank or over 120 characters exits `2` before any write [SRC:src/pyforge/scribe/capture.py:L283-L291] [SRC:src/pyforge/scribe/cli.py:L242-L256]; a feedback record ends with one `Enforcement: <detector|hook|prose> — <enforcer>` line (`--enforcement` names it, else `prose — <description>`; an invalid tier exits `2`); a `--text` or `--description` that holds a secret-shaped value (a token, a key, a password assignment, a private-key block) exits `2` before any write, naming the pattern, never the value [SRC:src/pyforge/scribe/capture.py:L131]; `MEMORY.md` is never read or written [SRC:src/pyforge/scribe/capture.py:L3-L10] |
| `hub NAME` | Prints the hub listing derived from the records (SCRIBE-CAP-53) | An unknown hub exits `2` and writes nothing; run from the repo root in `-e pyforge-guild` |
| `promotion-lag [--source PATH] [--limit N]` | Lists the private auto-memory notes `capture --promote` would propose, with their age in days, oldest first (advisory) [SRC:src/pyforge/scribe/cli.py:L305-L344] | Writes nothing and exits `0` however long a note has waited, or when this clone has no auto-memory folder; an explicit `--source` that is not a directory exits `2`; the pre-push hook runs it after a green `pr-preflight` |
| `graph compile [--nightly]` | Rebuilds the whole graph from team memory, git history, CHANGELOGs, Herald fact ledgers, transcripts and the planning store as the BMAD v7 ticket tree [SRC:src/pyforge/scribe/cli.py:L456-L491] | Never prompts; an overlapping run against the same store skips with exit `0`; the planning store is reached only through `pyforge.core.planning_store` and `pyforge.core.ticket_tree` [SRC:src/pyforge/scribe/compile.py:L440-L470]; sets `stale: true` by a git-timestamp comparison, no LLM call [SRC:src/pyforge/scribe/compile.py:L61-L73] |
| `recall <query> [--semantic] [--scope SLUG] [--kind KIND]... [--mode planning\|memory\|code]` | Prints the answer plus `[source: ...]` when grounded, else `no grounded answer found` [SRC:src/pyforge/scribe/cli.py:L494] | Never serves a stale node, and withholds a node whose source gained a commit after the store's `compiled_at` [SRC:src/pyforge/scribe/recall.py:L295-L302]; `--mode` and `--kind` are exclusive; `--scope` takes a `pyforge-<station>` slug and admits that station's initiative [SRC:src/pyforge/scribe/recall.py:L134-L159] |
| `index build\|report\|refresh [--target PATH]` | The graphify extra's explicit verbs: `build` writes `code`-kind nodes, `report` writes the graph report, `refresh` recomputes both derived artifacts, or skips an unchanged one behind `SCRIBE_COCOINDEX_EXTRA` [SRC:src/pyforge/scribe/cli.py:L597-L625] | Need the `pyforge-scribe[graphify]` extra and exit `2` without it; `index move-list` is retired with spec-pyforge-scribe:CAP-34: do not build on it |
| `catalog bmad-estate [--write \| --check]` | Prints, writes or checks the derived BMAD-estate catalog `docs/reference/bmad-estate-llms-full.md` [SRC:src/pyforge/scribe/cli.py:L910-L970] | `--check` is exit `1` on drift and `--write` with `--check` is exit `2`; behind the kill switch `pyforge.scribe.bmad_estate_catalog` [SRC:src/pyforge/scribe/cli.py:L881-L884]; a station skill whose frontmatter `description` moves reds `bmad-estate-check` until the catalog is re-rendered |

<!-- [MANUAL:additional-notes] -->
Frame store (steward Story 53.2 pointer only): Company + eight station Frames live in `docs/foundry/frames/` in git — do not graph-ingest them unless a later Spec says so.
Session-close ritual, every harness: `scribe capture` (AGENTS.md § Team memory), not restated here.
<!-- [/MANUAL:additional-notes] -->

<!-- [MANUAL:station-mcp] -->
Station host: scribe's MCP face is `POST /stations/scribe/mcp` on the platform host. How to start the host, get the
assertion it accepts and send a request: `docs/how-to/reach-a-station-mcp-endpoint.md`.
<!-- [/MANUAL:station-mcp] -->

## Station MCP runner

What `POST /stations/scribe/mcp` runs, as the code stands (`contract.md` § *MCP
tools*; the host code is django-scribe's `mcp_asgi.py` and django-pyforge's closed
verb table; this package ships no MCP server):

| Tool | Kind | Takes | What it does |
|---|---|---|---|
| `start_recall` | MCP tool | `target` (the query), `assertion` | Starts a supervised recall run and returns `{"handle": …}` at once. |
| `get_recall` | MCP tool | `handle`, `assertion` | Returns the supervisor's record of that run. |
| `run_recall` | supervisor runner, not an MCP tool | the `start_recall` payload | Runs `scribe recall -- <query>` in `pyforge-guild`, passing `SCRIBE_GRAPH_DSN` through. |

A query is 1 to 2000 characters with no control character; anything else is refused
before a run starts. The runner runs `scribe recall` and nothing else: no `capture`,
`graph compile`, `index` or `catalog` verb is reachable through the face.

## Common Workflows

**Direct capture:** `scribe capture --type <t> --text "…" [--hub <name>] [--description "…"] [--enforcement "<tier> — <enforcer>"]`
→ `capture_cmd` [AST:src/pyforge/scribe/cli.py:L143] → one file under `.agents/memory/<type>/`.
WHILE the flag is on that is the only write; `scribe hub <name>` derives the listing.
WHILE the flag is off, capture also appends the hub line [SRC:src/pyforge/scribe/capture.py:L158-L159]. `MEMORY.md`
is never written.

**Promote user-local memory:** `scribe capture --promote` → proposal, then
`typer.confirm`, then the promotion [SRC:src/pyforge/scribe/cli.py:L263-L302].
The default source is the auto-memory folder of the repository's primary checkout, so it works
from any worktree. Each note is `team-relevant`, `personal`, `already-promoted`, `stale`,
`receipt` or `spent`; only a `team-relevant` one is proposed (a note's `hub:` or `promote: true` skips the two checks). Zero writes before confirm; the
proposal names the topic hub each promotion files under, and why, and the line it adds there
[SRC:src/pyforge/scribe/cli.py:L358]. A note that holds a secret-shaped value refuses the whole
promotion with exit `2` before the proposal is shown [SRC:src/pyforge/scribe/cli.py:L280]. The
note's stub keeps its original body below the pointer line.

**Transcript harvest:** `scribe capture --transcripts` → proposal, then confirm, then
one capture per candidate [SRC:src/pyforge/scribe/cli.py:L373-L435]. Does not mutate
transcript files.

**Rebuild then query:** `scribe graph compile` → `graph_compile`
[AST:src/pyforge/scribe/cli.py:L457], then `scribe recall "<query>"` → `recall_cmd`
[AST:src/pyforge/scribe/cli.py:L495].

**Estate catalog:** `scribe catalog bmad-estate --check` → `catalog_bmad_estate`
[AST:src/pyforge/scribe/cli.py:L911]; on drift, `--write` re-renders it.

## Key API Summary

The CLI verbs, the only public surface (the functions behind them are internals):

| Function | Verb | Key params |
|---|---|---|
| `main` | `scribe` (Typer entry, console script) | — |
| `capture_cmd` | `scribe capture` | `--type`, `--text`, `--hub`, `--description`, `--promote`, `--transcripts`, `--source` |
| `graph_compile` | `scribe graph compile` | `--nightly` |
| `recall_cmd` | `scribe recall` | `query`, `--semantic`, `--scope`, `--kind`, `--mode` |
| `index_build` | `scribe index build` | `--target` |
| `index_report` | `scribe index report` | `--target` |
| `index_move_list` | `scribe index move-list` (retired, spec-pyforge-scribe:CAP-34) | — |
| `index_refresh` | `scribe index refresh` | `--target`, `--declare` |
| `catalog_bmad_estate` | `scribe catalog bmad-estate` | `--write`, `--check`, `--root`, `--output`, `--pipeline-truth` |

## Key Exports

Public SKF extract (`skf-extract-public-api`, ast-grep), 62 exports. The nine CLI
functions are `capture_cmd`, `graph_compile`, `recall_cmd`, `index_build`,
`index_report`, `index_move_list`, `index_refresh`, `catalog_bmad_estate` and `main`
[SRC:src/pyforge/scribe/cli.py]; the other 53 are in § *Full API Reference* and
§ *Full Type Definitions*. Console script:
`scribe = pyforge.scribe.cli:main` [SRC:pyproject.toml:L38].

## Usage

Always invoke `scribe` from repo root. Do not `from pyforge.scribe import capture`
in other stations. The graph engine is selected by owner through `pyforge.core.hooks`
plugins on the hook `pyforge.scribe.graph_store`, read from `PYFORGE_GRAPHSTORE_OWNER`
[AST:src/pyforge/scribe/graph_store_plugins.py:L29-L62]: `scribe` (default, the flat
file), `steward` (PostgreSQL with pgvector, `SCRIBE_GRAPH_DSN` or `DATABASE_URL`,
passed whole with its query string, so `sslmode` and the other libpq parameters reach
the driver [SRC:src/pyforge/scribe/graph_store_plugins.py:L67-L71]) or
`atlas` (the query plane, `PlaneGraphStorePlugin` over the DuckDB file
`QUERY_PLANE_DUCKDB` names) [SRC:src/pyforge/scribe/graph_store_plane.py:L1-L11].
Callers never import a driver client.

The graphify `compile_surface` extra (Story 6.1) is off by default
(`SCRIBE_GRAPHIFY_EXTRA` unset/falsy) — `graphifyy` is imported lazily and only
inside `pyforge.scribe.extras.graphify`; install it via the `pyforge-scribe[graphify]`
optional dependency. Consumers bind to the `scribe index …` CLI grammar, never to
`pyforge.scribe.extras` internals.

The cocoindex `compile_surface` incremental-ingest extra (Story 6.2) is off by
default (`SCRIBE_COCOINDEX_EXTRA` unset/falsy) — `cocoindex` is imported lazily
and only inside `pyforge.scribe.extras.cocoindex_flow`, which calls only its
standalone `memo_fingerprint` primitive, never the reactive App/Runner/component
runtime (that would make scribe a long-running daemon it does not own). Install
it via the `pyforge-scribe[cocoindex]` optional dependency. It does not hook into
`scribe graph compile` (`compile_graph()`'s full-reset-then-rebuild contract is
incompatible with a "skip if unchanged" step — see `compile.py`'s own docstring);
its home is `scribe index refresh`. Consumers bind to that CLI grammar's exit
code and `refreshed: …; skipped (unchanged): …` output, never to
`pyforge.scribe.extras.cocoindex_flow` internals.

Exit codes (`contract.md` § *Exit codes*): `0` success (also `--version`, a scan with
nothing to write or declined, a `graph compile` skipped because a run is in progress,
`catalog bmad-estate --check` current) · `1` `catalog bmad-estate --check` found drift
· `2` usage or could-not-run (Click's usage error, mutually exclusive flags, a missing
`--type`/`--text`, an unknown `--hub` or `--mode`, a blank or over-long `--description`,
a missing extra, an unreadable source, a
capture or graph-store lock that timed out, a graph-store owner with no registered
plugin, the kill switch off).

## Key Types

**`CaptureType`** [SRC:src/pyforge/scribe/models.py:L34-L44] — `feedback` |
`project` | `reference` (`CAPTURE_TYPES`).

**`CaptureResult`** [AST:src/pyforge/scribe/capture.py:L63] — `record`, `path`,
`memory_index_line` (the hub listing line for the record, not a line of `MEMORY.md`).

**`RecallAnswer`** [AST:src/pyforge/scribe/recall.py:L119] — `grounded`, `text`,
`citation`, `node_id`. `grounded=False` is the explicit miss, never fabricated
prose.

**`GraphNode`** [AST:src/pyforge/scribe/models.py:L148] — `id`, `kind`, `title`,
`text`, `citation`, `valid_from`, `valid_until`, `superseded_by`, `stale`
(Story 6.3). `is_current` is `valid_until is None`. `stale` is set by the compile
against the store's `compiled_at`, only on a current node; recall's own withhold
covers commits after it.

## Architecture at a Glance

- **Capture** — only write path: one file into `.agents/memory/<type>/`. WHILE the flag is on, that is the only write and `scribe hub` derives the listing; WHILE it is off, capture also appends one hub line; never `MEMORY.md`
  [SRC:src/pyforge/scribe/capture.py:L1-L24].
- **Compile** — derived read-model; full rebuild; GraphStore port, not a raw engine; the
  planning store is read as the BMAD v7 ticket tree [SRC:src/pyforge/scribe/compile.py:L1-L107].
- **Recall** — queries compiled projection only; citation must resolve
  [SRC:src/pyforge/scribe/recall.py:L1-L32].
- **Catalog** — derives, never decides; offline; structured digests per section
  [SRC:src/pyforge/scribe/catalog.py:L1-L46].
- **CLI** — sole public contract [SRC:src/pyforge/scribe/cli.py:L1-L12].

## CLI

```text
scribe --version
scribe capture --type <feedback|project|reference> --text "<raw>" [--hub NAME] [--description TEXT] [--enforcement "TIER — ENFORCER"]
scribe capture --promote [--source PATH]
scribe capture --transcripts [--source PATH]
scribe hub NAME
scribe promotion-lag [--source PATH] [--limit N]
scribe graph compile [--nightly]
scribe recall <query> [--semantic] [--scope SLUG] [--kind KIND]… [--mode planning|memory|code]
scribe index build [--target PATH]
scribe index report [--target PATH]
scribe index move-list
scribe index refresh [--target PATH] [--declare MANIFEST]
scribe catalog bmad-estate [--write | --check] [--root PATH] [--output PATH] [--pipeline-truth PATH]
```

`--promote` and `--transcripts` are mutually exclusive with each other and with
`--type`/`--text`/`--hub`/`--description`/`--enforcement` (exit 2) [SRC:src/pyforge/scribe/cli.py:L198-L232].

`scribe index build`/`report` exit 2 if graphifyy is not installed
(`GraphifyUnavailableError`); `scribe index move-list` never depends on
graphifyy [SRC:src/pyforge/scribe/extras/graphify.py].

`scribe index refresh` also exits 2 on `GraphifyUnavailableError` (its
graphify-ingest artifact still needs graphifyy); `cocoindex` itself is
required only when `SCRIBE_COCOINDEX_EXTRA` is truthy, raising
`CocoindexUnavailableError` if missing
[SRC:src/pyforge/scribe/extras/cocoindex_flow.py].

<!-- [MANUAL:api-notes] -->
<!-- Add custom notes here. This section is preserved during skill updates. -->
<!-- [/MANUAL:api-notes] -->

> See [Full CLI Contracts](references/full-cli-contracts.md)
> See [Full API Reference](references/full-api-reference.md)
## Full Type Definitions

The 20 classes. A line lists the class's fields and methods as the source declares them.

### `__init__.py`

- `class GraphSchemaMissing` — the error a durable (PostgreSQL) graph store raises when scribe's
  governed relations are absent because Liquibase has not run; defined in `graph_store_pg.py`,
  outside this skill's scope, and re-exported lazily by the package through `__all__` and
  `__getattr__`, so a caller can catch it. Read by eye (T1-low).
  [SRC:src/pyforge/scribe/__init__.py:L20]

### `capture.py`

- `class CaptureResult` — What `capture()` did, for the CLI layer to report back: `record:
  CaptureRecord`, `path: Path`, `memory_index_line: str`.
  [AST:src/pyforge/scribe/capture.py:L63]

### `catalog.py`

- `class CatalogSourceError(PyforgeError, RuntimeError)` — A source the catalog derives from
  cannot be read (exit 2, never a false green). [AST:src/pyforge/scribe/catalog.py:L124]
- `class Disagreement` — the source gives it no docstring: `member: str`, `versions: dict[str,
  str]`. [AST:src/pyforge/scribe/catalog.py:L207]
- `class Estate` — Every derived fact, grouped by the section that renders it: `modules:
  list[Module] = field(default_factory=list)`, `records_set_aside: list[str] =
  field(default_factory=list)`, `locked_sources: list[LockedSource] =
  field(default_factory=list)`, `locked_not_in_tree: list[str] = field(default_factory=list)`,
  `skf_version: str = ''`, `skf_installed_at: str = ''`, `skills: list[Skill] =
  field(default_factory=list)`, `skill_dirs_without_skill_md: list[str] =
  field(default_factory=list)`, `phase_rows: list[PhaseRow] = field(default_factory=list)`,
  `members: list[Member] = field(default_factory=list)`, `register: dict[str, RegisterRow] =
  field(default_factory=dict)`, `routing: list[RoutingRow] = field(default_factory=list)`,
  `pins: dict[str, dict[str, str]] = field(default_factory=dict)`, `recipe_versions: dict[str,
  str] = field(default_factory=dict)`, `lock_versions: dict[str, str] =
  field(default_factory=dict)`, `disagreements: list[Disagreement] =
  field(default_factory=list)`, `harness_range: str = ''`, `cadence_steps: list[str] =
  field(default_factory=list)`, `pipeline_truth: dict[str, dict[str, str]] =
  field(default_factory=dict)`, `def section_facts(self) -> dict[str, object]`.
  [AST:src/pyforge/scribe/catalog.py:L213]
- `class LockEntry` — the source gives it no docstring; one locked skill, frozen: `name: str`,
  `source: str`, `ref: str`, `commit: str`, `content_hash: str`.
  [AST:src/pyforge/scribe/catalog.py:L129]
- `class LockedSource` — the source gives it no docstring; frozen: `source: str`, `refs:
  tuple[str, ...]`, `skills: tuple[str, ...]`. [AST:src/pyforge/scribe/catalog.py:L149]
- `class Member` — the source gives it no docstring; frozen: `name: str`, `description: str`,
  `notes: str`, `deprecated: bool`, `urls: tuple[str, ...] = ()`.
  [AST:src/pyforge/scribe/catalog.py:L177]
- `class Module` — the source gives it no docstring; one module's record, frozen: `code: str`,
  `version: str`, `record: str`, `update_source: str`, `listed: tuple[str, ...] | None`,
  `members: tuple[str, ...]`, `refs: tuple[str, ...]`. [AST:src/pyforge/scribe/catalog.py:L138]
- `class PhaseRow` — the source gives it no docstring; one module skill's phase, frozen: `skill:
  str`, `module: str`, `phase: str`, `after: tuple[str, ...]`.
  [AST:src/pyforge/scribe/catalog.py:L169]
- `class RegisterRow` — the source gives it no docstring: `member: str`, `version: str`,
  `install_class: str`, `wired: str`, `verdict: str`, `wielder: str`, `provisioning: str`,
  `hazards: str`, `story: str`. [AST:src/pyforge/scribe/catalog.py:L186]
- `class RoutingRow` — the source gives it no docstring: `skills: str`, `member: str`, `station:
  str`, `story: str`. [AST:src/pyforge/scribe/catalog.py:L199]
- `class Skill` — the source gives it no docstring; one skill of the tree, frozen: `name: str`,
  `kind: str`, `owner: str`, `membership: str`, `description: str`, `path: str`, `source: str`,
  `ref: str`, `content_hash: str`. [AST:src/pyforge/scribe/catalog.py:L156]

### `compile.py`

- `class CompileInProgressError(PyforgeError, RuntimeError)` — Another `scribe graph compile`
  currently holds this store's lock (Story 3.3). [AST:src/pyforge/scribe/compile.py:L177]
- `class CompileResult` — What `compile_graph()` did, for the CLI layer to report back:
  `node_count: int`, `invalidated_count: int`, `stale_count: int`, `store_path: Path`,
  `warnings: tuple[str, ...]`. [AST:src/pyforge/scribe/compile.py:L185]

### `graph_store_plane.py`

- `class PlaneGraphStore` — Concrete `GraphStore`: `def __init__(self, plane_path: Path,
  store_path: Path, *, write: bool = True) -> None`, `def _open_plane(self, path: Path, *, write:
  bool)`, `def _ensure_tables(self) -> None`, `def _load(self) -> None`, `def reset(self) ->
  None`, `def upsert_node(self, node: GraphNodeModel) -> None`, `def invalidate_edge(self,
  node_id: str, *, ended_at: datetime, superseded_by: str) -> None`, `def
  query_by_citation(self, citation: str) -> list[GraphNodeModel]`, `def iter_nodes(self) ->
  Iterator[GraphNodeModel]`, `def query_similar(self, query: str, *, limit: int=8) ->
  list[GraphNodeModel]`, `def commit(self) -> None`, `def close(self) -> None`.
  [AST:src/pyforge/scribe/graph_store_plane.py:L40]
- `class PlaneGraphStorePlugin` — CAP-18 adapter: `hook_spec: str = GRAPHSTORE_HOOK_SPEC.name`,
  `owner: str = PLANE_GRAPHSTORE_OWNER`, `def call(self, point: str, context:
  MutableMapping[str, Any]) -> Any`. [AST:src/pyforge/scribe/graph_store_plane.py:L195]

### `models.py`

- `class CaptureRecord(BaseModel)` — One immutable, append-only team-memory capture (AD-1): `id:
  str = Field(default_factory=lambda: uuid.uuid4().hex)`, `type: CaptureType`, `name: str`,
  `description: str`, `text: str`, `supersedes: Optional[str] = None`, `captured_at: datetime =
  Field(default_factory=lambda: datetime.now(timezone.utc))`, `source: str = 'scribe capture'`,
  `def to_frontmatter(self) -> str`, `def from_frontmatter(cls, frontmatter: str, *, text:
  str='') -> 'CaptureRecord'`. [AST:src/pyforge/scribe/models.py:L47]
- `class GraphNode(BaseModel)` — One compiled knowledge-graph fact (Story 2.1/2.2, AD-1/AD-5):
  `id: str`, `kind: GraphNodeKind`, `title: str`, `text: str`, `citation: str`, `valid_from:
  datetime`, `valid_until: Optional[datetime] = None`, `superseded_by: Optional[str] = None`,
  `stale: bool = False`, `def is_current(self) -> bool`. [AST:src/pyforge/scribe/models.py:L148]

### `recall.py`

- `class RecallAnswer` — One `scribe recall` result: `grounded: bool`, `text: str`, `citation:
  str | None`, `node_id: str | None`. [AST:src/pyforge/scribe/recall.py:L119]
