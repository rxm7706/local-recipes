## Full CLI Contracts

Each `scribe` verb as the code and the contract state it: its arguments, what it prints, what it reads and
writes, its flags and exit codes, the staleness rule and the call paths. Quick Start gives the verb list and
its gotchas; § *Usage* gives the exit codes.

**Capture** (`scribe capture`) [SRC:src/pyforge/scribe/cli.py:L142-L260]:
`--type` is `feedback` | `project` | `reference` and `--text` is required unless
`--promote` or `--transcripts` is set. Writes one file under `.agents/memory/<type>/`.
WHILE `pyforge.scribe.gate.bmad_estate` is on, a capture writes only that record;
WHILE it is off, capture also appends its index line under `## Entries` in a hub:
`--hub <name>` names an existing hub, and without it the type's own hub
(`hubs/feedback.md`, `hubs/project.md` or `hubs/reference.md`). An unknown hub exits 2 naming the
hubs that exist, and a hub with no `## Entries` heading exits 2 naming that file, both before any write
[SRC:src/pyforge/scribe/capture.py:L283-L291]. `.agents/memory/MEMORY.md`, which lists the
hubs, is never read or written, and a capture never creates a hub
[SRC:src/pyforge/scribe/capture.py:L3-L10]. `--description` is the rule the hub line states
(and the record's `description`), whitespace collapsed: blank or over 120 characters exits 2
and writes nothing, since a description is never cut [SRC:src/pyforge/scribe/cli.py:L242-L256].
Without it the description is the start of `--text`, at most 120 characters
[SRC:src/pyforge/scribe/capture.py:L141]. Prints `captured: <path>`.

A feedback record ends with one `Enforcement: <tier> — <enforcer>` line, the tier `detector`, `hook` or `prose`: `--enforcement "<tier> — <enforcer>"` writes it (`--` or `-` may stand for the dash), and a feedback record given none gets `Enforcement: prose — <its description>`; a project or reference record has a line only when one is given. A line in `--text` is rewritten to that one form (`-`, `--`, extra spaces or none after the colon become `Enforcement: <tier> — <enforcer>`). An invalid value, two lines, or `--enforcement` beside a line in `--text` exits 2 before any write; a promotion checks every note's line first and one error names each bad note, writing and stubbing nothing.

A `--text` or `--description` that holds a secret-shaped value exits 2 before any write, naming where it
matched (`text` or `description`), the line and the pattern, never the value
[SRC:src/pyforge/scribe/capture.py:L131]. The patterns are steward's declared table (`_SECRET_PATTERNS` in its
`keys.py`, read from source, never copied) and a `password-assignment` pattern; a table that cannot be read
refuses too (exit 2).

`--promote` [SRC:src/pyforge/scribe/cli.py:L263-L302] reads the auto-memory folder of the repository's primary
checkout by default, so it works from any worktree (`--source` overrides it), and classifies each note
`team-relevant`, `personal`, `already-promoted`, `stale`, `receipt` (its description, or most of its lines, says what
merged, landed or closed) or `spent` (a project note whose own text marks its state finished or an in-flight
handoff). Only a `team-relevant` note is proposed; a note whose frontmatter names a `hub:` or says `promote: true` skips both checks, and the proposal names the opt-out. The proposal shows each rule's topic hub and why: the hub its
frontmatter names (`hub: <name>`; an unknown name makes the note `stale`), else the hub whose `Read when:` line
matches the note's words firmly (two of its own words in the note's description or name), else the type's own hub. A note that holds a secret-shaped value refuses the whole
promotion with exit 2 before the proposal is shown [SRC:src/pyforge/scribe/cli.py:L280]. On confirm each promoted note
is rewritten to a pointer stub that keeps its original body below the pointer line. `--transcripts` leaves a
candidate that holds a secret out, with a warning, and captures the rest.

**Hub** (`scribe hub NAME`) [SRC:src/pyforge/scribe/cli.py:L1046-L1067]:
WHEN a hub is read, the listing comes from the records. `NAME` is a hub under
`.agents/memory/hubs/`. An unknown hub exits 2 and writes nothing. The hub file
keeps its title and `Read when:` line; a flag-on capture does not rewrite it.
`--format` and `--json` print one JSON object of the listing
[SRC:src/pyforge/scribe/cli.py:L1063-L1067]. `read_hub` rebuilds `## Entries` from
the records [SRC:src/pyforge/scribe/capture.py:L312-L325].

**Promotion lag** (`scribe promotion-lag [--source PATH] [--limit N]`) [SRC:src/pyforge/scribe/cli.py:L305-L344]:
advisory (operator ruling 2026-12-19 (em)). Prints a summary line (the count of notes `--promote` would
propose, their median and oldest age in days), the count it left out as `receipt` or `spent`, any note it cannot read (named and skipped), and the oldest `--limit` of them (default 10; 0 lists every note),
each with its age, type and topic hub. Writes nothing; exits 0 however long a note has waited, and when this
clone has no auto-memory folder; an explicit `--source` that is not a directory exits 2. A note's age is the
days since its frontmatter `modified:` stamp, else since its file time. `scripts/pre_push_preflight.sh` runs it
through the pixi task `scribe-promotion-lag` after a green `pr-preflight` and ignores its exit code.

**Compile** (`scribe graph compile [--nightly]`) [SRC:src/pyforge/scribe/cli.py:L456-L491]:
full rebuild of the graph; never prompts; an overlapping run against the same store
skips with exit 0. It reads `.agents/memory/`, git history, CHANGELOGs, Herald fact
ledgers, session transcripts and the planning store as the BMAD v7 ticket tree
(Story 44.1, spec-pyforge-scribe:CAP-2): the program and each initiative are found only
through `pyforge.core.planning_store` (`planning_store.initiatives()`, the guild's among them)
and a ticket's title, status and plan only through `pyforge.core.ticket_tree` (Story 44.12:
the plan is the ticket row's, so a plan that joins no ticket is none). In each initiative it
walks the memlogs, each epic's retrospective, the initiative ticket while its `status` is not
`done` or `dropped`, each plan whose `status` is `ready-for-dev`, `in-progress`, `in-review`
or `built`, and one pointer each for the ticket index, each epic ticket and the main file of
each `brief-`, `prd-` and `architecture-` run folder; its walks skip `archive-v6/`
[SRC:src/pyforge/scribe/compile.py:L440-L470] [SRC:src/pyforge/scribe/compile.py:L648-L662].
When `SCRIBE_GRAPHIFY_EXTRA` is truthy, also ingests the named
graphify target list (`src/shared/packages/`, `src/platform/`, `scripts/` — Story
15.1) through the graphify extra (Story 6.1) as an optional compile source -- off by
default (air-gap). Never `recipes/` or the repo root.

**Staleness** (Story 6.3 and 8.4, spec-pyforge-scribe:CAP-11 and CAP-26)
[SRC:src/pyforge/scribe/models.py:L157-L170] [SRC:src/pyforge/scribe/compile.py:L61-L73]:
the compile clock is the store's `compiled_at`, the moment the compile started —
never a node's `valid_from`. `scribe graph compile` sets `stale: true` on a current
node whose citation's source file has a git commit authored after `compiled_at`, with
no `supersedes:` edge naming it — a git-timestamp comparison only, no LLM call. `scribe
recall` never serves a stale node, and at recall time it also withholds a current node
whose source gained a commit after the store's `compiled_at`, so a commit landed
between nightlies is never served before the next compile flags it
[SRC:src/pyforge/scribe/recall.py:L295-L302]. Every shipped store keeps the compile
time: the flat file as the `compiled_at` key of its JSON document, the PostgreSQL and
plane stores as one reserved row of the node relation they already have (id
`COMPILED_AT_ROW_ID`, `scribe:compiled_at`; never a column, never a node: a store
refuses a `GraphNode` under that id) [SRC:src/pyforge/scribe/models.py:L130-L135]. A
third-party store with no `compiled_at` degrades to the stored `stale` bit alone. That
recall-time withhold does not set `GraphNode.stale`; a consumer gets fresh answers by
calling `scribe recall`, never by reading the compiled graph's `stale` bits.

**Recall** (`scribe recall <query>`) [SRC:src/pyforge/scribe/cli.py:L494]:
prints the answer plus `[source: …]` when grounded, else `no grounded answer found`.
Default omits `kind=code`; `--kind` selects kinds (Story 8.5). `--mode`
planning|memory|code is the named bag (Story 16.1), exclusive with `--kind`.
`--scope` takes a `pyforge-<station>` slug and admits the citations under that station's
initiative in the program store, the folder `pyforge.core.planning_store` names for it (a slug the
resolver does not know admits nothing of the store), plus `presentations/<scope>/facts.yaml`
(Stories 9.1 and 44.2, spec-pyforge-scribe:CAP-16)
[SRC:src/pyforge/scribe/recall.py:L134-L159]. `--semantic` selects ranking (pgvector driver
only), not the bag.

**Index** (`scribe index build|report|move-list|refresh`, Story 6.1) -- the graphify
`compile_surface` extra's explicit verbs [SRC:src/pyforge/scribe/cli.py:L597-L625]:
- `scribe index build [--target PATH]`: ingests `PATH`, or with no `--target` walks
  the named list (`src/shared/packages`, `src/platform`, `scripts`; never `recipes/`),
  with graphifyy and writes `code`-kind `GraphNode`s through the SAME persist port
  `scribe graph compile` uses -- never a parallel store. Requires the
  `pyforge-scribe[graphify]` extra installed; exits 2 with a clear message
  otherwise. Does not consult `SCRIBE_GRAPHIFY_EXTRA` -- invoking it is itself the
  deliberate opt-in.
- `scribe index report [--target PATH]`: writes a GRAPH_REPORT-style summary
  (node/edge counts, God-node findings via `graphify.god_nodes`) to
  `.claude/data/pyforge-scribe/graph-report.md` (derived, gitignored); the same
  target rule as `build`.
- `scribe index move-list`: **retired with spec-pyforge-scribe:CAP-34 (2026-11-10)**;
  the verb stays listed until a Story removes it. It scans for the foundry-cutover
  move-list signals and writes `.claude/data/pyforge-scribe/move-list.json` (derived,
  gitignored). Do not build on it.
- `scribe index refresh [--target PATH] [--declare MANIFEST]` (Story 6.2, the
  cocoindex `compile_surface` incremental-ingest extra): with `SCRIBE_COCOINDEX_EXTRA`
  unset/falsy (default), behaves exactly like `index build` + `index move-list` run
  back to back -- both derived artifacts fully recomputed every invocation, no
  fingerprint index touched. With `SCRIBE_COCOINDEX_EXTRA` truthy, an artifact whose
  declared sources are unchanged since the last `index refresh` is skipped entirely
  -- its previously-written output is left untouched -- and only a changed artifact
  is recomputed. Prints `refreshed: <names>; skipped (unchanged): <names>`.
  `--declare <manifest>` (`{"artifacts": [{"name", "sources", "output"}, …]}`) tracks
  a caller's own registrations instead and never consults the switch: it only answers
  whether the declared sources changed [SRC:src/pyforge/scribe/cli.py:L710-L720].
  The graphify-ingest artifact's fingerprinted sources are `--target` alone when
  given, else every directory of the named list that exists
  [SRC:src/pyforge/scribe/cli.py:L749-L755].

Consumers (marshal's planning-corpus retrieval and freshness checks) bind to this
grammar only -- never to `pyforge.scribe.extras` internals.

**Catalog** (`scribe catalog bmad-estate [--write | --check]`, Story 24.1,
spec-pyforge-scribe:CAP-32) [SRC:src/pyforge/scribe/cli.py:L910-L970]: derived
catalogs, generated from in-tree sources and never hand-written. `bmad-estate` reads,
offline and with no station internals [SRC:src/pyforge/scribe/catalog.py:L1-L46]:
- the tracked `skills-lock.json`, each locked skill's source, ref, commit and content hash
  [AST:src/pyforge/scribe/catalog.py:L322], and Skill Forge's own record of its install,
  `_bmad/_config/skf-manifest.yaml`, for the skills it lays outside the lock
  [AST:src/pyforge/scribe/catalog.py:L348];
- the `SKILL.md` of each skill folder git lists (tracked, or untracked and not ignored; a
  versioned skill's `active/*/SKILL.md`) in the one real tree, `.agents/skills/`, never a
  harness folder of links, and not every directory on disk: only outside a git work tree does
  it read every folder [SRC:src/pyforge/scribe/catalog.py:L378-L417]
  [AST:src/pyforge/scribe/catalog.py:L420-L445];
- the module record, `bmod.toml`, of each of those folders that holds one, read with `tomllib`
  [AST:src/pyforge/scribe/catalog.py:L448], and from the records the installed modules, read
  as bmad-method 7.2.1 reads them: `code` and `version` are required, `skills` is optional, and
  a record with no `skills` key that also holds a `[skill]` table is a module whose one skill
  is its own folder; two records of one code leave the first by folder name the module's and
  set the other aside [AST:src/pyforge/scribe/catalog.py:L462];
- each skill's kind (a module's, a locked source's, Skill Forge's or the estate's own), owner and
  lock entry [AST:src/pyforge/scribe/catalog.py:L519], and each module skill's phase and
  sequence, from the `[skill.help]` table of its own record
  [AST:src/pyforge/scribe/catalog.py:L580];
- `suite-members.yaml` joined with steward's adoption register, the `bmad-*` pins in
  `pixi.toml`, the marshal harness range and the release-cadence steps.

A record that names no version, or a `skills` key that is not a list of names, stops the
catalog with exit 2: it never guesses a module, and it never reads a v6 manifest or help table.
Without a flag it prints the rendered catalog; `--write` renders
`docs/reference/bmad-estate-llms-full.md` and leaves the file's bytes untouched when a render
stamped with its own `Generated:` date matches it, so an unchanged estate never moves the
date; any other render is stamped with today's date
[AST:src/pyforge/scribe/catalog.py:L1189-L1209]; `--check` compares each section's
digest against a fresh derive and names the drifted section with its sources.
Exit 0 rendered / current, 1 drift (`--check`), 2 a source cannot be read or
`--write` and `--check` were both given. Behind the kill switch
`pyforge.scribe.bmad_estate_catalog` (default on; off keeps the verb listed,
marked disabled, and refuses with exit 2) [SRC:src/pyforge/scribe/cli.py:L881-L884].
The `bmad-estate-check` detector runs the same check; a station skill whose
frontmatter `description` moves reds it until the catalog is re-rendered.

**Call paths** (for reading the code; other stations call the CLI, never these functions):
- `capture_cmd` writes each record through
  `capture(memory_root, capture_type, text, hub=..., description=..., enforcement=...)`
  [SRC:src/pyforge/scribe/cli.py:L251-L253], which, under one lock, resolves the hub with
  `_require_hub` and writes the record file. WHILE the flag is on, a hub listing is derived
  on read; WHILE it is off, `_append_hub_line` still edits the hub file
  [SRC:src/pyforge/scribe/capture.py:L133-L168].
- `graph_compile` calls `compile_graph(memory_root=..., repo_root=..., nightly=...)`
  [SRC:src/pyforge/scribe/cli.py:L471], which opens the store with
  `open_graph_store(store_path or default_store_path(repo_root))`
  [SRC:src/pyforge/scribe/compile.py:L237] and reads each memory file with
  `parse_capture_file(path)` [SRC:src/pyforge/scribe/compile.py:L385].
- `recall_cmd` opens `open_graph_store(default_store_path(repo_root))` and calls
  `answer(query, store, repo_root=..., mode=..., scope=..., kinds=..., surface=...)`
  [SRC:src/pyforge/scribe/cli.py:L540-L549]. `answer` takes its kind bag from
  `resolve_recall_selection(kinds=..., surface=...)` [SRC:src/pyforge/scribe/recall.py:L235],
  which falls back to `resolve_recall_kinds(kinds)` [SRC:src/pyforge/scribe/recall.py:L196],
  and withholds a node whose source `source_committed_after(repo_root, node, compiled_at)`
  reports changed [SRC:src/pyforge/scribe/recall.py:L295-L302].
- `index_build` reports the nodes it wrote to `default_store_path(repo_root)`
  [SRC:src/pyforge/scribe/cli.py:L621]; `index_report` writes the graph report
  [AST:src/pyforge/scribe/cli.py:L625-L644]; `index_move_list` and `index_refresh` both run
  the move-list scan [SRC:src/pyforge/scribe/cli.py:L654] [SRC:src/pyforge/scribe/cli.py:L736].
- `catalog_bmad_estate` calls `check(root, catalog=..., pipeline_truth=...)` for `--check`,
  `write(root, output=..., pipeline_truth=...)` for `--write`, else
  `render(derive(root, pipeline_truth=...))` [SRC:src/pyforge/scribe/cli.py:L943-L967].
  `derive` reads its sources with `read_lock`, `read_skf`, `read_skills`, `read_records`
  (over the folders `read_skills` returned), `read_installed(records, lock)`,
  `classify(root, folders, records, modules, lock, skf_skills)`, `read_help(records, skills)`,
  `read_members`, `read_register`, `read_pins`, `read_recipe_versions`,
  `read_lock_versions(members, lock)`, `read_harness_range`, `read_cadence_steps` and, given
  `--pipeline-truth`, `read_pipeline_truth`, then runs
  `find_disagreements` [AST:src/pyforge/scribe/catalog.py:L834-L858]; `render` stamps each
  section's `digests(estate)` [SRC:src/pyforge/scribe/catalog.py:L922]; `check` compares
  `recorded_digests(text)` with `digests(estate)` [SRC:src/pyforge/scribe/catalog.py:L1222-L1224].
- `main(argv)` calls `mark_retrofit_help()` when `-h` or `--help` is among the tokens, then runs
  the Typer app [SRC:src/pyforge/scribe/cli.py:L1040-L1043].
