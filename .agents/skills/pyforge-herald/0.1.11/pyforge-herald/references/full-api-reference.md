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
  (earlier dated files, outputs `HEAD` does not track), newest first; outputs with no version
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
