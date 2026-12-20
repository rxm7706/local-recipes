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
`src/shared/packages/pyforge-herald`, read as it stands on `0502d09f65`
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

**Sync-all** (`herald deck sync-all [--slug SLUG] [--repo-root PATH] [--dry-run]`)
[SRC:src/pyforge/herald/cli.py:L268-L290]: refresh then derive, in order, for every
deck under `presentations/` or one `--slug` (spec-pyforge-herald:CAP-36). Without
`--slug` it runs over each `presentations/<slug>/` directory that carries a
`README.md`, except a name starting with `_` or `.` [AST:src/pyforge/herald/sync_all.py:L310].
Per deck, **refresh** runs `pixi run -e pyforge-guild deck-facts <slug> --refresh`,
skipped for a deck with no `facts.yaml` [AST:src/pyforge/herald/sync_all.py:L200], and
**derive** runs `deck-trio <slug> --deck` when the deck has a poster under
`project/`, then the deck's exporter [AST:src/pyforge/herald/sync_all.py:L240]. With
`pyforge.herald.deck_refresh` on (spec-pyforge-herald:CAP-66), derive runs only the
stale steps -- a derived file whose `<file>.stamp.json` no longer records its inputs'
hashes and the tool versions -- so a second run on unchanged inputs writes nothing and
re-exports no pptx; off, every step runs on every run (`--force`)
[SRC:src/pyforge/herald/sync_all.py:L18-L29]. It prints one line per deck,
`<slug>: <labels>`, the labels `overrode`, `derived`, `exported`,
`skipped: no chrome (<steps>)` or `unchanged`, or `failed` followed by an indented
`error:` line, and, with the flag on, one `published:` line per artifact the deck's
`published.json` records; `--dry-run` runs neither step, writes nothing and prints
`would-sync` for each deck (`would-sync (facts)` when only its marked facts would move, read
from `deck-facts <slug> --check`; or `unchanged` for a current one with the flag on)
[SRC:src/pyforge/herald/cli.py:L929-L956] [AST:src/pyforge/herald/sync_all.py:L99].
It has no pull, push or publish leg [SRC:src/pyforge/herald/sync_all.py:L31-L34]. One
deck's failure is recorded on that deck's line and the run still exits `0`: the
command reports the fleet, it does not gate it. Only an unknown `--slug` (no
`presentations/<slug>/`) is an error, exit `1` [SRC:src/pyforge/herald/sync_all.py:L36-L49].

**QA** (`herald deck qa <slug> [--repo-root PATH]`) [SRC:src/pyforge/herald/cli.py:L291-L301]:
runs the visual-QA gates against a deck already on disk and prints the report as one
JSON object (spec-pyforge-herald:CAP-26..CAP-28); a gate's findings and errors are in
the report, not in the exit code [SRC:src/pyforge/herald/cli.py:L1014-L1026].

**Currency** (`herald deck currency [--deck SLUG ...] [--root PATH] [--json] [--format {text,json}]`)
[SRC:src/pyforge/herald/cli.py:L341-L364]: judges every deck and herald's docs pages for
structural drift; `--deck` (repeatable) narrows it, and `--deck herald-docs` names
herald's docs pages. It runs `scripts/deck_currency.py` once with this interpreter,
adds nothing to its judgement, and lets its report reach the terminal unchanged
[SRC:src/pyforge/herald/currency.py:L1-L19]. The script is the one in the checkout at
or above the working directory, else the one under `--root`, and `--root` defaults to
that checkout [AST:src/pyforge/herald/currency.py:L53]. It exits with the script's own
code, `0` on a `current` or `drifted` verdict and `2` when the check cannot run
[SRC:src/pyforge/herald/currency.py:L38-L40]; a script that cannot be found or started,
or that exits with any other code (an interpreter without PyYAML, a crash before its
own error handling), is a `HeraldError`, exit `1` (spec-pyforge-herald:CAP-66)
[AST:src/pyforge/herald/currency.py:L77] [SRC:src/pyforge/herald/cli.py:L1029-L1047]. A
`drifted` verdict is exit `0`: read `verdict` and `findings` in the report. The check
judges structural drift only and is never a pull-request gate; doctor judges it.

**History** (`herald deck history <slug> [--kind poster|deck|summary|infographic-deck|marp|pptx|all] [--repo-root PATH] [--json] [--format {text,json}]`,
and `herald deck history <slug> --at COMMIT --out DIR [--kind KIND] [--json]`)
[SRC:src/pyforge/herald/cli.py:L365-L395] [SRC:src/pyforge/herald/cli.py:L1050-L1086]: behind
`pyforge.herald.deck_history` (spec-pyforge-herald:CAP-67), lists every commit that changed
each of a deck's tracked outputs, newest first, or writes the outputs as they were at one
commit, bytes unchanged. Git is the history: no older version is copied into the tracked
tree, and herald reaches git only through the kernel's one process seam,
`pyforge.core.process` (never a subprocess of its own)
[SRC:src/pyforge/herald/history.py:L1-L6] [SRC:src/pyforge/herald/history.py:L63-L69]. A
deck's outputs are the files of `presentations/<slug>/` of six kinds
[AST:src/pyforge/herald/history.py:L145]: `poster` (`project/<Persona> Infographic standalone.html`),
`summary` (`project/* - Executive Summary.dc.html`), `infographic-deck`
(`project/* - Infographic Deck.dc.html`), `deck` (every other `project/*.dc.html`, the
deck's named prototypes), `marp` (`src/marp/*.md` and the standalone `src/marp/*.html`)
and `pptx` (`src/pptx/*.pptx`); stamps (`*.stamp.json`) are not outputs
[SRC:src/pyforge/herald/history.py:L8-L13]. The listing follows a rename while the file
stays the same output, gathers every earlier dated file (`<stem>-YYYY-MM-DD.<ext>`) of one
folder, stem and extension into one output, and lists an output the deck no longer tracks
with `tracked: false`; each version is a commit's short and full sha, its date
(`YYYY-MM-DD`), its subject and the output's path at that commit, and a commit that
deleted the file is not a version [SRC:src/pyforge/herald/history.py:L14-L23]
[AST:src/pyforge/herald/history.py:L259]. It prints `<kind>  <sha>  <date>  <path>  <subject>`
per version (`<slug>: no <kind> output in git`, exit `0`, when there is none), or
`{"slug", "kind", "outputs": [{"kind", "path", "tracked", "versions": [{"sha", "commit", "date", "subject", "path"}]}]}`
with `--json` [SRC:src/pyforge/herald/cli.py:L1075-L1084]. `--at COMMIT --out DIR` writes
each output of the kind that the deck folder held at that commit into `DIR` (created when
absent) under its own file name, as `git cat-file blob` gives it, and prints
`<slug>: wrote <file> (<path> at <sha>, <n> bytes)` per file, or
`{"slug", "kind", "commit", "written": [{"path", "file", "bytes"}]}` with `--json`
[AST:src/pyforge/herald/history.py:L317] [SRC:src/pyforge/herald/cli.py:L1066-L1074].
Exit `2`: the flag `pyforge.herald.deck_history` off; and, as a `DeckUsageError`, an
unknown slug, a commit git cannot resolve [AST:src/pyforge/herald/history.py:L308], an
`--out` that is `presentations/` or inside it, or a file [SRC:src/pyforge/herald/history.py:L296-L305],
a kind with no output at that commit, two outputs that share a file name (pass `--kind`),
and `--at` without `--out` (or `--out` without `--at`)
[SRC:src/pyforge/herald/cli.py:L1056-L1065]. Exit `1`: git fails (it cannot be started, or
a git command exits non-zero), a `HeraldError` [SRC:src/pyforge/herald/history.py:L194-L206].
`deck_history_enabled` reads the same flag, and `pages_env` exports it to the site build as
`PYFORGE_DECK_HISTORY`, its fourth build flag, for each infographic's History pages
[AST:src/pyforge/herald/history.py:L48] [SRC:src/pyforge/herald/pages_env.py:L28-L33].

**The hand merge** (`herald deck hand-merge <slug> [--fetched DIR] [--json]` and
`herald deck record-publish <slug> --artifact NAME --source PATH --url URL --version ID`)
[SRC:src/pyforge/herald/cli.py:L302-L340]: behind `pyforge.herald.deck_refresh`, they read
and write `presentations/<slug>/published.json`, the url and last-published version id
of each artifact the operator published, and never call claude.ai: publishing a deck
source as a Claude artifact, and reading one back, is the operator's act
[SRC:src/pyforge/herald/published.py:L1-L8]. Both check the slug first: one real
directory directly under `presentations/`, named with lowercase letters, digits and `-`;
any other name (`..`, a `/`, an empty or padded one), a deck directory that is a symbolic
link or resolves outside `presentations/`, or an unknown deck is a `DeckUsageError`,
exit `2`, so nothing outside `presentations/<slug>/` (and the fetched directory) is read
or written [AST:src/pyforge/herald/published.py:L96]
[SRC:src/pyforge/herald/published.py:L124-L137]. `hand-merge` names each recorded artifact
`unchanged` (the fetched copy's sha256 is the recorded one), `edited` (with a unified
diff from the repository source to the fetched copy, cut at 400 lines) or
`not-fetched`, given the files an operator session saved as `<DIR>/<name><source suffix>`
(and the version id it read in `<DIR>/<name>.version`); with no `--fetched`, every
artifact is `not-fetched`; a recorded source outside the deck is a `HeraldError`, exit
`1` [AST:src/pyforge/herald/published.py:L276]. It prints
`<slug>: <name> <state> since version <id>[, fetched at version <id>] (<url>)` per
artifact, then any diff, or `{"slug", "artifacts": [...]}` with `--json`
[SRC:src/pyforge/herald/cli.py:L968-L993]. `record-publish` replaces (or adds) the
artifact's row with the source's current sha256 and prints
`<slug>: recorded <name> version <id> (<url>) from <source>`; a source outside
`presentations/<slug>/` or missing, an artifact name outside `[a-z0-9][a-z0-9-]*`
[AST:src/pyforge/herald/published.py:L108], or a version id outside
`[A-Za-z0-9][A-Za-z0-9._:-]{0,127}` (whitespace and control characters included)
[AST:src/pyforge/herald/published.py:L144] is a `DeckUsageError`, exit `2`
[AST:src/pyforge/herald/published.py:L241] [SRC:src/pyforge/herald/cli.py:L996-L1011].
`published.json` is tracked in a public repository, so `--url` must be a plain artifact
link, `https://claude.ai/<path>` with a path of letters, digits and `. _ ~ - /`, and is
written exactly as given: a query string or a fragment (where a share token could
ride), credentials, a port, another scheme or host, an empty path or a `//` in it, or
any whitespace or control character anywhere in the text, surrounding ones included,
is a `DeckUsageError` naming what is wrong, exit `2`, and nothing is written
[AST:src/pyforge/herald/published.py:L203] [SRC:src/pyforge/herald/published.py:L18-L23]
[SRC:src/pyforge/herald/cli.py:L333].

**`published.json`** [SRC:src/pyforge/herald/published.py:L9-L23] -- one row per
published artifact, all strings:

```json
{"artifacts": [{"name": "poster",
                "source": "presentations/<slug>/project/<Persona> Infographic standalone.html",
                "url": "https://claude.ai/...", "version": "<version id>",
                "sha256": "<hex>"}]}
```

`name`, `source`, `url` and `version` are required and non-empty, `name` is lowercase
letters, digits and `-` and appears once, and `sha256` (the hash of the bytes published)
is optional; a file of any other shape, or a row that breaks one of these, is a
`HeraldError` (exit `1`) naming the file and the field
[SRC:src/pyforge/herald/published.py:L57-L64] [AST:src/pyforge/herald/published.py:L156].
`record-publish` writes the rows sorted by name, atomically [AST:src/pyforge/herald/published.py:L241].

**The refresh run's derive plan** (`refresh.py`, spec-pyforge-herald:CAP-66, CAP-33,
CAP-36, CAP-55) [SRC:src/pyforge/herald/refresh.py:L1-L36]: one module holds it, so
`scripts/deck_trio.py` and `scripts/deck_export.py`, which stamp what they derive, and
`sync-all`, which skips a step whose every target is current, read the same plan.

- **The input-hash stamp.** Each derived file carries `<file>.stamp.json` beside it,
  `{"inputs": {"<repo path>": "<sha256>", ...}, "tools": {"<tool>": "<version>", ...}}`
  and nothing else. It names no commit, etag, time or working-tree state, so a derive on
  unchanged inputs and tools writes nothing [SRC:src/pyforge/herald/stamps.py:L1-L16].
  A stamp never writes `uncommitted`: one written before herald's adversarial review of
  2026-11-28 may still carry it, still reads, and loses it at its next write
  [SRC:src/pyforge/herald/stamps.py:L16-L20]. A target is current when the newest
  file of its kind is the one a derive would write, every input exists, and its stamp
  records the inputs' current hashes and these tools [AST:src/pyforge/herald/refresh.py:L363].
- **The targets and their inputs.** A target's inputs are every tracked file whose bytes
  change its bytes [SRC:src/pyforge/herald/refresh.py:L17-L21]. `trio` (the Infographic
  Deck `<Persona> - Infographic Deck.dc.html`) is made from the deck's one
  `project/<Persona> Infographic standalone.html` poster and the bundled fonts, plus the
  deck folder's `support.js` and `deck-stage.js`, each when the deck ships it
  [AST:src/pyforge/herald/refresh.py:L266] [SRC:src/pyforge/herald/refresh.py:L60-L66];
  `html` and `infographic-pptx` from the newest
  `src/marp/<slug>-infographic-<YYYY-MM-DD>.md` and the bundled fonts, and `deck-pptx`
  from the newest `src/marp/<slug>-deck-<YYYY-MM-DD>.md` and the bundled fonts, or, on a
  deck whose README registers a `.potx`, from that template and `src/content_plan.json`
  [AST:src/pyforge/herald/refresh.py:L310] [AST:src/pyforge/herald/refresh.py:L281].
  The bundled fonts, as inputs, are every `fonts.json` on disk and every face file the
  derive inlines from them [AST:src/pyforge/herald/refresh.py:L233]. `stale_steps` names
  the steps whose targets are not current, judging each target against its own tools
  [AST:src/pyforge/herald/refresh.py:L374].
- **The tools.** The first 16 hex digits of the deriving script's sha256 (`absent` when
  it is not in the tree) and each conda package's version (`absent` when not installed),
  read from the `conda-meta` records of `.pixi/envs/pyforge-guild` -- installed from the
  pixi lock, never probed from the host -- and, in place of the `pyforge-herald` version
  (a constant that does not move when the code does), the first 16 hex digits of the
  sha256 of each herald module that rewrites the target's bytes, as installed, keyed
  `pyforge.herald.<module>` [AST:src/pyforge/herald/refresh.py:L146]
  [AST:src/pyforge/herald/refresh.py:L139] [SRC:src/pyforge/herald/refresh.py:L22-L27].
  `target_tools` picks a target's set [AST:src/pyforge/herald/refresh.py:L191]: the trio
  (`deck`) stamps `deck_trio.py`, `playwright-python`, `playwright-chromium-headless-shell`
  and `pyforge.herald.refresh`; `html` stamps `deck_export.py`, `marp-cli`, the same
  shell, `pyforge.herald.refresh` and `pyforge.herald.twins`; each pptx stamps
  `deck_export.py`, `marp-cli`, the shell and `pyforge.herald.refresh`
  [SRC:src/pyforge/herald/refresh.py:L68-L79].
- **The pinned headless shell.** The browser is the Playwright headless shell the lock
  installs into the Guild environment (`playwright-chromium-headless-shell`), found
  through that package's own `conda-meta` file list, never a system Chrome; absent, a
  derive that needs it reports `derive-skipped: no chrome` and the run goes on
  [SRC:src/pyforge/herald/refresh.py:L28-L31] [AST:src/pyforge/herald/refresh.py:L125].
- **The bundled fonts.** The derive serves one `@font-face` block, each face inlined as
  a `data:` URI, from `presentations/_design-systems/*/fonts/fonts.json` (a list of
  `{"family", "file"[, "weight", "style"]}` objects, `file` relative to it; `.woff2`,
  `.woff`, `.ttf`, `.otf`), and fetches no remote font; with no bundled set on disk
  the browser falls back to its own [SRC:src/pyforge/herald/refresh.py:L32-L35]
  [AST:src/pyforge/herald/refresh.py:L240].

**Publish** (`herald deck publish <slug> [--repo-root PATH] [--dry-run]`)
[SRC:src/pyforge/herald/cli.py:L233-L249]: uploads each current export of a deck to
object storage (spec-pyforge-herald:CAP-54, CAP-55, behind `pyforge.herald.deck_publish`),
and the HTML twins too when `pyforge.herald.deck_viewer` is on; `--dry-run` prints what
would upload and writes nothing to the store. It prints
`publish <slug>: <n> object(s) uploaded, <m> unchanged; manifest …` (`would upload`
under `--dry-run`). An unknown slug is a `DeckUsageError` (exit `2`); object storage
that is not configured (`OBJECT_STORAGE_*`) or cannot be reached is a
`DeckPublishError` (exit `1`), and `deck exports` shares both
[SRC:src/pyforge/herald/cli.py:L852-L898].

**Exports** (`herald deck exports <slug> [--repo-root PATH] [--json] [--format {text,json}]`)
[SRC:src/pyforge/herald/cli.py:L250-L267]: reads a deck's published export records from
the store and prints them as JSON (spec-pyforge-herald:CAP-54, behind
`pyforge.herald.deck_publish`). `--json` (or `--format json`) is bracketed in `--help`
but required today: without it (`--format text` included) the verb exits `2`, and so
does an unknown slug once the store is reachable [SRC:src/pyforge/herald/cli.py:L901-L926].

**The PowerPoint verbs**: `pptx-spec [--template PATH] [-o PATH]` parses a
`.pptx`/`.potx` template into `spec.json` (its layouts and placeholders), printed to
stdout or written with `-o` [SRC:src/pyforge/herald/cli.py:L396-L413]
[SRC:src/pyforge/herald/cli.py:L1089-L1103]; `pptx-fill <content_plan> [--template PATH] -o PATH`
fills a `content_plan.json` into a template, producing an editable `.pptx`
(spec-pyforge-herald:CAP-40, CAP-41) [SRC:src/pyforge/herald/cli.py:L414-L435]
[SRC:src/pyforge/herald/cli.py:L1106-L1118]. Both default to PyForge's bundled template.
`pptx-native <slug> [--repo-root PATH]` exports the deck's current Marp source as a
native editable `.pptx` (spec-pyforge-herald:CAP-57, behind
`pyforge.herald.deck_export_native`) [SRC:src/pyforge/herald/cli.py:L436-L451]
[SRC:src/pyforge/herald/cli.py:L1130-L1140].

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

## Full API Reference

The 46 functions, as the source declares them, for reading the code. Other stations
and `src/platform/` do not import them: the CLI is the contract (§ *Usage*).

### `cli.py`

- `main(argv: list[str] | None = None) -> int` — the `herald` console-script entry;
  returns the exit code: argparse's own (`0` for `--help`/`--version`, `2` for a usage
  error), `1` when no command is given, `130` on a `KeyboardInterrupt`, else the verb's.
  [AST:src/pyforge/herald/cli.py:L754]
- `dispatch(operation: Callable[[], None], *, json_output: bool = False) -> int` — runs
  `operation`; on a `HeraldError` writes one line to stderr (one JSON object when
  `json_output`) and returns `exit_code_for`'s code, else `0`.
  [AST:src/pyforge/herald/cli.py:L1776]

### `currency.py`

`SCRIPT_REL` is `scripts/deck_currency.py` [SRC:src/pyforge/herald/currency.py:L35];
`PASSED_THROUGH` is `{0, 2}`, the script's own codes [SRC:src/pyforge/herald/currency.py:L38-L40].

- `find_checkout(start: Path) -> Path | None` — the nearest directory at or above
  `start` that holds `scripts/deck_currency.py`, or `None`.
  [AST:src/pyforge/herald/currency.py:L43]
- `resolve(root: Path | None, *, cwd: Path) -> tuple[Path, Path]` — `(script, root)` for
  one run: the script from the checkout at or above `cwd`, else from `root`, and `root`
  defaulting to that checkout; raises `HeraldError` when neither holds the script.
  [AST:src/pyforge/herald/currency.py:L53]
- `argv(script: Path, root: Path, *, json_output: bool, decks: Sequence[str]) -> list[str]`
  — the one command run: this interpreter, the script, `--root <root>`, `--json` when
  asked, and `--deck <slug>` per deck. [AST:src/pyforge/herald/currency.py:L67]
- `run(root: Path | None, *, cwd: Path, json_output: bool = False, decks: Sequence[str] = ()) -> int`
  — runs the check once with its output going straight to this process's, and returns
  its exit code (`0` or `2`); raises `HeraldError` when the script cannot be found or
  started, or exits outside `PASSED_THROUGH`. [AST:src/pyforge/herald/currency.py:L77]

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

### `history.py`

`KINDS` is `("poster", "deck", "summary", "infographic-deck", "marp", "pptx")`, and
`KIND_CHOICES` adds `all` [SRC:src/pyforge/herald/history.py:L57-L59]; `PROCESS` is the one
process launcher, `pyforge.core.process`'s `PosixProcess`, and `GIT` the argv every git call
starts with (no fsmonitor hook, no signature lines, every path literal)
[SRC:src/pyforge/herald/history.py:L63-L69].

- `deck_history_enabled(*, flags_path: Path | str | None = None) -> bool` — whether
  `pyforge.herald.deck_history` is on (default off); the Pages build reads it as
  `PYFORGE_DECK_HISTORY`. [AST:src/pyforge/herald/history.py:L48]
- `kinds_for(kind: str) -> tuple[str, ...]` — the output kinds `kind` names: one kind, or
  every kind for `all`; any other value is a `DeckUsageError`.
  [AST:src/pyforge/herald/history.py:L136]
- `kind_of(path: str, deck_rel: str) -> str | None` — the output kind of the repository
  path `path` in the deck folder `deck_rel`, or `None` (a stamp, or any other file).
  [AST:src/pyforge/herald/history.py:L145]
- `series_key(path: str) -> str` — what makes two paths one output: a dated file's
  folder, stem and extension (`<folder>/<stem>-YYYY-MM-DD<ext>`), else the path itself.
  [AST:src/pyforge/herald/history.py:L172]
- `same_output(candidate: str, path: str, deck_rel: str) -> bool` — whether
  `git log --follow` still follows `path`'s output at `candidate`: a dated output keeps
  its folder, stem and extension, any other stays the same kind in the deck folder; a
  follow that crosses to another kind, stem or deck stops there.
  [AST:src/pyforge/herald/history.py:L181]
- `deck_history(repo_root: Path, slug: str, *, kind: str = ALL) -> DeckHistory` — every
  version git holds of the deck's outputs of `kind`: each output `HEAD` tracks, read with
  `git log --follow`, then every other version one `git log` over the deck folder names
  (earlier dated files, outputs no longer tracked), newest first; outputs with no version
  are left out. `DeckUsageError` for an unknown slug or a deck outside a git checkout.
  [AST:src/pyforge/herald/history.py:L259]
- `resolve_commit(top: Path, commit: str) -> str` — `commit`'s full sha, or
  `DeckUsageError` when git cannot resolve it to a commit.
  [AST:src/pyforge/herald/history.py:L308]
- `write_at(repo_root: Path, slug: str, commit: str, out: Path, *, kind: str = ALL) -> tuple[str, list[Written]]`
  — writes each output of `kind` the deck folder held at `commit` into `out`, under its
  own file name, byte for byte, and returns the commit's full sha and what was written;
  `DeckUsageError` for an `out` inside `presentations/` (or a file), a commit git cannot
  resolve, a kind with no output at that commit, or two outputs that share a file name.
  [AST:src/pyforge/herald/history.py:L317]

### `published.py`

- `check_slug(slug: str) -> str` — `slug`, when it can name one deck directory directly
  under `presentations/`: lowercase letters, digits and `-` (`[a-z0-9][a-z0-9-]*`);
  anything else (`..`, a `/`, an empty or padded name) is a `DeckUsageError`, never
  joined to a path. [AST:src/pyforge/herald/published.py:L96]
- `check_artifact_name(name: str) -> str` — `name`, when it is lowercase letters, digits
  and `-`, starting with a letter or digit; it names the fetched copy the hand merge
  reads (`<dir>/<name><suffix>`), so anything else is a `DeckUsageError`.
  [AST:src/pyforge/herald/published.py:L108]
- `record_path(repo_root: Path, slug: str) -> Path` — `presentations/<slug>/published.json`,
  the slug checked by `check_slug`. [AST:src/pyforge/herald/published.py:L120]
- `check_version(version: str) -> str` — `version`, when it is a plain version id: a
  letter or digit, then letters, digits and `. _ : -`, at most 128 characters; it is
  written to the tracked `published.json` and echoed to the terminal, so whitespace, a
  control character (an ANSI escape among them) or any other character is a
  `DeckUsageError`. [AST:src/pyforge/herald/published.py:L144]
- `parse_record(text: str, *, where: str) -> tuple[PublishedArtifact, ...]` — the
  artifacts a `published.json` text records; raises `HeraldError` naming `where` and the
  field for invalid JSON, no `artifacts` list, a row that is not an object, a missing or
  empty `name`, `source`, `url` or `version`, a `sha256` that is not a string, a name
  `check_artifact_name` would refuse, or a name given twice.
  [AST:src/pyforge/herald/published.py:L156]
- `read_record(repo_root: Path, slug: str) -> tuple[PublishedArtifact, ...] | None` —
  the deck's recorded artifacts, or `None` when nothing was published yet; an unreadable
  file is a `HeraldError`. [AST:src/pyforge/herald/published.py:L191]
- `check_url(url: str) -> str` — `url`, exactly as validated, when it is a plain artifact
  link (`https://claude.ai/` and a path of letters, digits and `. _ ~ - /`); any
  whitespace or control character anywhere in the text (`urlsplit` would drop a tab, a
  newline or a carriage return before it parses), a query string, a fragment,
  credentials, a port, another scheme or host, an empty path or a `//` in the path is a
  `DeckUsageError` naming what is wrong. [AST:src/pyforge/herald/published.py:L203]
- `record_publish(repo_root: Path, slug: str, *, name: str, source: Path, url: str, version: str) -> PublishedArtifact`
  — records that `source` (repository-relative or absolute, inside the deck) was
  published as `name` at `url`, version `version`, with its current sha256, replacing
  that name's row; `DeckUsageError` for a slug `check_slug` refuses or an unknown deck (a
  deck directory that is a symbolic link or resolves outside `presentations/` included),
  a source outside it or missing, or a name, version or url `check_artifact_name`,
  `check_version` or `check_url` refuses; `HeraldError` when the write fails.
  [AST:src/pyforge/herald/published.py:L241]
- `changes_since(repo_root: Path, slug: str, fetched: Path | None) -> list[ArtifactChange]`
  — each recorded artifact's hand-merge state, given the directory an operator session
  saved the fetched files into (`None`: every artifact is `not-fetched`); the slug and
  deck are checked as `record_publish` checks them (`DeckUsageError`), and a recorded
  source outside the deck is a `HeraldError`: nothing outside `presentations/<slug>/` and
  the fetched directory is read. [AST:src/pyforge/herald/published.py:L276]

### `refresh.py`

- `guild_prefix(repo_root: Path) -> Path` — `.pixi/envs/pyforge-guild`, the environment
  the derive tasks run in. [AST:src/pyforge/herald/refresh.py:L99]
- `conda_version(prefix: Path, package: str) -> str` — the package's installed version
  in `prefix`, or `absent`. [AST:src/pyforge/herald/refresh.py:L118]
- `headless_shell(prefix: Path) -> Path | None` — the pinned
  `playwright-chromium-headless-shell` binary (`chrome-headless-shell`) installed in
  `prefix`, read from that package's `conda-meta` file list, or `None`.
  [AST:src/pyforge/herald/refresh.py:L125]
- `module_digest(module: str) -> str` — the first 16 hex digits of the sha256 of this
  package's `<module>.py` as installed, or `absent` when there is no such file: the code
  that ran, where the package version is a constant.
  [AST:src/pyforge/herald/refresh.py:L139]
- `tool_versions(repo_root: Path, *, script: str | None, packages: Sequence[str], prefix: Path | None = None, modules: Sequence[str] | None = None) -> dict[str, str]`
  — the tools a derive ran with (§ *Quick Start*, the derive plan): the script's hash,
  each package's version in `prefix` (default: the Guild environment), and the
  `pyforge-herald` version when `modules` is `None`, else `module_digest` of each named
  module, keyed `pyforge.herald.<module>`. [AST:src/pyforge/herald/refresh.py:L146]
- `trio_tools(repo_root: Path) -> dict[str, str]` — `tool_versions` for `deck_trio.py`,
  `TRIO_PACKAGES` and `TRIO_MODULES`: the Infographic Deck's tools.
  [AST:src/pyforge/herald/refresh.py:L176]
- `html_tools(repo_root: Path) -> dict[str, str]` — `tool_versions` for `deck_export.py`,
  `EXPORT_PACKAGES` and `HTML_MODULES`: the Marp standalone HTML's tools.
  [AST:src/pyforge/herald/refresh.py:L181]
- `export_tools(repo_root: Path) -> dict[str, str]` — `tool_versions` for `deck_export.py`,
  `EXPORT_PACKAGES` and `PPTX_MODULES`: a pptx's tools.
  [AST:src/pyforge/herald/refresh.py:L186]
- `target_tools(repo_root: Path, name: str) -> dict[str, str]` — the tools a target of
  kind `name` is stamped with: `trio_tools` for `deck`, `html_tools` for `html`, else
  `export_tools`. [AST:src/pyforge/herald/refresh.py:L191]
- `bundled_font_inputs(repo_root: Path) -> tuple[Path, ...]` — the bundled fonts as stamp
  inputs: every `fonts.json` on disk, then every face file `bundled_font_css` inlines
  from them. [AST:src/pyforge/herald/refresh.py:L233]
- `bundled_font_css(repo_root: Path) -> str` — the `@font-face` rules for every bundled
  face, each inlined as a `data:` URI (weight `400` and style `normal` unless the
  manifest says otherwise); `""` with no bundled set. [AST:src/pyforge/herald/refresh.py:L240]
- `poster(repo_root: Path, slug: str) -> Path | None` — the deck's one
  `project/* Infographic standalone.html`, or `None` when absent or ambiguous.
  [AST:src/pyforge/herald/refresh.py:L260]
- `trio_target(repo_root: Path, slug: str) -> Target | None` — the Infographic Deck
  target, its inputs the poster, the bundled fonts and the deck folder's `support.js` and
  `deck-stage.js`, each when present; `None` with no poster.
  [AST:src/pyforge/herald/refresh.py:L266]
- `marp_inputs(repo_root: Path, source: Path) -> tuple[Path, ...]` — what a Marp render
  (the HTML or a Marp pptx) is made from: `source` and the bundled fonts, which
  `scripts/deck_export.py` inlines into the offline copy it renders when the source
  imports a remote font. [AST:src/pyforge/herald/refresh.py:L281]
- `newest_dated(directory: Path, prefix: str, suffix: str) -> tuple[Path, str] | None` —
  the newest `<prefix><YYYY-MM-DD><suffix>` file directly under `directory`, with its
  date; an exact, valid date segment only. [AST:src/pyforge/herald/refresh.py:L288]
- `export_targets(repo_root: Path, slug: str) -> list[Target]` — the `html` and
  `infographic-pptx` targets (from the newest infographic source and the bundled fonts)
  and the `deck-pptx` target (from the newest deck source and the bundled fonts, or a
  registered `.potx` and `src/content_plan.json`) a deck derives, each with its inputs.
  [AST:src/pyforge/herald/refresh.py:L310]
- `target_current(repo_root: Path, target: Target, tools: Mapping[str, str]) -> bool` —
  whether `target` needs no derive; a missing input is never current.
  [AST:src/pyforge/herald/refresh.py:L363]
- `stale_steps(repo_root: Path, slug: str) -> frozenset[str]` — the steps whose targets
  are not current, each judged with its own tools (`trio_tools`, `target_tools`): `trio`
  and each export target's name. [AST:src/pyforge/herald/refresh.py:L374]

### `sync_all.py`

- `deck_slugs(repo_root: Path) -> list[str]` — every deck `sync-all` runs over without
  `--slug`, sorted: each `presentations/<slug>/` directory carrying a `README.md`,
  except a name starting with `_` or `.`; `[]` when `presentations/` is absent.
  [AST:src/pyforge/herald/sync_all.py:L310]
- `sync_all(*, slug: str | None = None, repo_root: Path, dry_run: bool = False, facts_refresher: FactsRefresher | None = None, deriver: DeckDeriver | None = None) -> SyncAllReport`
  — refresh then derive for every deck, or just `slug`; a `slug` naming no directory
  under `presentations/` raises `HeraldError`, and any other `HeraldError` is recorded
  on that deck's report while every other deck still runs. `dry_run` calls neither
  seam. [AST:src/pyforge/herald/sync_all.py:L370]

## Full Type Definitions

The 27 classes. A dataclass line lists its fields; a Protocol or class line its one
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
  [SRC:src/pyforge/herald/cli.py:L1224] [SRC:src/pyforge/herald/cli.py:L1415]
  [SRC:src/pyforge/herald/cli.py:L1564-L1676]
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
  such as an unknown slug, each `deck record-publish` / `deck hand-merge` refusal of a
  slug, deck directory, artifact name, version id or url (`published.py`'s checks), and
  each `deck history` refusal (`history.py`); exit `2`.
  [AST:src/pyforge/herald/errors.py:L80]
- `class PptxTemplateError(HeraldError)` — the `--template` path of `pptx-spec` or
  `pptx-fill` does not exist, or does not open as a `.pptx`/`.potx`.
  [AST:src/pyforge/herald/errors.py:L84]
- `class InvalidContentPlanError(HeraldError)` — `pptx-fill`'s `content_plan.json` is
  malformed, names a layout or placeholder idx the template lacks, gives a placeholder
  a value that is neither a string nor a list of strings, or carries an invalid
  `shapes` entry (not a JSON array, an entry that is not an object, unknown `type`,
  missing or malformed field, non-positive geometry); raised before any file is
  written. [AST:src/pyforge/herald/errors.py:L91]

### `history.py`

- `@dataclass(frozen=True) class Version` — one version of an output: `sha: str` (short),
  `commit: str` (full), `date: str` (`YYYY-MM-DD`), `subject: str`, `path: str` (the
  output's path at that commit), `timestamp: int = 0` (sorting only, not compared or
  printed); `to_dict()`. [AST:src/pyforge/herald/history.py:L76]
- `@dataclass class OutputHistory` — one output of a deck: `kind: str`, `path: str` (the
  path `HEAD` tracks, else the newest path it had), `tracked: bool`,
  `versions: list[Version]` (newest first); `to_dict()`.
  [AST:src/pyforge/herald/history.py:L91]
- `@dataclass(frozen=True) class DeckHistory` — the listing: `slug: str`, `kind: str`,
  `outputs: tuple[OutputHistory, ...]`; `to_dict()` is the `--json` shape.
  [AST:src/pyforge/herald/history.py:L110]
- `@dataclass(frozen=True) class Written` — one output `write_at` wrote: `path: str` (its
  path at the commit), `file: str` (the file written), `bytes: int`; `to_dict()`.
  [AST:src/pyforge/herald/history.py:L122]

### `published.py`

- `@dataclass(frozen=True) class PublishedArtifact` — one published artifact:
  `name: str`, `source: str` (its repository path), `url: str`, `version: str` (the
  last published version id), `sha256: str = ""` (the hash of the bytes published).
  [AST:src/pyforge/herald/published.py:L68]
- `@dataclass(frozen=True) class ArtifactChange` — one artifact's hand-merge state:
  `name: str`, `url: str`, `version: str`, `state: str` (`unchanged`, `edited` or
  `not-fetched`), `fetched_version: str | None = None`, `diff: str = ""`; `to_dict()`.
  [AST:src/pyforge/herald/published.py:L80]

### `refresh.py`

- `@dataclass(frozen=True) class Target` — one derived file of a deck: `name: str`
  (`deck` for the trio, `html`, `infographic-pptx`, `deck-pptx`), `output: Path` (the
  file a derive writes), `current_output: Path | None` (the newest file of its kind on
  disk, the one whose stamp is judged), `inputs: tuple[Path, ...]`.
  [AST:src/pyforge/herald/refresh.py:L86]

### `sync_all.py`

- `@dataclass(frozen=True) class DeriveResult` — what one deck's derive changed:
  `derived: bool = False` (the Infographic Deck), `exported: bool = False` (an export),
  `skipped: tuple[str, ...] = ()` (steps with no pinned headless shell).
  [AST:src/pyforge/herald/sync_all.py:L88]
- `@dataclass(frozen=True) class DeckSyncReport` — one deck's outcome: `slug: str`,
  `dry_run: bool = False`, `overrode: int = 0` (literals the refresh overrode),
  `derived: bool = False`, `would_sync: bool = False`, `error: str | None = None`,
  `exported: bool = False`, `skipped: tuple[str, ...] = ()`, `published` (the artifacts
  `published.json` records); `unchanged` property and `labels() -> tuple[str, ...]`.
  [AST:src/pyforge/herald/sync_all.py:L99]
- `@dataclass(frozen=True) class SyncAllReport` — the whole run:
  `decks: tuple[DeckSyncReport, ...]`, in slug order.
  [AST:src/pyforge/herald/sync_all.py:L148]
- `@runtime_checkable class FactsRefresher(Protocol)` — the refresh seam:
  `refresh(self, *, slug: str, repo_root: Path) -> int`, the count of literals
  overridden. [AST:src/pyforge/herald/sync_all.py:L158]
- `@runtime_checkable class DeckDeriver(Protocol)` — the derive seam:
  `derive(self, *, slug: str, repo_root: Path, steps: frozenset[str] | None = None) -> DeriveResult | bool`,
  every step or only the named stale ones (`trio`, `html`, `infographic-pptx`,
  `deck-pptx`); a bare `bool` reads as `derived`. [AST:src/pyforge/herald/sync_all.py:L173]
- `class PixiFactsRefresher` — the real `FactsRefresher`:
  `pixi run -e pyforge-guild deck-facts <slug> --refresh`, skipped (`0`) for a deck
  with no `facts.yaml`. [AST:src/pyforge/herald/sync_all.py:L200]
- `class PixiDeckDeriver` — the real `DeckDeriver`: `deck-trio <slug> --deck` when the
  deck has a poster (a `project/` file ending in `refresh.POSTER_SUFFIX`)
  [SRC:src/pyforge/herald/sync_all.py:L270], then `select_exporter(...).export(...)`,
  each only when `steps` names it; `derived` when `deck-trio` wrote a file, `exported`
  when the export set's fingerprint moved; `force` passes `--force` (the flag-off
  fallback). [AST:src/pyforge/herald/sync_all.py:L240]
