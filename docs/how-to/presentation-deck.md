---
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/infographic-standard.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/six-act-framework.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/facts-ledger.md
  - scripts/deck_currency.py
  - docs/foundry/capability-id-map.yaml
  - scripts/deck_facts.py
  - scripts/deck_trio.py
  - scripts/deck_export.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/sync_all.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/stamps.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/published.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/refresh.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/deck_qa.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/deck_versions.py
  - src/shared/packages/pyforge-herald/src/pyforge/herald/history.py
  - docs-site/src/lib/poster-history.ts
  - docs-site/src/content/site.yml
  - .github/workflows/pages.yml
  - presentations/pyforge-warden/package.json
  - presentations/pyforge-warden/scripts/extract-slides.mjs
  - pixi.toml
verified: 2027-01-01
---

# How to author, refresh and check a presentation deck

Use herald's deck tasks to author a deck in the repository, re-derive everything built from it, check it against
the tree, and hand the result to the operator to publish. Decks are one of herald's jobs; its Progress, Success and
Operations records are in [Herald's Four Moments](../explanation/herald-four-moments.md),
[How to record progress, claims and notices with Herald](record-progress-claims-and-notices-with-herald.md),
[How to troubleshoot them](troubleshoot-herald-moments.md), [Herald web dashboard](../reference/herald-web-dashboard.md)
and [Herald webhook endpoint](../reference/herald-webhook-endpoint.md).

A deck's sources live in the repository, under `presentations/<slug>/`, and every derived file derives from them.
Published Claude Artifacts are where people view, comment on and edit a deck; an edit made there reaches the
repository only through the hand merge that opens a refresh run.

## When to use this

- You are starting a deck, or changing a deck's story, poster, executive summary or Marp sources.
- People commented on or edited a published deck or poster, and those edits belong in the repository.
- A station's verbs, flags, paths or capabilities moved, and the decks and pages that cite them must follow.
- You want to know whether a deck or one of herald's docs pages still matches the tree.

:::note[Prerequisites]
Run every command from the repository root. `deck-facts`, `deck-trio`, `deck-export` and `deck-currency` are tasks of
the `pyforge-guild` environment, which also carries the `marp` binary `deck-export` runs. `herald` and the
`deck-sync-all` and `deck-qa` tasks run in `pyforge-herald` (`pyforge-guild` carries `herald` too). The React deck
needs Node: run `npm install` in the deck's folder once.
:::

## The deck family

`presentations/` holds one folder per deck:

| Folder | What it is |
|---|---|
| `presentations/pyforge-<station>/` | one deck per station, plus `pyforge-genesis` and `pyforge-unifying-strategy` for the whole fleet and `pyforge-governed-analytics` for the product the fleet plans; every rule of the check applies |
| `presentations/agentic-sdlc/`, `presentations/llm-knowledge-bases/` | decks outside the station family (`agentic-sdlc` is the worked example of the method); each keeps its own narrative and theme, and the check holds it to the fleet's current names and its stamps only |
| `presentations/_design-systems/<name>/` | the design systems the decks are styled with (Modernist, Broadsheet, Nocturne); not a deck, so `herald deck sync-all` and the check skip it |

Every station deck tells its subject in the six-act arc of
`_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/six-act-framework.md`,
in the Modernist palette, and states the present: what the tree is on the day of its last refresh. Its history lives
in git and in the memlogs, never on a slide.

## Artifact dependency tree & editing surfaces

Edit a source. Never hand-edit a derived file: re-derive it.

| Source (authored, tracked) | Derived from it |
|---|---|
| `presentations/<slug>/project/<Deck>.dc.html`, the slide prototype | the React deck's slide fragments and manifest (`npm run extract`), then the static bundle in `presentations/<slug>/dist/` (`npm run build`, gitignored) |
| `presentations/<slug>/project/<Name> Infographic standalone.html`, the poster | `presentations/<slug>/project/<Name> - Infographic Deck.dc.html`, the poster's sections re-laid as 1920×1080 slides (`deck-trio <slug> --deck`) |
| `presentations/<slug>/project/<Name> - Executive Summary.dc.html`, the executive summary | nothing; `deck-export <slug> --format summary` (or `--format all`) writes the facts band into it |
| the three Marp sources under `presentations/<slug>/src/marp/` | the Standard export set (below) |
| the narration extracts under `presentations/<slug>/src/marp/` | nothing; they are rewritten with their deck |
| the tracked repository data the deck cites (the ticket tree, the capability id map, package metadata, the lock) | `presentations/<slug>/facts.yaml` (`deck-facts <slug>`), and every marked literal on the deck's surfaces (`deck-facts <slug> --refresh`) |

Two more files sit beside the sources. `presentations/<slug>/README.md` carries the poster's ledger row (one current
row, its shape in the infographic standard) and, for a deck filled from a PowerPoint template, the section naming
the `.potx`. `presentations/<slug>/published.json` records the url and the last-published version id of each of the
deck's published artifacts; the hand merge starts from it.

Each derived export carries a `<file>.stamp.json` sidecar naming the hash of every input it was made from and the
versions of the tools that made it. A stamp changes only when an input or a tool version does, so re-deriving an
unchanged deck writes nothing.

The facts ledger's shape is in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/facts-ledger.md`.
A count, version, status or date a surface shows is a marked literal (`data-fact="<id>"`) backed by a ledger row.

## Standard export set

Every deck carries the same non-React formats, each reproducible from a Marp source in
`presentations/<slug>/src/marp/`:

| File | Kind | Made by |
|---|---|---|
| `<slug>-deck-<date>.md` | Marp source, the full deck | authored |
| `<slug>-executive-summary-<date>.md` | Marp source, the short summary deck | authored |
| `<slug>-infographic-<date>.md` | Marp source, the one-page infographic | authored |
| `<slug>-infographic-standalone-<date>.html` | self-contained HTML render of the infographic source | `deck-export <slug> html` (`marp --html`) |
| `<slug>-deck-<date>.pptx` | PowerPoint deck, under `presentations/<slug>/src/pptx/` | `deck-export <slug> deck-pptx` (`marp --pptx`), or an editable fill from the deck's template (below) |
| `<slug>_infographic_deck-<date>.pptx` | PowerPoint infographic, under `presentations/<slug>/src/pptx/` | `deck-export <slug> infographic-pptx` |

`pixi run -e pyforge-guild deck-export <slug>` with no target derives all three exports; name targets (`html`,
`deck-pptx`, `infographic-pptx`) to derive only those. `--format all` first writes the facts band from `facts.yaml`
into the executive summary and the Marp sources, then derives all three; `--format summary` writes the band into the
executive summary only; `--format pptx` and `--format html` write it into the Marp sources and derive that subset.
An export whose stamp still matches its inputs is not re-exported, so an unchanged deck adds no pptx to git. The two
pptx render in the Playwright headless shell the pixi lock installs; without it they report
`derive-skipped: no chrome` and the run still exits 0.

A deck whose README names a `.potx` template gets its deck pptx filled from
`presentations/<slug>/src/content_plan.json` through `herald deck pptx-fill`, with real, editable text runs; the
other two exports still come from Marp. `herald deck pptx-spec --template <path>` prints a template's layouts and
placeholders. `herald deck exports <slug> --json` prints the export manifest for one deck. `herald deck pptx-native
<slug>` writes the native PowerPoint for a deck whose sources are already in the repository.

Each export kind keeps one current dated file; older ones live in git history.
`pixi run -e pyforge-herald python -m pyforge.herald.deck_versions` lists any superseded file and exits 1 when it
finds one.

## Author a deck in the repository

### 1. Start the deck

Copy an existing station deck's folder layout. The React engine and its glue are identical in every deck, so copy
them byte for byte and change only the content:

```
presentations/<slug>/
├── README.md              the deck's notes and the poster's ledger row
├── package.json           scripts: extract, dev, build, preview; the bundled @fontsource faces
├── index.html             the page title
├── vite.config.js         relative base, so the bundle opens from any host or from disk
├── project/               the slide prototype, the poster, the executive summary
├── scripts/
│   └── extract-slides.mjs prototype -> slide fragments and manifest
├── public/assets/banners/ local copies of any remote image the prototype uses
└── src/
    ├── deck/              the engine (identical in every deck)
    ├── slides/            index.js (identical), fragments/ and manifest.json (derived)
    ├── marp/              the Marp sources, narration extracts and the HTML render
    └── pptx/              the PowerPoint exports
```

Point the deck's `extract-slides.mjs` at its own prototype file. Install with `npm install`; npm blocks esbuild's
install script until you run `npm approve-scripts esbuild && npm rebuild esbuild`, and the `allowScripts` entry that
writes to `package.json` is committed with the deck.

### 2. Write the slides

The slide prototype is one HTML file. Each slide is one `<section>` authored at 1920×1080:

```html
<section data-label="The shift" data-speaker-notes="Frame the problem." style="background:#f3f2f2">
  …the slide body, inline-styled…
</section>
```

`data-label` becomes the slide's title and fragment name, `data-speaker-notes` its presenter notes, and the first
`background:#hex` its background. Inline styles are copied as they are. A remote image needs an entry in the
extractor's `BANNER_MAP` and a local copy under `presentations/<slug>/public/assets/banners/`; an `<image-slot>`
becomes a placeholder. Run `npm run extract` after every change to the prototype, then `npm run dev` to review and
`npm run build` for the offline bundle. The engine gives keyboard navigation, an overview grid (`O`), a presenter view with notes and a timer
(`S`), fullscreen (`F`), help (`?`) and deep links (`#/<n>`).

### 3. Write the poster

The poster is one self-contained HTML page that carries the deck's whole subject in six act bands. Write it to
`_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/infographic-standard.md`:
its floors, act arc, section set, diagram set, authoring template and README ledger row are the one standard every
poster is checked against. Mark every count, version, status and date with `data-fact`, then derive the ledger:

```bash
pixi run -e pyforge-guild deck-facts <slug>            # write presentations/<slug>/facts.yaml
pixi run -e pyforge-guild deck-facts <slug> --check    # report unmarked, mismatch, drifted and unshown facts
pixi run -e pyforge-guild deck-trio <slug> --deck      # re-lay the poster as the Infographic Deck
```

`deck-facts` reads tracked repository sources only and leaves out any fact it cannot source, naming it on stderr.
`--check` is advisory and exits 0. `deck-trio` refuses rather than guesses on a missing or ambiguous poster, and skips
the write when the derived bytes already match the file on disk.

### 4. Write the summary and the Marp sources

Keep the executive summary and the three Marp sources in step with the deck's story, then run
`pixi run -e pyforge-guild deck-export <slug> --format all`. Narration extracts change with the slides they narrate.

### 5. Look at it

With the deck built (`npm run build`), run `pixi run -e pyforge-herald deck-qa <slug>`. It renders every slide of the
bundle headless, scans for unfilled image slots and prints a JSON report; the screenshots and a contact sheet land
under `.herald/deck-qa/<slug>/`. It is advisory and never a pull-request gate, so read the report and look at the
contact sheet. Render the poster to a full-page PNG at 1240 px wide and look at that too.

## The refresh run

A refresh run brings one deck, or every deck, back to the present. It happens on the operator's laptop and lands as
one story and one pull request per run.

### 1. Merge the artifact edits by hand

An operator session fetches each artifact `presentations/<slug>/published.json` lists into one directory, with its
comments: the artifact's current content as `<name><source suffix>` (for example `poster.html`) and the version id it
read as `<name>.version`. Herald then lists what changed since each recorded version:

```bash
pixi run -e pyforge-herald herald deck hand-merge <slug> --fetched <dir>          # one line per artifact, then each diff
pixi run -e pyforge-herald herald deck hand-merge <slug> --fetched <dir> --json   # the same, as one JSON document
```

Each artifact reads `unchanged` since its recorded version, `edited`, followed by a diff from the repository source to
the fetched copy, or `not-fetched`. Read each edit and the artifact's comments, and re-apply every wanted edit by hand
to the deck's source in the repository: the slide prototype, the poster, the executive summary or a Marp source.
Nothing copies an artifact's content over a repository file, and herald never calls claude.ai: the verb reads only the
files the session saved. A deck with no published artifact prints `no published artifact recorded` and has nothing to
merge.

`hand-merge` and `record-publish` sit behind the flag `pyforge.herald.deck_refresh`, on in every environment; with the
flag off each exits 2 and names it.

### 2. Re-derive with one command

```bash
pixi run -e pyforge-herald herald deck sync-all                      # every deck under presentations/
pixi run -e pyforge-herald herald deck sync-all --slug <slug>        # one deck
pixi run -e pyforge-herald herald deck sync-all --dry-run            # the report, writing nothing
```

For each deck, `herald deck sync-all` refreshes the facts (`deck-facts <slug> --refresh`, when the deck has a
`facts.yaml`), then re-derives the Infographic Deck (`deck-trio`, when the deck has a poster) and the exports
(`deck-export`, or the template fill), each step only when its inputs' hash changed; the facts step always runs and
writes nothing when no ledger row moved. With `pyforge.herald.deck_refresh` off, every step runs as if forced. It
derives with the Playwright headless shell the pixi lock installs into the Guild environment and the bundled fonts; a
host without that shell reports `skipped: no chrome (<steps>)` for the deck and the run goes on. It prints one line per
deck naming what it did: `derived`, `exported`, `overrode` (marked literals rewritten from the ledger), the skipped
steps, or `unchanged`, and one `published:` line for each artifact the deck's `published.json` records. A deck whose step fails
prints `failed` with the error, and the run goes on to the next deck. A second run on unchanged inputs reports every
deck `unchanged` and writes nothing. The command has no publish leg.

### 3. Rewrite what the check flags

Run the check (next section). Each finding names a deck, a surface and a line: rewrite that line in the deck's source,
in the run's own change, and run `herald deck sync-all` again if a source moved.

### 4. Land the change

One refresh run is one pull request, and a human reviews it once: the reviewer reads the rewritten heads against
the tree, not the derived files, before it merges. A change under `presentations/` is outside `recipes/`, so it
takes the `maintenance` label, and the Pages build runs `pages-check` on it (see the checklist below).

## The check

The check judges whether herald's outputs still match the tree. It reports structural drift only:

```bash
pixi run -e pyforge-guild deck-currency                         # one line per finding, then the verdict
pixi run -e pyforge-guild deck-currency -- --json               # one JSON report
pixi run -e pyforge-guild deck-currency -- --deck <slug>        # one deck; herald-docs names herald's docs pages
```

The task runs `python scripts/deck_currency.py --root .`, and `herald deck currency` runs the same script for an
author. The script imports only the standard library, PyYAML and two standard-library modules of the shared leaf
(`pyforge.core.planning_store` and `pyforge.core.ticket_tree`, loaded from the judged tree's
`src/shared/packages/pyforge-core/src`). It reads only the tracked files of the tree at `--root`, the ticket tree
through those two modules, and `docs/foundry/capability-id-map.yaml` for where each station's `contract.md` sits and
which Spec each capability prefix names, so it also runs from a blobless clone (`git clone --filter=blob:none`), never
a shallow one.

| Rule | A finding when |
|---|---|
| `cited-verb` | a cited station command names a verb neither the station's recorded verb list nor its `contract.md` has |
| `cited-flag` | a cited station command uses a flag the cited station's own `contract.md` does not name for it (`--help`, `--version` and the kernel's shared output flags belong to every station) |
| `cited-task` | a `pixi run` names an environment or a task `pixi.toml` does not declare |
| `missing-path` | a repository path in a code span is not in the tree (a gitignored path is not judged) |
| `moved-path` | a code span cites a path inside a retired v6 per-project planning folder, which the conversion moved into the ticket tree |
| `retired-cap` | a capability the capability id map marks retired is cited where the line does not say so, by its prefixed id (`HERALD-CAP-12`), as `spec-<slug>:CAP-n`, or bare |
| `history-marker` | running text names a story, epic or pull-request id, or shows an unmarked date |
| `roster-drift`, `verbs-drift` | a deck's recorded station roster or verb list differs from the roster or the station's `contract.md` |
| `mark-drift`, `facts-row` | a structural mark disagrees with its ledger row, or a station deck's `facts.yaml` lacks a structural row |
| `input-hash` | a derived file's stamp records an input that no longer hashes the same, or is gone |

A count that moves with every merge (stories, epics, capabilities) is reported under `volatile` and never changes the
verdict. A stamp that records no input hash is listed under `unjudged`. The verdict is `current` or `drifted`; the
script exits 0 on either and 2 when it cannot run (a `--root` that is not a readable tree, or one with no
`presentations/`, guild roster, capability id map or shared leaf). It is advisory: never a pull-request gate, and not part of `detectors-ci`.

Doctor holds the verdict. Its `deck-currency` source runs doctor's own copy of the script with `--json --root` on the
tree it judges and reports one OK row when the verdict is `current`, one `deck-currency-drift` warning per drifted
deck when it is `drifted`, and a `deck-currency-unavailable` warning when the script cannot run
(`pixi run -e pyforge-guild python -m pyforge.doctor.sources deck-currency`). An operator-owned scheduled routine runs
the check weekly and keeps its last verdict in a private status artifact, republished when the verdict or its list
of drifted decks changes; nothing in the repository installs that schedule. A `current` verdict does not mean nothing
needs re-deriving: a tool version that moved, or a fact that changed since the last derive, shows only in
`herald deck sync-all --dry-run`, and a published artifact whose recorded sha256 no longer matches its source shows
only when the two are compared.

## The operator's publish

Publishing to claude.ai is the operator's act, never a command's: the operator publishes, or a session does on the
operator's explicit instruction, never an unattended run. Each station deck goes up as a Claude Slides artifact and
each poster as an HTML artifact, from the bytes the refresh run's last derive left (after its last
`herald deck sync-all`, so each record's sha256 names a file the tree holds), and each publish is recorded where the
next hand merge starts:

```bash
pixi run -e pyforge-herald herald deck record-publish <slug> --artifact <name> --source <path> --url <url> --version <id>
```

The verb writes the artifact's name, source, url, version id and the source's sha256 into
`presentations/<slug>/published.json`; it never calls claude.ai. When an artifact refuses a publish because it holds an edit newer than the recorded version, that
edit was not merged: go back to step 1 of the refresh run.

The dossier artifact is cut from the Pages build (`docs-site/build/site/herald/artifact/dossier.html`) and
republished by an operator-owned scheduled routine; the manual fallback is in
`docs-site/README.md` § *The artifact build*. Every poster that
`docs-site/src/content/site.yml` lists also gets a page and a deck family page on the Pages site when `main`
deploys.

`herald deck publish <slug>` is a different act: behind `pyforge.herald.deck_publish`, it puts a deck's current
exports (and, with `pyforge.herald.deck_viewer` on, its HTML twins) into object storage for the django-herald portal.
It never writes to claude.ai.

## Older versions

A deck's current outputs state the present. Git keeps every earlier version, and nothing copies one back into the
tree. Four places reach an older version:

- **The History page on the site.** With `pyforge.herald.deck_history` on, each infographic in the gallery has a
  History page at `https://rxm7706.github.io/local-recipes/herald/infographics/history/<page>/`, where `<page>` is
  the name of the infographic's own page without `.html`. The genesis poster's page is `pyforge-genesis.html`, so its
  History page is `herald/infographics/history/pyforge-genesis/`. The page lists every commit that changed the
  poster, newest first, with its date, commit and subject. Each version opens under the back-bar at
  `herald/infographics/history/<page>/<date>-<commit>.html`, and its Download link saves the file the site serves:
  the poster as committed, with its font links pointed at the site's own fonts. The infographic's page and its
  gallery card link to the History page. The Pages build reads git when it runs, so these pages are build output and
  are never tracked.
- **`herald deck history`.** `pixi run -e pyforge-herald herald deck history <slug>` lists every commit that changed
  each of the deck's tracked outputs (the poster, the deck prototypes, the Executive Summary, the Infographic Deck,
  the Marp sources and the pptx), following renames; `--kind` narrows it to one kind and `--json` prints it as JSON.
  `herald deck history <slug> --at <commit> --out <dir>` writes the outputs as they were at that commit into
  `<dir>`, byte for byte; `<dir>` cannot be under `presentations/`. With the flag off, the verb refuses with exit 2.
- **GitHub's file history.** `https://github.com/rxm7706/local-recipes/commits/main/<path>` lists the commits that
  changed one file, with spaces in `<path>` written as `%20`. GitHub shows an HTML file at a commit as text and does
  not render it.
- **The Claude Artifact versions.** `presentations/<slug>/published.json` records each artifact the operator
  published: its name, its url, the version id that was published and the sha256 of the source it was published
  from. Open the url on claude.ai to see the artifact's versions. The recorded version id is the one that matched the
  repository's source when it was recorded.

## Verify

Before a refresh run's pull request, check each deck it touched:

- [ ] The poster meets every floor of
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/infographic-standard.md`,
      present tense and offline included, and its README ledger row is the one current row the standard describes.
- [ ] `pixi run -e pyforge-guild deck-facts <slug> --check` reports no `unmarked`, `mismatch` or `drifted` fact.
- [ ] `pixi run -e pyforge-guild deck-currency -- --deck <slug>` reports no finding for the deck, and
      `-- --deck herald-docs` none for a herald docs page the run edited.
- [ ] A second `herald deck sync-all --slug <slug>` reports `unchanged`.
- [ ] `pixi run -e pyforge-herald deck-qa <slug>` passes on the built deck, and you looked at its contact sheet and
      at the poster's full-page render.
- [ ] `pixi run -e pyforge-herald python -m pyforge.herald.deck_versions` exits 0.
- [ ] `pixi run -e site pages-check` exits 0; the `build` job of `.github/workflows/pages.yml` runs it on every pull
      request touching `presentations/**`.

## Tips

- **Content lives in the sources.** The slide fragments are overwritten by `npm run extract`, and the Infographic
  Deck by `deck-trio`; edit the prototype or the poster instead.
- **Keep the engine identical.** An engine fix lands in every deck's copy in the same change;
  `diff -rq presentations/<a>/src/deck presentations/<b>/src/deck` proves the copies agree.
- **Display brand on the slides, slug in the paths.** Slide copy says **Warden**; files and folders say
  `pyforge-warden`.
- **Spaces in a prototype's file name are fine.** The extractor reads the path with `path.join()`, never a shell.
- **Hand-counted prose goes stale.** A sentence that counts something no ledger row backs drifts silently; write it as
  a marked fact or not at all (the standard's three hazards).
- **A pptx is a binary file.** Git cannot diff it; the hash-gated export keeps an unchanged deck from adding one.
