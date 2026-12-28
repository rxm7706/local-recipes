## Full Verb Contracts

Each `herald deck` verb as the code and the contract state it: its arguments, what it prints, what it reads and
writes, its flag and its exit codes. Quick Start gives the verb list and its gotchas; § *Usage* gives the exit codes.

**Sync-all** (`herald deck sync-all [--slug SLUG] [--repo-root PATH] [--dry-run]`)
[SRC:src/pyforge/herald/cli.py:L289-L312]: refresh then derive, in order, for every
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
[SRC:src/pyforge/herald/cli.py:L978-L1017] [AST:src/pyforge/herald/sync_all.py:L99].
It has no pull, push or publish leg [SRC:src/pyforge/herald/sync_all.py:L31-L34]. One
deck's failure is recorded on that deck's line and the run still exits `0`: the
command reports the fleet, it does not gate it. Only an unknown `--slug` (no
`presentations/<slug>/`) is an error, exit `1` [SRC:src/pyforge/herald/sync_all.py:L36-L49].

**QA** (`herald deck qa <slug> [--repo-root PATH]`) [SRC:src/pyforge/herald/cli.py:L313-L324]:
runs the visual-QA gates against a deck already on disk and prints the report as one
JSON object (spec-pyforge-herald:CAP-26..CAP-28); a gate's findings and errors are in
the report, not in the exit code [SRC:src/pyforge/herald/cli.py:L1079-L1091].

**Currency** (`herald deck currency [--deck SLUG ...] [--root PATH] [--json] [--format {text,json}]`)
[SRC:src/pyforge/herald/cli.py:L365-L388]: judges every deck and herald's docs pages for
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
[AST:src/pyforge/herald/currency.py:L77] [SRC:src/pyforge/herald/cli.py:L1094-L1112]. A
`drifted` verdict is exit `0`: read `verdict` and `findings` in the report. The check
judges structural drift only and is never a pull-request gate; doctor judges it.

**History** (`herald deck history <slug> [--kind poster|deck|summary|infographic-deck|marp|pptx|all] [--repo-root PATH] [--json] [--format {text,json}]`,
and `herald deck history <slug> --at COMMIT --out DIR [--kind KIND] [--json]`)
[SRC:src/pyforge/herald/cli.py:L389-L419] [SRC:src/pyforge/herald/cli.py:L1115-L1151]: behind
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
with `--json` [SRC:src/pyforge/herald/cli.py:L1140-L1149]. `--at COMMIT --out DIR` writes
each output of the kind that the deck folder held at that commit into `DIR` (created when
absent) under its own file name, as `git cat-file blob` gives it, and prints
`<slug>: wrote <file> (<path> at <sha>, <n> bytes)` per file, or
`{"slug", "kind", "commit", "written": [{"path", "file", "bytes"}]}` with `--json`
[AST:src/pyforge/herald/history.py:L317] [SRC:src/pyforge/herald/cli.py:L1131-L1139].
Exit `2`: the flag `pyforge.herald.deck_history` off; and, as a `DeckUsageError`, an
unknown slug, a commit git cannot resolve [AST:src/pyforge/herald/history.py:L308], an
`--out` that is `presentations/` or inside it, or a file [SRC:src/pyforge/herald/history.py:L296-L305],
a kind with no output at that commit, two outputs that share a file name (pass `--kind`),
and `--at` without `--out` (or `--out` without `--at`)
[SRC:src/pyforge/herald/cli.py:L1121-L1130]. Exit `1`: git fails (it cannot be started, or
a git command exits non-zero), a `HeraldError` [SRC:src/pyforge/herald/history.py:L194-L206].
`deck_history_enabled` reads the same flag, and `pages_env` exports it to the site build as
`PYFORGE_DECK_HISTORY`, its fourth build flag, for each infographic's History pages
[AST:src/pyforge/herald/history.py:L48] [SRC:src/pyforge/herald/pages_env.py:L28-L33].

**The hand merge** (`herald deck hand-merge <slug> [--fetched DIR] [--json]` and
`herald deck record-publish <slug> --artifact NAME --source PATH --url URL --version ID`)
[SRC:src/pyforge/herald/cli.py:L325-L364]: behind `pyforge.herald.deck_refresh`, they read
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
[SRC:src/pyforge/herald/cli.py:L1029-L1054]. `record-publish` replaces (or adds) the
artifact's row with the source's current sha256 and prints
`<slug>: recorded <name> version <id> (<url>) from <source>`; a source outside
`presentations/<slug>/` or missing, an artifact name outside `[a-z0-9][a-z0-9-]*`
[AST:src/pyforge/herald/published.py:L108], or a version id outside
`[A-Za-z0-9][A-Za-z0-9._:-]{0,127}` (whitespace and control characters included)
[AST:src/pyforge/herald/published.py:L144] is a `DeckUsageError`, exit `2`
[AST:src/pyforge/herald/published.py:L241] [SRC:src/pyforge/herald/cli.py:L1057-L1076].
`published.json` is tracked in a public repository, so `--url` must be a plain artifact
link, `https://claude.ai/<path>` with a path of letters, digits and `. _ ~ - /`, and is
written exactly as given: a query string or a fragment (where a share token could
ride), credentials, a port, another scheme or host, an empty path or a `//` in it, or
any whitespace or control character anywhere in the text, surrounding ones included,
is a `DeckUsageError` naming what is wrong, exit `2`, and nothing is written
[AST:src/pyforge/herald/published.py:L203] [SRC:src/pyforge/herald/published.py:L18-L23]
[SRC:src/pyforge/herald/cli.py:L356].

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
[SRC:src/pyforge/herald/cli.py:L253-L270]: uploads each current export of a deck to
object storage (spec-pyforge-herald:CAP-54, CAP-55, behind `pyforge.herald.deck_publish`),
and the HTML twins too when `pyforge.herald.deck_viewer` is on; `--dry-run` prints what
would upload and writes nothing to the store. It prints
`publish <slug>: <n> object(s) uploaded, <m> unchanged; manifest …` (`would upload`
under `--dry-run`). An unknown slug is a `DeckUsageError` (exit `2`); object storage
that is not configured (`OBJECT_STORAGE_*`) or cannot be reached is a
`DeckPublishError` (exit `1`), and `deck exports` shares both
[SRC:src/pyforge/herald/cli.py:L891-L947].

**Exports** (`herald deck exports <slug> [--repo-root PATH] [--json] [--format {text,json}]`)
[SRC:src/pyforge/herald/cli.py:L271-L288]: reads a deck's published export records from
the store and prints them as JSON (spec-pyforge-herald:CAP-54, behind
`pyforge.herald.deck_publish`). `--json` (or `--format json`) is bracketed in `--help`
but required today: without it (`--format text` included) the verb exits `2`, and so
does an unknown slug once the store is reachable [SRC:src/pyforge/herald/cli.py:L950-L975].

**The PowerPoint verbs**: `pptx-spec [--template PATH] [-o PATH]` parses a
`.pptx`/`.potx` template into `spec.json` (its layouts and placeholders), printed to
stdout or written with `-o` [SRC:src/pyforge/herald/cli.py:L420-L438]
[SRC:src/pyforge/herald/cli.py:L1154-L1170]; `pptx-fill <content_plan> [--template PATH] -o PATH`
fills a `content_plan.json` into a template, producing an editable `.pptx`
(spec-pyforge-herald:CAP-40, CAP-41) [SRC:src/pyforge/herald/cli.py:L439-L461]
[SRC:src/pyforge/herald/cli.py:L1173-L1188]. Both default to PyForge's bundled template.
`pptx-native <slug> [--repo-root PATH]` exports the deck's current Marp source as a
native editable `.pptx` (spec-pyforge-herald:CAP-57, behind
`pyforge.herald.deck_export_native`) [SRC:src/pyforge/herald/cli.py:L462-L478]
[SRC:src/pyforge/herald/cli.py:L1200-L1214].
