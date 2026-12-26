---
title: "pyforge-knowledge-packs: the spine under E01 to E13"
template: arch-spine
label: "Architecture Spine"
version: 1.0.0
category: delivery
status: draft
created: "2026-12-25"
updated: "2026-12-25"
sources:
  - docs/dreams/knowledge-packs.md
  - "docs/dreams/pyforge-steward.md (the entry of 2026-12-25, A product is built here, stands alone and moves as it is)"
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prfaq-knowledge-packs-2026-12-25/prfaq-knowledge-packs.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t2-version-files.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t3-publishing-channels.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t4-harness-loading.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t5-estate-prior-art.md
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md (decision AD-10)"
  - ".agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py (read for how the estate judges a pin today)"
  - "pixi.lock, docs-site/package-lock.json and src/shared/packages/pyforge-core/pyproject.toml (read for their shape and versions, 2026-12-25)"
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md (the first product's spine, read for form only)"
---

# pyforge-knowledge-packs: the spine under E01 to E13

**What it is.** One open-source command-line tool that a repository installs. It lays knowledge packs in the form
agents load as skills, holds each pack to one standard, and fails a pull request when the repository has moved past
the versions a pack was verified against. Nothing of it is built. This document fixes what several epics share, so
that each epic can be built by itself. It fixes little else.

The **PRD** is [version 1.4.1](../prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md); its invariants
are cited as INV-1 to INV-18, its epics as `E01` to `E13` and its releases as Keep, Show, Prove and Share. "Ruling
19" means number 19 of the [Dream's](../../../../../../docs/dreams/knowledge-packs.md) operator rulings. T2 to T5 are
the research digests, as the PRD cites them. A decision of this document is headed and cited `knowledge-packs:AD-n`,
because a bare `AD-n` in this initiative is scribe's own.

**What binds a builder of the first release, Keep:**

- the order of work: the [thin path](#what-must-be-proved-first) is built and read before the rest of Keep;
- [Design paradigm and boundaries](#design-paradigm-and-boundaries) and the decisions knowledge-packs:AD-1 to
  knowledge-packs:AD-15;
- the [conventions](#consistency-conventions), the versions in [Stack](#stack), the [folders](#folders) and the
  [contract index](#contract-index);
- the [gates before a release](#gates-before-a-release).

Each decision names the epics that it binds. The [capability map](#capability-map) lists the decisions of each epic.
The decisions for [later releases](#decisions-for-later-releases) are thin on purpose: they fix what Keep must not
block, and leave the rest to the epic that builds it.

`[ADOPTED]` marks a decision whose title names a choice that a ruling or the pattern for products settled; the rest of
its rule is this document's. Values marked *proposed* are this document's and nobody has ruled them. "From memory"
marks a statement that was not checked against a file or a page for this document.

## Table of Contents

- [Context and inherited invariants](#context-and-inherited-invariants)
- [Coupling radar](#coupling-radar)
- [Design paradigm and boundaries](#design-paradigm-and-boundaries)
- [AI and probabilistic boundaries](#ai-and-probabilistic-boundaries)
- [Decisions of the first release](#decisions-of-the-first-release)
- [Decisions for later releases](#decisions-for-later-releases)
- [Alternatives considered](#alternatives-considered)
- [Consistency conventions](#consistency-conventions)
- [Stack](#stack)
- [Structural seed and operations](#structural-seed-and-operations)
- [Contract index](#contract-index)
- [Capability map](#capability-map)
- [Where this document and the PRD differ](#where-this-document-and-the-prd-differ)
- [Explicitly deferred decisions](#explicitly-deferred-decisions)
- [Open questions](#open-questions)
- [Assumptions](#assumptions)

## Context and inherited invariants

**What is ruled, and where it lands here.**

| Ruled | Where | Decision |
|---|---|---|
| A pack is an Agent Skill | Rulings 1 and 4; INV-13 | knowledge-packs:AD-5 |
| Built in this repository, in one folder that stands alone and moves as it is | Rulings 9 to 11; the pattern for products; INV-1 | knowledge-packs:AD-1 |
| Apache-2.0 | Ruling 14; INV-5 | knowledge-packs:AD-1 |
| PyPI first, conda-forge later on the operator's ask | Ruling 17 | knowledge-packs:AD-14 |
| The package and the command are `pyforge-knowledge-packs` | Ruling 22 | knowledge-packs:AD-2 |
| The first release holds `E01` to `E07`, and is offered outside the estate | Rulings 19 and 23 | The whole of [Decisions of the first release](#decisions-of-the-first-release) |
| No index of the packs | Ruling 20 | No decision: nothing in this document builds one |
| Twelve packs and 300 lines are defaults a repository may change | Rulings 8 and 21 | knowledge-packs:AD-4 |
| A step that starts a model session or sends anything outside runs on a person's ask, each time | The Dream's last Constraint; INV-3 | knowledge-packs:AD-3, knowledge-packs:AD-19, knowledge-packs:AD-20 |

**The folder and the tag carry the prefix.** The first product's session reports that the operator ruled on
2026-12-25, for every product, that a product's folder under `src/domains/` and its release tag carry the `pyforge-`
prefix as its package does, and that it is writing that into steward's record of the pattern. That entry was not on
`main` when this document was written. This document follows it: the folder is `src/domains/pyforge-knowledge-packs/`
and the tag is `pyforge-knowledge-packs-YYYY.M.D`. The Spec unit keeps its slug, `knowledge-packs`. If the entry lands
with other words, knowledge-packs:AD-1 and knowledge-packs:AD-14 change with it.

**The Constraint this spine traces.** Scribe's ticket holds one Constraints line for the unit `knowledge-packs`: a
product built in this repository, independent and reusable, installed and used by another repository, which follows
the estate's pattern for products. knowledge-packs:AD-1, knowledge-packs:AD-2 and knowledge-packs:AD-14 implement it.
The unit has no capability line yet, so no decision here names one.

**Read in the tree on 2026-12-25,** because three decisions rest on it:

- The estate's `pixi.lock` reads `version: 7`. An environment lists, for each platform, references of the form
  `conda: <address>`; 3,197 of its 3,233 package entries are of that kind and carry neither a `name` nor a `version`
  key, so both come from the archive's file name, `<name>-<version>-<build>.conda`. The other 36 are `conda_source`
  entries, built from a path. The lock held no `pypi` entry.
- A `uv.lock` on the same machine reads `version = 1`, with `revision`, `requires-python` and `resolution-markers`
  beside its `[[package]]` tables. One of its 187 packages, the project itself, has no `version`.
- `docs-site/package-lock.json` reads `lockfileVersion: 3`. Its `packages` are keyed by path, and 8 of its 453 names
  stand at more than one version.
- The estate's one currency test judges two ways. For four pins it fails when the version it reads differs from the
  record. For the fifth, a `requires-pixi` specifier, it takes the lowest version the specifier allows and fails only
  when that is above the record. knowledge-packs:AD-7 keeps both and names them.
- The estate's own packages build with `hatchling`, and its environment held `python-build` 1.6.1, PyYAML 6.0.5,
  `packaging` 26.4 and pytest 9.2.0.

## Coupling radar

What two builders could get incompatibly wrong, and the decision that stops it.

| Shared thing | Epics that touch it | Decision |
|---|---|---|
| The shape of a pack on disk | E02, E03, E05, E06, E07, E08, E10, E11, E13 | knowledge-packs:AD-5 |
| The one file of settings and registry | All | knowledge-packs:AD-4 |
| What a reader returns | E04, E05, E09, E11, E13 | knowledge-packs:AD-6 |
| How two versions are compared | E04, E05, E11 | knowledge-packs:AD-7 |
| A finding, its code and the exit of a command | E02, E05, E06, E08, E09, E13 | knowledge-packs:AD-8 |
| Who may open the network or start a program | All | knowledge-packs:AD-3 |
| Who may write, and where | E01, E03, E07, E08, E10, E13 | knowledge-packs:AD-9 |
| The name of the folder, the package, the module and the command | All | knowledge-packs:AD-1, knowledge-packs:AD-2 |

## Design paradigm and boundaries

**A library of plain functions under a thin command line.** The product has no service, no database and no state
between commands. Each command reads files of the repository it is run in, computes, and writes files or prints. The
same input gives the same output. That is why the check can stand on a pull request, and why the page generator can
promise the same bytes (INV-11).

```mermaid
flowchart LR
    subgraph repository
      C[knowledge-packs.toml<br/>settings and registry]
      P[packs: card, pack.toml,<br/>snapshots, questions]
      V[version files:<br/>locks, manifests, any keyed file]
    end
    C --> config
    P --> contract
    V --> readers
    config --> check
    contract --> check
    readers --> check
    check --> report
    report --> cli
    contract --> scaffold
    config --> scaffold
    scaffold --> cli
    cli --> O[exit 0, 1 or 2;<br/>text or JSON]
```

**The modules, and what each may import.** The import package is `pyforge_knowledge_packs` (knowledge-packs:AD-2).

| Module | Does | May import, of the product |
|---|---|---|
| `model` | The plain data: pack, snapshot, record, pin, sighting, finding | Nothing |
| `contract` | Reads a pack from disk and judges its form (the standard) | `model` |
| `config` | Finds and reads the one file of settings and registry | `model` |
| `readers` | One reader for each kind of version file | `model` |
| `versions` | Compares two versions under a rule | `model` |
| `check` | Joins records, registry and sightings into findings | `model`, `contract`, `config`, `readers`, `versions` |
| `scaffold` | Lays a pack, the links, the skill and the first config | `model`, `contract`, `config` |
| `report` | Turns findings into text or JSON | `model` |
| `cli` | Parses arguments, calls one function, prints, exits | Every module above |
| Later: `pages`, `coverage`, `adopt` | Release Show and Share | As `check` |
| Later: `proof`, `watch` | Release Prove | As `check`, and they alone reach outside (knowledge-packs:AD-3) |

Only `cli` reads the arguments, prints and decides the exit code. No module below it prints or exits.

## AI and probabilistic boundaries

One command starts a model: the proof, in release Prove, through a harness, on a person's ask given on that call
(INV-3). Its grading is not a model's: an answer agrees when it holds the expected strings, and the grading runs again
on recorded transcripts with no session (PRD, `E10`). Nothing in release Keep starts a model, calls one or reads what
one wrote. No command writes a pack's content with a model (PRD, *Never*).

## Decisions of the first release

### knowledge-packs:AD-1 — One folder that stands alone, under the prefixed name [ADOPTED]

- **Binds:** all.
- **Prevents:** a product that cannot leave the tree it grows in, and a test that passes only inside that tree.
- **Rule:** All of the product lives in `src/domains/pyforge-knowledge-packs/`, with its own `pyproject.toml`,
  `pixi.lock`, `LICENSE` (Apache-2.0), `tests/` and the definitions of its test lanes. Nothing in it reads a path
  outside it, and it imports nothing of the estate. The folder later moves to `python-foundry` as it is. What this
  shares with the estate's other products is in steward's record of the pattern; this decision copies none of it.
- **The manifest and the lock.** `pyproject.toml` is the one manifest: it holds the package's metadata and, in its
  `[tool.pixi]` tables, the folder's own workspace, whose lock is the `pixi.lock` beside it. *From memory, pixi reads
  a workspace from `pyproject.toml`; the first Story confirms it on the estate's pixi before it relies on it. If it
  does not hold, a `pixi.toml` beside the `pyproject.toml` is the fallback, as the first product's folder has.*
- **Test:** copy the folder alone to an empty place, build, install the built package into a clean environment and run
  every lane from there (INV-1). A scan of the built package finds no import of the estate's `pyforge` namespace.

### knowledge-packs:AD-2 — One distribution, one module, one command, none of them inside the estate's namespace [ADOPTED]

- **Binds:** all.
- **Prevents:** a product that is imported as a part of the estate, or started as a sub-command of the estate's
  command.
- **Rule:** The distribution is `pyforge-knowledge-packs` (ruling 22). The import package is
  `pyforge_knowledge_packs`, a top-level package of its own; it is never `pyforge.knowledge_packs`, because the
  estate's code is imported as `pyforge`. The command is the one word `pyforge-knowledge-packs`, and
  `python -m pyforge_knowledge_packs` does the same. It is not a sub-command of the estate's `pyforge` command.
- **Runs on:** Python 3.11 and every later version that upstream still supports on the day of a release; Linux, macOS
  and Windows. 3.11 is the floor because the product reads TOML with the standard library's `tomllib`.
- **Depends on:** PyYAML and `packaging`, and nothing else at run time. Arguments are parsed with the standard
  library. *Why so few: the product is installed as a tool into repositories it does not know, and a conda-forge
  recipe for a pure Python package with two common dependencies is a short one.*
- **Test:** the built package's metadata names exactly those two requirements; an import of the top-level package
  pulls in no third module.

### knowledge-packs:AD-3 — Only two modules may reach outside, and neither is in the first release

- **Binds:** all. **Keeps:** INV-3, INV-4, INV-9.
- **Prevents:** a check that opens the network on a pull request, and a helper that starts a program in passing.
- **Rule:** No module of release Keep imports `subprocess`, `socket`, `urllib`, `http`, `ssl` or `asyncio`, or calls
  `os.system` or an `os.exec` or `os.spawn` function. In release Prove, `proof` may start one harness and `watch` may
  open one connection, and each refuses unless the person's ask is given on that call. Making a link in a link folder
  is a call of the standard library, not a program.
- **Test:** an import-contract test walks every module but `proof` and `watch` and fails on one of those imports. The
  whole suite of Keep also runs with socket creation and process creation patched to raise.

### knowledge-packs:AD-4 — One file holds a repository's settings and its registry

- **Binds:** all. **Keeps:** INV-10, INV-12, and ruling 21.
- **Prevents:** two files that must agree, and a tool that cannot find its own configuration.
- **Rule:** The file is `knowledge-packs.toml`. A command finds it in this order: the `--config` argument; the
  environment variable `PYFORGE_KNOWLEDGE_PACKS_CONFIG`; `knowledge-packs.toml` at the repository's root;
  `.agents/knowledge-packs.toml`. The repository's root is the folder that holds the file found, or for `init` the
  nearest folder above the working directory that holds `.git`. Every path in the file is relative to that root and
  must resolve inside it (knowledge-packs:AD-15).
- **Its parts:** `schema = 1`. A `[settings]` table: the skills root (`.agents/skills` unless set), the link folders,
  how a link is kept (`symlink` or `copy`), the pages folder, the page that the check's message names, the two limits
  (12 packs and 300 lines unless set), the marks the repository has retired, and the file of proof rows. Then one
  `[[pack]]` block for each pack: its name and owner, a `[[pack.snapshot]]` for each snapshot with its file and how it
  is refreshed, and under that a `[[pack.snapshot.pin]]` for each pin: its name, its reader, the file, what to look up,
  the places it speaks for, its rule, and whether the repository holds it at all. Then `[[known-gap]]` and `[[wanted]]`
  rows. No block holds a version, but for a known gap (INV-12).
- **Who writes it:** `init` writes the file once. `new` and, later, `adopt` add a block at the end as text. No command
  rewrites a line that is already there, so a person's comments and order survive, and no command writes a
  `[[known-gap]]` or a `[[wanted]]` row (INV-14; PRD `E09`, line 3).
- **The estate:** keeps its file at its own path and passes `--config`; nothing in the product knows that path.

### knowledge-packs:AD-5 — The pack contract, version 1

- **Binds:** E02, E03, E05, E06, E07, and every later epic. **Keeps:** INV-12, INV-13, INV-15 to INV-18.
- **Prevents:** two epics that each read a pack their own way.
- **Rule:** a pack is one folder under the skills root, named as its card names it:

  ```text
  <skills root>/<pack>/
    SKILL.md              the card
    pack.toml             what is true of the tool
    references/
      <snapshot>.md       one file for each snapshot, its record at its head
      questions.md        the pack's questions
  ```

- **The card.** Frontmatter with `name`, equal to the folder's name, and `description`; `license` and `compatibility`
  where wanted; and `metadata`, a map of strings, in which `knowledge-pack: "1"` marks the folder as a pack and names
  the contract version, and `draft: "true"` marks a pack not yet filled. No other field (INV-16). At most 150 lines.
- **`pack.toml`.** What travels with the pack because it is true of the tool and not of a repository: its upstream
  sources (`[[upstream]]` with the place of its releases, the pin a release is compared with, the pattern that finds a
  version in a tag, and the address of its documents where it has them), and the `packages` and `tools` the pack
  covers. *The PRD left this place to this document. It is in the pack so that a pack taken by another repository
  arrives whole (`E13`).* The scaffold lays the file and the standard judges its form.
- **A snapshot's record.** YAML frontmatter: `captured`, a quoted date; `refresh`, `addendum` or `rewrite`; and
  `verified-against`, a map of pin name to quoted version. An unquoted version is refused, because YAML reads `3.10`
  as a number.
- **Questions.** `references/questions.md` holds list items, each with an `Answer:` line, a `Source:` line that names a
  snapshot file and one of its headings, and an `Expect:` line of one or more quoted strings (scribe's AD-10).
- **Marks.** The eight marks and the rule for what counts as one are scribe's AD-10's, unchanged.
- **The contract's number.** A release lists the contract versions it reads; this release lists `1`. A card or a
  config that names another is refused with exit 2 (INV-18).
- **Test:** one fixture pack for each rule; the specification's reference validator accepts every fixture that the
  standard accepts (INV-13).

### knowledge-packs:AD-6 — A reader returns sightings, and never one bare version

- **Binds:** E04, E05, E09, E11, E13.
- **Prevents:** a reader that returns "the version" of a package that stands at three, and a check that believes it.
- **Rule:** every reader is one function from a file and a lookup to a list of **sightings**. A sighting holds the
  name, the version or none, whether it is **held** (a lock) or **declared** (a manifest's range), the file, and the
  **place**: environment, platform, group, marker or path, as the format has them. A reader never picks one sighting
  for its caller.
- **The readers of the first release** (*proposed*; the thin path may change the list):

  | Reader | Reads | Format versions it accepts | Notes |
  |---|---|---|---|
  | `pixi-lock` | `pixi.lock` | 7 | Name and version come from the archive's file name. A `conda_source` entry is a sighting with no version |
  | `uv-lock` | `uv.lock` | 1 | An entry with no `version` is a sighting with no version |
  | `pylock` | `pylock.toml` | `1.0` | `version` is optional in the format (T2) |
  | `poetry-lock` | `poetry.lock` | Lock versions 2.x | Groups and markers are places |
  | `requirements` | A requirements file | None exists | Only lines of the form `name==version`; any other line is skipped and counted |
  | `package-lock` | `package-lock.json` | 2 and 3 | The path of an entry is its place |
  | `toml-key`, `json-key`, `yaml-key` | Any such file | None | A key path; see below |
  | `text-pattern` | Any text file | None | A regular expression with one group |

- **A key path** is a list of keys joined by dots. `[n]` picks the n-th item of a list, and `[field=value]` picks the
  one row of a list whose field has that value, as in `source[name=skf].ref`. A path that matches nothing, or more
  than one row, cannot be judged.
- **An unknown format version** is refused, never guessed at: the check exits 2 and names the file and the version
  (PRD `E04`, line 3). A reader accepts a format version only when a fixture of that version stands in its tests.
- **Names** are compared as PEP 503 has them for Python packages, and exactly for every other reader.
- **Test:** a fixture file for each reader and each format version it accepts, with the reader's whole answer written
  beside it.

### knowledge-packs:AD-7 — Two rules, each with one meaning

- **Binds:** E04, E05, E11.
- **Prevents:** a `floor` that means one thing in the registry and another in the check.
- **Rule:**
  - `equal` judges **held** sightings, and a declared one only where the manifest names one exact version. It fails
    when a version the pin speaks for differs from the record.
  - `floor` judges a **declared** sighting. It takes the lowest version the manifest's range allows, and fails when
    that is above the record: the repository now asks for more than the pack was verified against. It passes while
    the lowest version is at or below the record.
  - A rule used on the other kind of sighting cannot be judged.
- **How versions compare:** as PEP 440 versions where both parse, so that `1.0` equals `1.0.0`; otherwise as exact
  strings, which is how a commit or a tag is compared. `floor` needs both to parse. A conda build string is not part
  of a version.
- **Why these two:** they are the two ways the estate's one currency test judges today (see
  [Context](#context-and-inherited-invariants)). A third rule, such as "the same minor version", waits for the PRD's
  OKR-3 to show the need.

### knowledge-packs:AD-8 — One model of a finding, and one way to an exit code

- **Binds:** E02, E05, E06, E08, E09, E13. **Keeps:** INV-7, INV-8, INV-14.
- **Prevents:** a command that prints a problem and exits 0, and two commands that word the same problem two ways.
- **Rule:** every checking function returns a list of findings and nothing else. A finding has a **code** from one
  list, a **level**, the pack, snapshot and pin it is about, the recorded and the held version and where the held one
  was read, and the next step. The levels are `finding`, `cannot-judge` and `note`.
- **The exit** is computed in `cli` alone: 2 when any item is `cannot-judge`, else 1 when any is a `finding`, else 0.
  Every item is printed whatever the exit. A `note` never changes the exit; a draft, a known gap and a pin that the
  repository does not hold are notes, and each is listed on every run.
- **The codes** are a closed list in `model`, each a short lower-case name such as `pin-moved`, `pin-not-in-registry`,
  `gap-closed`, `format-unknown`, `version-missing`, `pin-ambiguous`, `expect-missing`, `too-many-packs` and
  `lone-short-snapshot`. A code is never renamed after a release; a new one may be added.
- **A known gap** names a pack, a snapshot, a pin and two versions. It matches while the record still holds the first
  and a sighting that the pin speaks for still holds the second. A matched gap turns that pin's finding into a note.
  A gap that no longer matches is the finding `gap-closed`, so a closed gap cannot stay in the file (INV-14). A gap
  that names a statement and no pin is listed as a note and never judged (scribe's AD-10).
- **Two forms of output:** text for a person, and with `--format json` one document with `schema: 1` that holds the
  same items, so that a tool of the repository can show them without importing the product (PRD `E05`, line 4).
- **One command checks both.** `check` runs the standard and then the currency join; `--only standard` or
  `--only currency` runs one. The message for a moved pin holds the seven parts that INV-8 names.
- **Test:** for every code, a fixture that raises it and the expected exit; the text and the JSON of one run hold the
  same items.

### knowledge-packs:AD-9 — Writes are few, named and never destructive

- **Binds:** E01, E03, E07, and later E08, E10, E13. **Keeps:** INV-10.
- **Rule:** a command of release Keep writes in four places only: the config file (once, by `init`; then blocks added
  at its end), a new pack's folder under the skills root, a link in each link folder, and the product's own skill.
  It never overwrites: `init` refuses where a config exists, and `new` refuses where the pack's folder, its link or
  its block exists, each with exit 2 and nothing written. Every write is listed on standard output.
- **Links.** A link is a relative symbolic link from a link folder to the pack's folder. Where the settings say
  `copy`, the pack's files are copied instead, and the standard then fails when a copy differs from its pack.
- **Test:** a watch on the file system around each command on a fixture repository; a second run of each writing
  command changes nothing.

### knowledge-packs:AD-10 — The scaffold lays what the standard accepts as a draft

- **Binds:** E01, E03.
- **Rule:** the template of a pack is data inside the installed package, read through the standard library's resource
  interface, never from a path of a source tree. `new <tool>` forms the pack's name from the tool's name: lower case,
  every run of characters outside `a` to `z`, `0` to `9` and the hyphen turned into one hyphen, then `-knowledge`. A
  person may give another name. `init <tool>` writes the config and then calls the same function (PRD `E03`, line 4).
- **Test:** what `new` lays passes the standard as a draft, and names in its output what the draft still lacks.

### knowledge-packs:AD-11 — What the product knows of a harness is one dated table

- **Binds:** E01, and later E12.
- **Rule:** the package holds one table as data: for each harness, its name, the folder under a repository where its
  vendor documents that it looks for skills, the address of that page and the day the page was read. `init` proposes
  link folders from it. The first table holds the seven harnesses the estate serves, from T4. No other part of the
  product names a harness (PRD `E07`, line 1).
- **Why a table and not code:** T4 found one vendor's pages moved to another host and one harness's default changed.
  A row is cheap to change and easy to date.

### knowledge-packs:AD-12 — The refresh page ships in the package, and a repository may name its own

- **Binds:** E05, E06.
- **Rule:** the page that says how to refresh a pack is a Markdown file inside the package, and the product's public
  pages carry the same text. The check's message names it by its public address, or names the page that the
  repository's settings give in its place (INV-8). `refresh <pack>` prints, for each record, the pins that moved and
  both versions, and the upstream's page of changes where `pack.toml` names one. It writes nothing.

### knowledge-packs:AD-13 — The product's own skill is laid like a pack, and is none

- **Binds:** E07.
- **Rule:** the skill is a folder inside the package, `pyforge-knowledge-packs/SKILL.md`, in the form of the Agent
  Skills specification. A command lays it into the skills root with a link in each link folder. Its `metadata` holds
  the release that laid it and no `knowledge-pack` key, so no command counts it as a pack. The check adds a note when
  the laid skill is of an older release than the installed product.

### knowledge-packs:AD-14 — Built from the folder, tagged with the prefix, published to PyPI first [ADOPTED]

- **Binds:** E01, and every release. **Keeps:** INV-2, INV-6. **Implements:** rulings 17 and 22, and the pattern.
- **Rule:** the build backend is `hatchling`, as the estate's own packages have. The version is calendar-based,
  `YYYY.M.D`, written once in `pyproject.toml`; a second release on one day takes a fourth part. The tag is
  `pyforge-knowledge-packs-<version>`.
- **The release workflow** is one ordinary workflow file of its own, not a reusable one, because PyPI's trusted
  publishing does not accept a reusable workflow as the publisher (T3). It starts on tags that match
  `pyforge-knowledge-packs-[0-9]+.[0-9]+.[0-9]+*` and on no other, so the estate's bare version tag and another
  product's tag never start it. It builds the sdist and the wheel from the folder, installs the wheel into a clean
  environment and runs the lanes, publishes to PyPI through an environment of this product's own with the PyPA action,
  which makes attestations by default (T3), and attaches the same two files to a release on GitHub that is not marked
  as the latest.
- **conda-forge** comes later and on the operator's explicit ask. Its recipe takes the sdist from PyPI, so that its
  version is read from PyPI and not from this repository's tags (T3).
- **What starts the test lanes on a pull request in this repository** is open, as it is for the first product: a
  workflow with a path filter on the folder is the plain answer, and how the estate's local gate learns of it is
  steward's to say.

### knowledge-packs:AD-15 — A pack is data, and a path stays inside the repository

- **Binds:** all. **Keeps:** INV-16, INV-17.
- **Rule:** no command executes, imports or evaluates anything it finds in a pack or in the config. YAML is read with
  the safe loader. Every path that comes from the config or from a card is resolved, and a path that leaves the
  repository's root, by `..` or through a link, cannot be judged: exit 2, with the path named. A link in a link folder
  must point into the skills root. A pattern given to `text-pattern` is the repository's own and runs on the
  repository's own files; the reader reads at most a size that the settings bound.
- **Test:** fixtures with a path that escapes, a link that escapes and a card with a field outside the specification.

## Decisions for later releases

Each fixes only what release Keep must not block. The epic that builds it may add to it.

### knowledge-packs:AD-16 — Pages are a pure function of four inputs (Show)

- **Binds:** E08. **Keeps:** INV-11.
- **Rule:** `pages` writes `index.md` (the catalog), `<pack>.md` (the card) and `<pack>--<snapshot>.md` into the pages
  folder, from the config, the packs, the proof rows and the list of tools, and from nothing else. Packs and rows are
  written in the order of their names. No page holds a date of generation or anything read from a version file.
  `--check` compares and writes nothing.

### knowledge-packs:AD-17 — Coverage reads declared names through the same readers (Show)

- **Binds:** E09.
- **Rule:** the tools a repository uses are the **declared** sightings of manifest readers, which this epic adds
  (`pixi-toml`, `pyproject`, `package-json`; *proposed*), or the names in a list file that the settings name: one name
  to a line, a line that starts with `#` ignored, and a line in square brackets naming a group. A package that a pack
  names and no such source holds is a note, not a finding (PRD `E09`, line 2).

### knowledge-packs:AD-18 — The harness table gains evidence, as files (Prove)

- **Binds:** E12.
- **Rule:** the table of knowledge-packs:AD-11 gains, for each harness, a level and the file that is its evidence: a
  note of a person's sighting with the harness's version and the day, or the proof rows. A row with no file stands at
  "documented".

### knowledge-packs:AD-19 — The proof drives a harness through one small adapter (Prove)

- **Binds:** E10. **Keeps:** INV-3, INV-10.
- **Rule:** `proof` is the one module that starts a program. For each harness it knows, an adapter says three things:
  how to start one session with one question in a given folder, how to limit the session to tools that read and search
  files, and how to read from the session's transcript which files it opened. A harness for which the second or the
  third cannot be said has no adapter, and is proved by hand from transcripts a person captures (PRD `E10`, lines 3
  and 5). The first adapter is for Claude Code. The two scratch copies are made under a folder the person names, from
  the repository's tracked files, neither with the questions file.
- **Not fixed here:** the flags of any harness. T4 read them on one day, and the epic reads them again.

### knowledge-packs:AD-20 — The watch asks public release lists, and nothing else (Prove)

- **Binds:** E11. **Keeps:** INV-3.
- **Rule:** `watch` is the one module that opens the network, with the standard library alone. It asks only the
  places that a pack's `pack.toml` names, sends nothing of the repository, and is tested on recorded answers. An
  answer that is refused or limited is "could not read", exit 2, never "nothing newer".

### knowledge-packs:AD-21 — Taking a pack adds a block, and maps its pins (Share)

- **Binds:** E13.
- **Rule:** `adopt <pack>` reads a pack that is already under the skills root, adds its `[[pack]]` block to the
  config, and writes one `[[pack.snapshot.pin]]` for each pin of each record with its reader left empty. An empty
  reader is a finding until a person fills it or sets the pin as not held. It downloads nothing.

## Alternatives considered

| Decision | Option not taken | Why not |
|---|---|---|
| knowledge-packs:AD-2 | The module inside the estate's `pyforge` namespace, `pyforge.knowledge_packs` | The product would be imported as a part of the estate, and INV-1 could not be checked |
| knowledge-packs:AD-2 | A command-line library, for nicer help | One more dependency in every repository that installs the tool, for a dozen commands |
| knowledge-packs:AD-2 | Support for Python 3.10 and older | No `tomllib`; upstream support for 3.10 ended in 2026, from memory |
| knowledge-packs:AD-4 | Two files, settings and registry, as the PRD's words suggest | Two things to find and to keep in step, for no gain |
| knowledge-packs:AD-4 | Settings in `pyproject.toml` | A repository with no Python project has none (PRD `E01`, line 3) |
| knowledge-packs:AD-4 | A library that rewrites TOML and keeps comments | One more dependency; adding a block at the end needs none |
| knowledge-packs:AD-5 | Upstream sources and covered packages in the registry, as scribe's AD-10 has them | A pack taken by another repository would arrive without them |
| knowledge-packs:AD-5 | Those facts in the card's `metadata` | The specification makes `metadata` a map of strings; lists do not fit |
| knowledge-packs:AD-6 | One library that reads every lock | T2 found none that reads the set |
| knowledge-packs:AD-6 | Calling a scanner program for the versions | A program to install in every repository, and INV-9 forbids starting one in a check |
| knowledge-packs:AD-6 | Asking each repository for an export in one form | The PRD's *Alternatives considered* rejects it: five of the estate's six sources are in no package lock |
| knowledge-packs:AD-7 | `floor` as "the held version is at or above the record" | Not what the estate's test means by it, and it would pass on any upgrade, which is what the check exists to catch |
| knowledge-packs:AD-8 | A finding outranks "cannot judge" in the exit code | INV-7 forbids a green or a merely red answer for something that was not read; 2 says the run is incomplete |
| knowledge-packs:AD-9 | Copies by default, for Windows | A copy can go stale without a word; a link cannot. `copy` is a setting, and the standard then compares |
| knowledge-packs:AD-14 | A lock made by another tool than pixi | The first product's folder has a pixi lock; one way for both |
| knowledge-packs:AD-14 | A tag without the prefix | The operator's rule for every product, as the first product's session reports it |

## Consistency conventions

- **Words.** The nouns are the PRD's: pack, card, snapshot, record, pin, question, registry, reader, known gap, draft,
  link folder, catalog. This document adds **sighting** (knowledge-packs:AD-6), **finding** and **note**
  (knowledge-packs:AD-8), and **config** for the one file of knowledge-packs:AD-4.
- **Commands** are one verb after the command's name. Their names are the design system's to settle; this document
  uses the PRD's placeholders.
- **Exit codes** are 0, 1 and 2 for every command, with the meanings of INV-7. For a command that judges nothing, 2
  means that it refused or could not do what was asked.
- **Output.** What a person reads goes to standard output, one item to a line, with paths relative to the
  repository's root and written with forward slashes on every system. Nothing is coloured unless the output is a
  terminal. Standard error holds only what stopped the command.
- **Files.** UTF-8, read and written; a line ends with a line feed. Lists that a command writes are sorted by name.
- **Dates** in a record are `YYYY-MM-DD`. A version of the product is `YYYY.M.D`.
- **No clock, no host name, no user name** in anything a command writes, the proof's row excepted, which holds the
  day of the run.

## Stack

| Name | Version | Seen in |
|---|---|---|
| Python | 3.11 and later; the estate's own environment held 3.14.10 | `pixi.lock`, 2026-12-25 |
| PyYAML | 6.0.5 there; the floor is set at the first Story | `pixi.lock` |
| packaging | 26.4 there. From 26.0 it also parses `pylock.toml` (T2, medium confidence), which the `pylock` reader may use | `pixi.lock`; T2 |
| hatchling, to build | The version the estate's packages build with; not in the environment that was read | `src/shared/packages/pyforge-core/pyproject.toml` |
| python-build, to build in a lane | 1.6.1 | `pixi.lock` |
| pytest, for the lanes | 9.2.0 | `pixi.lock` |
| pixi, for the folder's own lock | 0.85.0 in the lock; 0.87.0 on the workstation | `pixi.lock`; the workstation |
| The Agent Skills specification's reference validator, in one test lane only | Not pinned yet; it calls itself a demonstration (T1) | T1 |

Nothing else is needed at run time. No row of this table was compared with the newest release; each is read again
before the Story that needs it.

## Structural seed and operations

### Folders

```text
src/domains/pyforge-knowledge-packs/
  pyproject.toml  pixi.lock  LICENSE  README.md
  src/pyforge_knowledge_packs/
    model.py  contract.py  config.py  versions.py  check.py  scaffold.py  report.py  cli.py
    readers/            one module for each reader
    data/               the pack template, the skill, the refresh page, the harness table
  tests/
    unit/               each module by itself
    fixtures/           one small repository for each reader, each rule and each finding code
    isolation/          the import contract, and the suite with sockets and processes closed
    built/              what runs against the installed wheel in a clean environment
  contracts/            the schemas of the contract index
```

### Gates before a release

- **Alone:** the folder, copied by itself, builds; the wheel installs into a clean environment; every lane passes
  from there, on Linux, macOS and Windows and on the oldest and the newest Python that knowledge-packs:AD-2 names.
- **Closed:** the import contract of knowledge-packs:AD-3 passes, and the suite of Keep passes with sockets and
  processes closed.
- **True to its fixtures:** every reader gives the written answer for every fixture of every format version it
  accepts; every finding code has a fixture; the specification's validator accepts what the standard accepts.
- **On the estate's own tree:** the wheel, installed outside this repository's environment, runs `check` on a copy of
  this repository, and its sightings for the estate's six kinds of source are compared by hand with what the estate's
  one currency test reads. This is a rehearsal by hand, not a lane, until the estate has packs.
- **Supply:** the package's licence scan, the sdist's contents listed and read, the attestations made.

### What must be proved first

The thin path, on fixtures and on a copy of this repository, before any other work of Keep. Each trial ends in a
short written result.

| Trial | Question | If the answer is no |
|---|---|---|
| **Readers** | Do `pixi-lock`, `uv-lock` and `package-lock` give the right sightings, with their places, on this repository's real lock, on the `uv.lock` that was read, and on `docs-site/package-lock.json`? | The reader that fails leaves the first release; if `pixi-lock` fails, the estate cannot adopt and Keep waits |
| **Keys** | Can `toml-key`, `json-key` and `yaml-key`, with the key path of knowledge-packs:AD-6, read the estate's five sources that are no package lock? | The key path grows, here, before a second reader is written around it |
| **Join** | Does the join of knowledge-packs:AD-8 give the same answer as the estate's one currency test on its five pins, and red after each pin is moved in a copy? | The rules of knowledge-packs:AD-7 are wrong, and are changed before anything rests on them |
| **Alone** | Does the folder build by itself, and does the wheel run in a clean environment on the three systems, links included? | The `copy` setting becomes the default on the system that fails, and the decision says so |

## Contract index

Each file is to be written by its owning epic under the folder's `contracts/`. None exists yet.

| Contract | Owner | Readers |
|---|---|---|
| The pack, version 1: card, `pack.toml`, record, questions | E02 | Every epic; scribe's recall (the estate's Story 52.1), which reads packs without importing the product |
| The config, schema 1 | E04 | Every epic; the estate's wiring |
| A sighting | E04 | E05, E09, E11, E13 |
| A finding, its codes, and the JSON output, schema 1 | E05 | E02, E06, E08, E09; a repository's own tools |
| The harness table | E01 | E07, E12 |
| The proof row | E10 | E08 |

## Capability map

| Epic | Decisions that bind it |
|---|---|
| All | knowledge-packs:AD-1, knowledge-packs:AD-2, knowledge-packs:AD-3, knowledge-packs:AD-4, knowledge-packs:AD-15 |
| E01 Install and prepare | knowledge-packs:AD-9, knowledge-packs:AD-10, knowledge-packs:AD-11, knowledge-packs:AD-14 |
| E02 The standard | knowledge-packs:AD-5, knowledge-packs:AD-8 |
| E03 The scaffold | knowledge-packs:AD-5, knowledge-packs:AD-9, knowledge-packs:AD-10 |
| E04 Registry and readers | knowledge-packs:AD-6, knowledge-packs:AD-7 |
| E05 The currency check | knowledge-packs:AD-6, knowledge-packs:AD-7, knowledge-packs:AD-8, knowledge-packs:AD-12 |
| E06 The refresh procedure | knowledge-packs:AD-8, knowledge-packs:AD-12 |
| E07 The skill | knowledge-packs:AD-9, knowledge-packs:AD-11, knowledge-packs:AD-13 |
| E08 Pages | knowledge-packs:AD-8, knowledge-packs:AD-16 |
| E09 Coverage | knowledge-packs:AD-6, knowledge-packs:AD-17 |
| E10 The proof | knowledge-packs:AD-19 |
| E11 The upstream watch | knowledge-packs:AD-6, knowledge-packs:AD-7, knowledge-packs:AD-20 |
| E12 Harness evidence | knowledge-packs:AD-11, knowledge-packs:AD-18 |
| E13 Taking a pack | knowledge-packs:AD-6, knowledge-packs:AD-8, knowledge-packs:AD-21 |

## Where this document and the PRD differ

| The PRD says | This document says | Which stands |
|---|---|---|
| "a registry and the settings" (`E01`), as two things | One file holds both (knowledge-packs:AD-4) | This document; the PRD's words are followed in its next version |
| Whether a pack's upstream sources and covered packages live in the pack or in the registry is the spine's | In the pack, in `pack.toml` (knowledge-packs:AD-5) | This document, as the PRD asked |
| A pin that names no place is judged when the reader finds one version (`E04`, line 2) | The same, and it follows from knowledge-packs:AD-6 | Both agree |
| The folder is `src/domains/<slug>/` and the tag `<slug>-YYYY.M.D`, with the unit's slug | Both carry the prefix (see [Context](#context-and-inherited-invariants)) | This document, once steward's record holds the rule |
| Up to version 1.4.0 the PRD said that a floor "never goes red on a breaking change", and the press release that such a pin stays green "while the library moves up" | `floor` judges the lowest version a manifest allows (knowledge-packs:AD-7) | This document; the PRD is corrected in 1.4.1 and the press release in 1.2.1 |
| A draft is exempt from three rules of the standard (`E02`, line 9) | The same; a draft is a `note` and its missing parts are notes (knowledge-packs:AD-8) | Both agree |

## Explicitly deferred decisions

| Decision | Deferred to | Because |
|---|---|---|
| The names of the commands, the wording of messages, a short second name for the command | The design system | They are what a person sees |
| The floor of each dependency | The first Story | It needs a solve on three systems |
| Whether pixi reads the folder's workspace from `pyproject.toml` | The first Story (knowledge-packs:AD-1) | From memory only |
| The flags of each harness | `E10` | They change, and T4 read them on one day |
| Which release lists the watch can ask, beyond a tag list and PyPI | `E11` | No epic of Keep needs it |
| A third rule for a pin | After three months of the estate's use | The PRD's OKR-3 measures the need |
| How the estate's local gate learns of the product's lanes | Steward | The first product left the same question open |

## Open questions

| Question | Who | By when |
|---|---|---|
| Does steward's record of the pattern land with the prefix rule as reported, for the folder and the tag? | The first product's session writes it; the operator has ruled it there | Before the first code |
| Is the folder's lock a pixi lock, as the first product's is, though the product itself is published to PyPI? | Operator, on this document's proposal | Before the first code |
| May the product depend on PyYAML and `packaging`, and on nothing else? | Operator, on this document's proposal | Before the first code |
| Who owns the PyPI project, and under which account is it registered? | Operator | Before the first release |
| Does the estate keep its config at `docs/governance/knowledge-packs.toml` and pass `--config`, or move it to the root? | Scribe's architect, in the rewrite of scribe 50.1 | The estate's adoption |

## Assumptions

Nobody has confirmed these.

- The list of readers, the format versions each accepts, the key path, and the names of the finding codes.
- Python 3.11 as the floor, and the two dependencies.
- The name and the places of the config file, and its parts.
- `pack.toml` as the name of the file that travels with a pack.
- That the thin path's four trials are enough to start the rest of Keep.
- That pixi reads a workspace from `pyproject.toml`, and that upstream support for Python 3.10 has ended: both from
  memory.
- That the prefix rule for the folder and the tag stands as the first product's session reports it.
