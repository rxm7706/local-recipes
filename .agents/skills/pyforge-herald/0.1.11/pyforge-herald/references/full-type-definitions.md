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
