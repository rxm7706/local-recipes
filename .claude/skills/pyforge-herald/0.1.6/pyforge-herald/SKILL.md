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
`src/shared/packages/pyforge-herald`, read as it stands at `7f7282a814`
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
27 exports documented (7 functions, 20 classes; all T1): `main` and `dispatch` in
`cli.py`, the rest in `deck_pipeline.py`, `errors.py` and `sync_all.py`.
The package `__init__.py` exports only `__version__` — other components integrate
via the CLI, never by importing internal modules [SRC:src/pyforge/herald/__init__.py:L1-L9].

## Description

Herald's CLI derives, checks, publishes and exports the decks tracked under
`presentations/` through the `herald deck` subcommands [SRC:pyproject.toml:L8]; it is
also the Herald Moments 2-4 CLI (`progress`, `success`, `notice`) and the `scheduler`
[SRC:src/pyforge/herald/cli.py:L209-L227].

**The repository is the only source of every deck.** Each deck's sources are tracked
under `presentations/<slug>/`, and every derived file derives from them in the
repository (spec-pyforge-herald:CAP-1, CAP-30) [SRC:src/pyforge/herald/deck_pipeline.py:L1-L21].
The Claude Design round trip (the `seed`, `pull`, `status`, `watch` and `push` verbs,
the `claude-design` MCP transport and the bridge state) retired on 2026-11-28 with
spec-pyforge-herald:CAP-4: standalone Claude Design closes on 2026-12-14
[SRC:src/pyforge/herald/cli.py:L6-L10]. Herald has no verb that publishes to
claude.ai; that is the operator's act [SRC:src/pyforge/herald/sync_all.py:L31-L34].

**The public contract** is
`_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/contract.md`
(spec-pyforge-herald:CAP-62): every CLI verb with its arguments and the capability it
realizes, the MCP tools, the feature-flag keys, the environment variables, the error
classes and the exit codes. The MCP tool names, exit codes, flag keys and capability
ids in this skill are rows of that file; where they differ, the contract and the code
win. `bridge-protocol.md` in the same Spec folder is only the record of the retired
Design loop.

## Quick Start

Run from the repository root (never a hardcoded absolute path)
[SRC:src/pyforge/herald/cli.py:L267-L363]:

```bash
pixi run -e pyforge-herald herald deck sync-all --dry-run
pixi run -e pyforge-herald herald deck sync-all --slug <slug>
pixi run -e pyforge-herald herald deck qa <slug>
```

Unified grammar for Path B is `pyforge herald …` (same argv after `pyforge`).

**Sync-all** (`herald deck sync-all [--slug SLUG] [--repo-root PATH] [--dry-run]`)
[SRC:src/pyforge/herald/cli.py:L267-L289]: refresh then derive, in order, for every
deck under `presentations/` or one `--slug` (spec-pyforge-herald:CAP-36). Without
`--slug` it runs over each `presentations/<slug>/` directory that carries a
`README.md`, except a name starting with `_` or `.` [AST:src/pyforge/herald/sync_all.py:L286].
Per deck, **refresh** runs `pixi run -e pyforge-guild deck-facts <slug> --refresh`,
skipped for a deck with no `facts.yaml` [AST:src/pyforge/herald/sync_all.py:L192], and
**derive** runs `deck-trio <slug> --deck` when the deck has a poster under
`project/`, then the deck's exporter [AST:src/pyforge/herald/sync_all.py:L216]. With
`pyforge.herald.deck_refresh` on (spec-pyforge-herald:CAP-66), derive runs only the
stale steps -- a derived file whose `<file>.stamp.json` no longer records its inputs'
hashes and the tool versions -- so a second run on unchanged inputs writes nothing and
re-exports no pptx; off, every step runs on every run (`--force`)
[SRC:src/pyforge/herald/sync_all.py:L18-L29]. It prints one line per deck,
`<slug>: <labels>`, the labels `overrode`, `derived`, `exported`,
`skipped: no chrome (<steps>)` or `unchanged`, or `failed` followed by an indented
`error:` line, and, with the flag on, one `published:` line per artifact the deck's
`published.json` records; `--dry-run` runs neither step, writes nothing and prints
`would-sync` for each deck (or `unchanged` for a current one with the flag on)
[SRC:src/pyforge/herald/cli.py:L895-L922] [AST:src/pyforge/herald/sync_all.py:L100].
It has no pull, push or publish leg [SRC:src/pyforge/herald/sync_all.py:L31-L34]. One
deck's failure is recorded on that deck's line and the run still exits `0`: the
command reports the fleet, it does not gate it. Only an unknown `--slug` (no
`presentations/<slug>/`) is an error, exit `1` [SRC:src/pyforge/herald/sync_all.py:L36-L47].

**QA** (`herald deck qa <slug> [--repo-root PATH]`) [SRC:src/pyforge/herald/cli.py:L290-L300]:
runs the visual-QA gates against a deck already on disk and prints the report as one
JSON object (spec-pyforge-herald:CAP-26..CAP-28); a gate's findings and errors are in
the report, not in the exit code [SRC:src/pyforge/herald/cli.py:L980-L992].

**Currency** (`herald deck currency [--deck SLUG ...] [--root PATH] [--json] [--format {text,json}]`)
[SRC:src/pyforge/herald/cli.py:L340-L363]: runs `scripts/deck_currency.py` once with this
interpreter -- from the checkout at or above the working directory, `--root` defaulting
to it -- and exits with its code: `0` on a `current` or `drifted` verdict, `2` when the
check cannot run; a script that cannot be found or exits otherwise is exit `1`
(spec-pyforge-herald:CAP-66) [SRC:src/pyforge/herald/cli.py:L995-L1013]. The check
judges structural drift only and is never a pull-request gate; doctor judges it.

**The hand merge** (`herald deck hand-merge <slug> [--fetched DIR] [--json]` and
`herald deck record-publish <slug> --artifact NAME --source PATH --url URL --version ID`)
[SRC:src/pyforge/herald/cli.py:L301-L339]: behind `pyforge.herald.deck_refresh`, they read
and write `presentations/<slug>/published.json`, the url and last-published version id
of each artifact the operator published, and never call claude.ai. `hand-merge` names
each artifact `unchanged`, `edited` (with a diff from the repository source to the
fetched copy) or `not-fetched`, given the files an operator session saved as
`<DIR>/<name><source suffix>` (and `<name>.version`) [SRC:src/pyforge/herald/cli.py:L934-L977].

**Publish** (`herald deck publish <slug> [--repo-root PATH] [--dry-run]`)
[SRC:src/pyforge/herald/cli.py:L232-L248]: uploads each current export of a deck to
object storage (spec-pyforge-herald:CAP-54, CAP-55, behind `pyforge.herald.deck_publish`),
and the HTML twins too when `pyforge.herald.deck_viewer` is on; `--dry-run` prints what
would upload and writes nothing to the store. It prints
`publish <slug>: <n> object(s) uploaded, <m> unchanged; manifest …` (`would upload`
under `--dry-run`). An unknown slug is a `DeckUsageError` (exit `2`); object storage
that is not configured (`OBJECT_STORAGE_*`) or cannot be reached is a
`DeckPublishError` (exit `1`), and `deck exports` shares both
[SRC:src/pyforge/herald/cli.py:L818-L864].

**Exports** (`herald deck exports <slug> [--repo-root PATH] [--json] [--format {text,json}]`)
[SRC:src/pyforge/herald/cli.py:L249-L266]: reads a deck's published export records from
the store and prints them as JSON (spec-pyforge-herald:CAP-54, behind
`pyforge.herald.deck_publish`). `--json` (or `--format json`) is bracketed in `--help`
but required today: without it (`--format text` included) the verb exits `2`, and so
does an unknown slug once the store is reachable [SRC:src/pyforge/herald/cli.py:L867-L892].

**The PowerPoint verbs**: `pptx-spec [--template PATH] [-o PATH]` parses a
`.pptx`/`.potx` template into `spec.json` (its layouts and placeholders), printed to
stdout or written with `-o` [SRC:src/pyforge/herald/cli.py:L364-L381]
[SRC:src/pyforge/herald/cli.py:L1016-L1030]; `pptx-fill <content_plan> [--template PATH] -o PATH`
fills a `content_plan.json` into a template, producing an editable `.pptx`
(spec-pyforge-herald:CAP-40, CAP-41) [SRC:src/pyforge/herald/cli.py:L382-L403]
[SRC:src/pyforge/herald/cli.py:L1033-L1045]. Both default to PyForge's bundled template.
`pptx-native <slug> [--repo-root PATH]` exports the deck's current Marp source as a
native editable `.pptx` (spec-pyforge-herald:CAP-57, behind
`pyforge.herald.deck_export_native`) [SRC:src/pyforge/herald/cli.py:L404-L419]
[SRC:src/pyforge/herald/cli.py:L1057-L1067].

A verb whose flag is off (`publish`, `exports`, `pptx-native`, `hand-merge`,
`record-publish`) stays listed in
`--help`, marked disabled, and exits `2` [SRC:src/pyforge/herald/cli.py:L809-L815]
[SRC:src/pyforge/herald/cli.py:L925-L931] [SRC:src/pyforge/herald/cli.py:L1048-L1054].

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

**Check currency:** `herald deck currency --json`, and read `verdict` and `findings`.

**Check one deck:** `herald deck sync-all --slug <slug>`, then `herald deck qa <slug>`
and read the JSON report.

**Publish a deck's exports:** `herald deck publish <slug> --dry-run`, then without
`--dry-run`; read the records back with `herald deck exports <slug> --json`.

**Fill a template:** `herald deck pptx-spec --template <path> -o spec.json`, write a
`content_plan.json` against it, then `herald deck pptx-fill content_plan.json --template <path> -o out.pptx`.

## Key API Summary

| Function | Purpose | Key params |
|---|---|---|
| `main` | Argparse entry (`herald` console script) [AST:src/pyforge/herald/cli.py:L722] | `argv` |
| `dispatch` | Sole `HeraldError` catch point (AD-6) [AST:src/pyforge/herald/cli.py:L1703] | `operation`, `json_output` |
| `sync_all` | Refresh then derive every deck, or one; per-deck failures are reported, not raised [AST:src/pyforge/herald/sync_all.py:L342] | `slug`, `repo_root`, `dry_run`, `facts_refresher`, `deriver` |
| `deck_slugs` | The decks `sync-all` runs over without `--slug` [AST:src/pyforge/herald/sync_all.py:L286] | `repo_root` |
| `select_exporter` | Pick a deck's derive path (`.potx` template fill or `deck-export`) [AST:src/pyforge/herald/deck_pipeline.py:L222] | `slug`, `repo_root` |
| `exit_code_for` | Project a `HeraldError` to its exit code; sole owner of the map [AST:src/pyforge/herald/errors.py:L114] | `error` |

## Key Exports

Public SKF extract (`skf-extract-public-api`, ast-grep): `main` [AST:src/pyforge/herald/cli.py:L722]
and `dispatch` [AST:src/pyforge/herald/cli.py:L1703] in `cli.py`; the other 25 exports are in
§ *Full API Reference* and § *Full Type Definitions*. Console script:
`herald = pyforge.herald.cli:main` [SRC:pyproject.toml:L64-L65].
Top-level commands: `deck`, `progress`, `success`, `notice`, `scheduler`
[SRC:src/pyforge/herald/cli.py:L89].

## Usage

Always invoke `herald` from repo root. Do not `from pyforge.herald import …`
in other stations or under `src/platform/`. Agents acting as the herald
persona must emit canopy:FR-13 `pyforge herald …` or canopy:FR-11
`POST /stations/herald/mcp`. Lane 1 CMS stays steward. `deck sync-all` without
`--dry-run` regenerates tracked files under `presentations/`, and `deck publish`
writes to object storage: run them when the operator asks.

Exit codes (`contract.md` § *Exit codes*; `exit_code_for` is the one owner of the
projection) [AST:src/pyforge/herald/errors.py:L114] [SRC:src/pyforge/herald/errors.py:L106]:
`0` success, `--help`, `--version` · `1` no command given, or any `HeraldError` the
map does not name (an unknown `deck sync-all --slug` included) · `2` usage
(argparse's own exit: an unknown verb or flag, a missing argument; `DeckUsageError`;
a verb whose flag is off; `deck exports` without `--json` (or `--format json`) or on
an unknown slug; `progress --update` without a station). That is the closed set: exit
codes `3` and `4` retired with the Design bridge [SRC:src/pyforge/herald/errors.py:L10-L15].
A `KeyboardInterrupt` returns `130`, outside the closed set
[SRC:src/pyforge/herald/cli.py:L749-L752]. `dispatch` writes one line to stderr (one
JSON object with `--json`) and returns the code [AST:src/pyforge/herald/cli.py:L1703].

## Key Types

**`TOOL_NAME`** [SRC:src/pyforge/herald/cli.py:L87] — `"herald"`.

**`TOP_LEVEL_COMMANDS`** [SRC:src/pyforge/herald/cli.py:L89] —
`deck`, `progress`, `success`, `notice`, `scheduler`.

**`DeckSyncReport`** [AST:src/pyforge/herald/sync_all.py:L100] — one deck's `sync-all`
outcome: `slug`, `dry_run`, `overrode`, `derived`, `exported`, `skipped`, `would_sync`,
`error`, `published`; `labels()` gives `overrode`, `derived`, `exported` and
`skipped: no chrome (...)` (any together), `unchanged` alone, `would-sync` on a dry run,
or `failed`.

## Architecture at a Glance

- **Deck** — ten verbs, none of them reaching Claude Design or claude.ai: publish /
  exports / sync-all / qa / hand-merge / record-publish / currency / pptx-spec /
  pptx-fill / pptx-native
  [SRC:src/pyforge/herald/cli.py:L230-L424].
- **Refresh run** — `sync_all`: refresh, then derive, per deck, each through an
  injectable seam whose real implementation shells a pixi task in `pyforge-guild`
  (spec-pyforge-herald:CAP-51) [SRC:src/pyforge/herald/sync_all.py:L1-L16].
- **Derive path** — `select_exporter` routes a deck to its `.potx` template fill or to
  `deck-export` [AST:src/pyforge/herald/deck_pipeline.py:L222].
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
herald deck pptx-spec [--template PATH] [-o PATH]
herald deck pptx-fill <content_plan> [--template PATH] -o PATH
herald deck pptx-native <slug> [--repo-root PATH]
herald progress|success|notice|scheduler …
```

Parser `prog` is `herald` [SRC:src/pyforge/herald/cli.py:L211]. The deck group's help
lists its verbs from the parser, `manage decks (publish/exports/sync-all/qa/hand-merge/record-publish/currency/pptx-spec/pptx-fill/pptx-native)`
[SRC:src/pyforge/herald/cli.py:L420-L424].

Every verb that takes `--json` also takes `--format {text,json}`, and `--format json`
is `--json`: the parser gains the twin spelling once it is built (pyforge-core's
`align_json_options`, Story 144.1) [SRC:src/pyforge/herald/cli.py:L718].

<!-- [MANUAL:api-notes] -->
<!-- Add custom notes here. This section is preserved during skill updates. -->
<!-- [/MANUAL:api-notes] -->

## Full API Reference

The 7 functions, as the source declares them, for reading the code. Other stations
and `src/platform/` do not import them: the CLI is the contract (§ *Usage*).

### `cli.py`

- `main(argv: list[str] | None = None) -> int` — the `herald` console-script entry;
  returns the exit code: argparse's own (`0` for `--help`/`--version`, `2` for a usage
  error), `1` when no command is given, `130` on a `KeyboardInterrupt`, else the verb's.
  [AST:src/pyforge/herald/cli.py:L722]
- `dispatch(operation: Callable[[], None], *, json_output: bool = False) -> int` — runs
  `operation`; on a `HeraldError` writes one line to stderr (one JSON object when
  `json_output`) and returns `exit_code_for`'s code, else `0`.
  [AST:src/pyforge/herald/cli.py:L1703]

### `deck_pipeline.py`

- `skipped_targets(output: str) -> tuple[str, ...]` — the export targets a `deck-export`
  run skipped for want of the pinned headless shell (its `derive-skipped: no chrome
  (<target>)` lines), in the order it reported them.
  [AST:src/pyforge/herald/deck_pipeline.py:L44]
- `select_exporter(slug: str, repo_root: Path, *, force: bool = False) -> DeckExporter` —
  `PptxTemplateExporter` when the deck README declares a `.potx` template, else
  `PixiDeckExporter`; `force` re-exports every target whatever its stamp says.
  [AST:src/pyforge/herald/deck_pipeline.py:L222]

### `errors.py`

- `exit_code_for(error: HeraldError) -> int` — `2` for `DeckUsageError`, `1` for any
  other `HeraldError`. [AST:src/pyforge/herald/errors.py:L114]

### `sync_all.py`

- `deck_slugs(repo_root: Path) -> list[str]` — every deck `sync-all` runs over without
  `--slug`, sorted: each `presentations/<slug>/` directory carrying a `README.md`,
  except a name starting with `_` or `.`; `[]` when `presentations/` is absent.
  [AST:src/pyforge/herald/sync_all.py:L286]
- `sync_all(*, slug: str | None = None, repo_root: Path, dry_run: bool = False, facts_refresher: FactsRefresher | None = None, deriver: DeckDeriver | None = None) -> SyncAllReport`
  — refresh then derive for every deck, or just `slug`; a `slug` naming no directory
  under `presentations/` raises `HeraldError`, and any other `HeraldError` is recorded
  on that deck's report while every other deck still runs. `dry_run` calls neither
  seam. [AST:src/pyforge/herald/sync_all.py:L342]

## Full Type Definitions

The 20 classes. A dataclass line lists its fields; a Protocol or class line its one
method or what it runs.

### `deck_pipeline.py`

- `@runtime_checkable class DeckExporter(Protocol)` — the `deck-export` seam:
  `export(self, *, slug: str, repo_root: Path) -> None`.
  [AST:src/pyforge/herald/deck_pipeline.py:L51]
- `class PixiDeckExporter` — the real `DeckExporter`:
  `pixi run -e pyforge-guild deck-export <slug>` in `repo_root`, one bounded subprocess,
  with `--force` when `force`; after a run, `skipped` names the targets
  `skipped_targets` read from its output.
  [AST:src/pyforge/herald/deck_pipeline.py:L62]
- `class PptxTemplateExporter` — fills the deck's `.potx` template for the deck PPTX
  target only; the HTML and infographic PPTX targets still derive through `deck-export`.
  [AST:src/pyforge/herald/deck_pipeline.py:L157]

### `errors.py`

Exit codes follow `_EXIT_BY_ERROR` [SRC:src/pyforge/herald/errors.py:L106]: `1`
unless a line says otherwise.

- `class HeraldError(PyforgeError)` — root of every error herald raises deliberately.
  [AST:src/pyforge/herald/errors.py:L24]
- `class OperatorAuthorizationError(HeraldError)` — a write that needs the operator
  role (`progress --update`; `success publish`; `notice author`, `publish`, `close`
  and `archive`) ran without a verified `operator` role, or with no auth context.
  [AST:src/pyforge/herald/errors.py:L33]
  [SRC:src/pyforge/herald/cli.py:L1151] [SRC:src/pyforge/herald/cli.py:L1342]
  [SRC:src/pyforge/herald/cli.py:L1491-L1603]
- `class InvalidDateRangeError(HeraldError)` — `--date-range` did not parse as
  `<start>..<end>`. [AST:src/pyforge/herald/errors.py:L45]
- `class EvidenceLinkError(HeraldError)` — a publish-time evidence link is unreachable
  or answered outside 200-299. [AST:src/pyforge/herald/errors.py:L55]
- `class ClaimNotFoundError(HeraldError)` — a `success` subcommand named a claim id the
  claims store does not hold. [AST:src/pyforge/herald/errors.py:L63]
- `class ClaimStateError(HeraldError)` — `success publish` on a claim that is not
  `draft`. [AST:src/pyforge/herald/errors.py:L70]
- `class DeckPublishError(HeraldError)` — `deck publish` / `deck exports` could not
  reach the store. [AST:src/pyforge/herald/errors.py:L76]
- `class DeckUsageError(HeraldError)` — a `deck publish` / `deck exports` usage problem,
  such as an unknown slug; exit `2`. [AST:src/pyforge/herald/errors.py:L80]
- `class PptxTemplateError(HeraldError)` — the `--template` path of `pptx-spec` or
  `pptx-fill` does not exist, or does not open as a `.pptx`/`.potx`.
  [AST:src/pyforge/herald/errors.py:L84]
- `class InvalidContentPlanError(HeraldError)` — `pptx-fill`'s `content_plan.json` is
  malformed, names a layout or placeholder idx the template lacks, gives a placeholder
  a value that is neither a string nor a list of strings, or carries an invalid
  `shapes` entry (not a JSON array, an entry that is not an object, unknown `type`,
  missing or malformed field, non-positive geometry); raised before any file is
  written. [AST:src/pyforge/herald/errors.py:L91]

### `sync_all.py`

- `@dataclass(frozen=True) class DeriveResult` — what one deck's derive changed:
  `derived: bool = False` (the Infographic Deck), `exported: bool = False` (an export),
  `skipped: tuple[str, ...] = ()` (steps with no pinned headless shell).
  [AST:src/pyforge/herald/sync_all.py:L89]
- `@dataclass(frozen=True) class DeckSyncReport` — one deck's outcome: `slug: str`,
  `dry_run: bool = False`, `overrode: int = 0` (literals the refresh overrode),
  `derived: bool = False`, `would_sync: bool = False`, `error: str | None = None`,
  `exported: bool = False`, `skipped: tuple[str, ...] = ()`, `published` (the artifacts
  `published.json` records); `unchanged` property and `labels() -> tuple[str, ...]`.
  [AST:src/pyforge/herald/sync_all.py:L100]
- `@dataclass(frozen=True) class SyncAllReport` — the whole run:
  `decks: tuple[DeckSyncReport, ...]`, in slug order.
  [AST:src/pyforge/herald/sync_all.py:L146]
- `@runtime_checkable class FactsRefresher(Protocol)` — the refresh seam:
  `refresh(self, *, slug: str, repo_root: Path) -> int`, the count of literals
  overridden. [AST:src/pyforge/herald/sync_all.py:L156]
- `@runtime_checkable class DeckDeriver(Protocol)` — the derive seam:
  `derive(self, *, slug: str, repo_root: Path, steps: frozenset[str] | None = None) -> DeriveResult | bool`,
  every step or only the named stale ones (`trio`, `html`, `infographic-pptx`,
  `deck-pptx`); a bare `bool` reads as `derived`. [AST:src/pyforge/herald/sync_all.py:L165]
- `class PixiFactsRefresher` — the real `FactsRefresher`:
  `pixi run -e pyforge-guild deck-facts <slug> --refresh`, skipped (`0`) for a deck
  with no `facts.yaml`. [AST:src/pyforge/herald/sync_all.py:L192]
- `class PixiDeckDeriver` — the real `DeckDeriver`: `deck-trio <slug> --deck` when the
  deck has a poster, then `select_exporter(...).export(...)`, each only when `steps`
  names it; `derived` when `deck-trio` wrote a file, `exported` when the export set's
  fingerprint moved; `force` passes `--force` (the flag-off fallback).
  [AST:src/pyforge/herald/sync_all.py:L216]
