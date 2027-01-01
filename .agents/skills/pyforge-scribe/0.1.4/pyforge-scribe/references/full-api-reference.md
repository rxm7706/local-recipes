## Full API Reference

The 42 functions the extract found, as the source declares them, for reading the code. Other
stations and `src/platform/` do not import them: the CLI is the contract (§ *Usage*).

### `capture.py`

- `capture(memory_root: Path, capture_type: CaptureType, text: str, *, slug: str | None = None,
  description: str | None = None, supersedes: str | None = None, hub: str | None = None) ->
  CaptureResult` — Append one new record under `memory_root/<capture_type>/` (AD-1/AD-2/FR-7);
  `hub` names the hub the record belongs to (`None`: the record type's own). WHILE the flag is
  on, capture writes `hub:` on the record and does not edit the hub file; WHILE it is off, that
  hub receives the index line. An unknown or malformed hub raises `ValueError` before any write.
  [AST:src/pyforge/scribe/capture.py:L71]
- `hub_names(memory_root: Path) -> list[str]` — The hubs under `memory_root/hubs/`, by name,
  sorted. [AST:src/pyforge/scribe/capture.py:L287]

### `catalog.py`

- `check(root: Path, *, catalog: Path | None = None, pipeline_truth: Path | None = None) ->
  list[str]` — Return one finding per drifted section (empty means current); raises
  CatalogSourceError. [AST:src/pyforge/scribe/catalog.py:L1216]
- `classify(root: Path, folders: dict[str, Path], records: dict[str, dict[str, object]], modules:
  list[Module], lock: dict[str, LockEntry], skf_skills: frozenset[str]) -> list[Skill]` — Each
  skill of the tree with its owner and its lock entry: a folder whose record holds `[bmod]` is a
  module's record, and a skill only when it is one of that module's own skills (the record's own
  folder of a single-skill module). [AST:src/pyforge/scribe/catalog.py:L519]
- `derive(root: Path, *, pipeline_truth: Path | None = None) -> Estate` — Read every source and
  assemble the facts; raises CatalogSourceError when one cannot be read.
  [AST:src/pyforge/scribe/catalog.py:L834]
- `digests(estate: Estate) -> dict[str, str]` — the source gives it no docstring.
  [AST:src/pyforge/scribe/catalog.py:L866]
- `find_disagreements(estate: Estate) -> list[Disagreement]` — the source gives it no docstring.
  [AST:src/pyforge/scribe/catalog.py:L795]
- `read_cadence_steps(root: Path) -> list[str]` — the source gives it no docstring.
  [AST:src/pyforge/scribe/catalog.py:L763]
- `read_harness_range(root: Path) -> str` — the source gives it no docstring.
  [AST:src/pyforge/scribe/catalog.py:L756]
- `read_help(records: dict[str, dict[str, object]], skills: list[Skill]) -> list[PhaseRow]` —
  Each module skill's phase and sequence, from the `[skill.help]` table of its own record.
  [AST:src/pyforge/scribe/catalog.py:L580]
- `read_installed(records: dict[str, dict[str, object]], lock: dict[str, LockEntry]) ->
  tuple[list[Module], list[str]]` — Each record with a `[bmod]` table, read as bmad-method 7.2.1
  reads it, and the records it sets aside: `code` and `version` are required, `skills` is optional
  (with no `skills` key, a record that also holds `[skill]` is a module whose one skill is its own
  folder), and of two records of one code the first by folder name is the module's.
  [AST:src/pyforge/scribe/catalog.py:L462]
- `read_lock(root: Path) -> dict[str, LockEntry]` — Each locked skill's source, ref, commit and
  content hash, from the tracked `skills-lock.json`; raises CatalogSourceError when the file is
  not valid JSON, carries no `skills` object or an entry names no source.
  [AST:src/pyforge/scribe/catalog.py:L322]
- `read_lock_versions(members: list[Member], lock: dict[str, LockEntry]) -> dict[str, str]` — The
  version each member's lock entries pin, joined by the member's GitHub URL and the lock's source.
  [AST:src/pyforge/scribe/catalog.py:L648]
- `read_members(root: Path) -> list[Member]` — the source gives it no docstring.
  [AST:src/pyforge/scribe/catalog.py:L601]
- `read_pins(root: Path) -> dict[str, dict[str, str]]` — the source gives it no docstring.
  [AST:src/pyforge/scribe/catalog.py:L732]
- `read_pipeline_truth(path: Path) -> dict[str, dict[str, str]]` — the source gives it no
  docstring. [AST:src/pyforge/scribe/catalog.py:L770]
- `read_recipe_versions(root: Path, names: list[str]) -> dict[str, str]` — the source gives it
  no docstring. [AST:src/pyforge/scribe/catalog.py:L742]
- `read_records(root: Path, folders: list[str]) -> dict[str, dict[str, object]]` — The `bmod.toml`
  of each listed folder that holds one, read with `tomllib`; raises CatalogSourceError on invalid
  TOML. [AST:src/pyforge/scribe/catalog.py:L448]
- `read_register(root: Path) -> tuple[dict[str, RegisterRow], list[RoutingRow]]` — the source
  gives it no docstring. [AST:src/pyforge/scribe/catalog.py:L684]
- `read_skf(root: Path) -> tuple[str, str, frozenset[str]]` — Skill Forge's version, install
  time and the skills its own record of the install lists: a line reader over the installer's
  fixed shape. [AST:src/pyforge/scribe/catalog.py:L348]
- `read_skills(root: Path) -> tuple[dict[str, Path], list[str]]` — Each skill folder git lists in
  the one real tree, with its `SKILL.md` (a versioned skill's is its `active/*/SKILL.md`), and the
  folders with none; outside a git work tree every folder on disk is read.
  [AST:src/pyforge/scribe/catalog.py:L420]
- `recorded_digests(text: str) -> dict[str, str]` — the source gives it no docstring.
  [AST:src/pyforge/scribe/catalog.py:L1212]
- `render(estate: Estate, *, today: date | None = None) -> str` — the source gives it no
  docstring. [AST:src/pyforge/scribe/catalog.py:L901]
- `write(root: Path, *, output: Path | None = None, pipeline_truth: Path | None = None, today:
  date | None = None ) -> Path` — Render the catalog into `output` (default: the committed path)
  and return the path. [AST:src/pyforge/scribe/catalog.py:L1189]

### `cli.py`

- `capture_cmd` — the `scribe capture` command; its options are the ones § *CLI* lists.
  [AST:src/pyforge/scribe/cli.py:L143]
- `catalog_bmad_estate` — the `scribe catalog bmad-estate` command; its options are the ones §
  *CLI* lists. [AST:src/pyforge/scribe/cli.py:L911]
- `graph_compile` — the `scribe graph compile` command; its options are the ones § *CLI* lists.
  [AST:src/pyforge/scribe/cli.py:L457]
- `index_build` — the `scribe index build` command; its options are the ones § *CLI* lists.
  [AST:src/pyforge/scribe/cli.py:L598]
- `index_move_list(output_format, as_json) -> None` — the retired `scribe index move-list` command
  (spec-pyforge-scribe:CAP-34); its options are `--format` and `--json`. [AST:src/pyforge/scribe/cli.py:L648]
- `index_refresh` — the `scribe index refresh` command; its options are the ones § *CLI* lists.
  [AST:src/pyforge/scribe/cli.py:L695]
- `index_report` — the `scribe index report` command; its options are the ones § *CLI* lists.
  [AST:src/pyforge/scribe/cli.py:L625]
- `main(argv: list[str] | None = None) -> int | None` — Run the CLI on `argv` (`sys.argv[1:]`
  when None); Click exits through `SystemExit`; the entry behind the `scribe` console script.
  [AST:src/pyforge/scribe/cli.py:L1035]
- `mark_retrofit_help() -> None` — Mark `catalog bmad-estate` disabled in `--help` while its
  switch reads OFF (called from `main`). [AST:src/pyforge/scribe/cli.py:L898]
- `recall_cmd` — the `scribe recall` command; its options are the ones § *CLI* lists.
  [AST:src/pyforge/scribe/cli.py:L495]

### `compile.py`

- `compile_graph(*, memory_root: Path, repo_root: Path, store: GraphStore | None = None,
  store_path: Path | None = None, nightly: bool = False, max_commits: int =
  _DEFAULT_MAX_COMMITS, transcript_root: Path | None = None, compiled_at: datetime | None =
  None) -> CompileResult` — Rebuild the compiled graph from scratch from the named
  surfaces. [AST:src/pyforge/scribe/compile.py:L203]
- `default_store_path(repo_root: Path) -> Path` — The default `GraphStore` location --
  `.claude/data/` is already blanket-gitignored (`.gitignore:718`); the compiled graph is a
  derived, disposable artifact (AD-1), never tracked alongside `.agents/memory/`'s
  intentionally-checked-in entries. [AST:src/pyforge/scribe/compile.py:L195]
- `source_committed_after(repo_root: Path, node: GraphNode, compiled_at: datetime) -> bool` —
  True when this node's git-trackable source has a commit after `compiled_at` (Story 11.1).
  [AST:src/pyforge/scribe/compile.py:L1184]

### `graph_store_plugins.py`

- `open_graph_store(store_path: Path, *, registry: PluginRegistry | None = None, owner: str |
  None = None) -> GraphStore` — Return a `GraphStore` from the plugin matching `owner`.
  [AST:src/pyforge/scribe/graph_store_plugins.py:L29]

### `models.py`

- `parse_capture_file(path: Path) -> "CaptureRecord"` — Parse a whole
  `.agents/memory/<type>/*.md` file written by `to_frontmatter()`.
  [AST:src/pyforge/scribe/models.py:L198]

### `recall.py`

- `answer(query: str, store: GraphStore, *, repo_root: Path, mode: str = "lexical", scope: str |
  None = None, kinds: frozenset[str] | None = None, surface: str | None = None) -> RecallAnswer`
  — Deterministic, cited retrieval over the compiled graph (AD-6/AD-8).
  [AST:src/pyforge/scribe/recall.py:L199]
- `resolve_recall_kinds(kinds: frozenset[str] | None) -> frozenset[str]` — `None` is the default
  bag (no `code`). [AST:src/pyforge/scribe/recall.py:L162]
- `resolve_recall_selection(*, kinds: frozenset[str] | None = None, surface: str | None = None)
  -> frozenset[str]` — Resolve `--mode` or `--kind` to a kind bag (Story 16.1).
  [AST:src/pyforge/scribe/recall.py:L179]
