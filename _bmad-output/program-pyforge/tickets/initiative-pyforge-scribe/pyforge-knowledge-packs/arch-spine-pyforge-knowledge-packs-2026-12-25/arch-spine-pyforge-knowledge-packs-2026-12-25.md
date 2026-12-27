---
title: "pyforge-knowledge-packs: the spine under E01 to E13"
template: arch-spine
label: "Architecture Spine"
version: 1.8.0
category: delivery
status: draft
created: "2026-12-25"
updated: "2026-12-25"
sources:
  - docs/dreams/pyforge-knowledge-packs.md
  - "docs/dreams/pyforge-steward.md (the entry of 2026-12-25, A product is built here, stands alone and moves as it is)"
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prfaq-pyforge-knowledge-packs-2026-12-25/prfaq-pyforge-knowledge-packs.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/reviews/review-spine-2026-12-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t2-version-files.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t3-publishing-channels.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t4-harness-loading.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t5-estate-prior-art.md
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md (decision AD-10)"
  - ".agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py (read for how the estate judges a pin today)"
  - "pixi.lock, pixi.toml, docs-site/package-lock.json and src/shared/packages/pyforge-core/pyproject.toml (read for their shape and versions, 2026-12-25)"
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md (the first product's spine, read for form only)"
---

# pyforge-knowledge-packs: the spine under E01 to E13

**What it is.** One open-source command-line tool that a repository installs. It lays knowledge packs in the form
agents load as skills, holds each pack to one standard, and fails a pull request when the repository has moved past
the versions a pack was verified against. Nothing of it is built. This document fixes what several epics share, so
that each epic can be built by itself. It fixes little else.

The **PRD** is [version 1.7.1](../prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md); its invariants
are cited as INV-1 to INV-18, its epics as `E01` to `E13` and its releases as Keep, Show, Prove and Share. "Ruling
19" means number 19 of the [Dream's](../../../../../../docs/dreams/pyforge-knowledge-packs.md) operator rulings. T2 to T5 are
the research digests, as the PRD cites them. A decision of this document is headed and cited `pyforge-knowledge-packs:AD-n`,
because a bare `AD-n` in this initiative is scribe's own. One independent session read version 1.0.0 and a second one
checked version 1.1.0; [their findings and the answers](../reviews/review-spine-2026-12-25.md) are beside this
document, and nobody has read this version as it
stands. [The review of the planning set](../reviews/review-planning-2026-12-25.md) read it before its last fixes.

**What binds a builder of the first release, Keep:**

- the order of work: the [thin path](#what-must-be-proved-first) is built and read before the rest of Keep;
- [Design paradigm and boundaries](#design-paradigm-and-boundaries) and the decisions pyforge-knowledge-packs:AD-1 to
  pyforge-knowledge-packs:AD-15;
- the [conventions](#consistency-conventions), the versions in [Stack](#stack), the [folders](#folders) and the
  [contract index](#contract-index);
- the [gates before a release](#gates-before-a-release).

Each decision names the epics that it binds. The [capability map](#capability-map) lists the decisions of each epic.
The decisions for [later releases](#decisions-for-later-releases) are written as far as is known today (ruling 29 of
the Dream). Each release's plan is revisited before it is built.

`[ADOPTED]` marks a decision whose title names a choice that a ruling or the pattern for products settled; the rest of
its rule is this document's. *Proposed* marks a value that is this document's and that nobody has ruled.
"From memory" marks a statement that was not checked against a file or a page for this document.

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
| A pack is an Agent Skill | Rulings 1 and 4; INV-13 | pyforge-knowledge-packs:AD-5 |
| Built in this repository, in one folder that stands alone and moves as it is | Rulings 9 to 11; the pattern for products; INV-1 | pyforge-knowledge-packs:AD-1 |
| Apache-2.0 | Ruling 14; INV-5 | pyforge-knowledge-packs:AD-1 |
| PyPI first, conda-forge later on the operator's ask | Ruling 17 | pyforge-knowledge-packs:AD-14 |
| The package and the command are `pyforge-knowledge-packs` | Ruling 22 | pyforge-knowledge-packs:AD-2 |
| The first release holds `E01` to `E07`, and is offered outside the estate | Rulings 19 and 23 | The whole of [Decisions of the first release](#decisions-of-the-first-release) |
| No index of the packs | Ruling 20 | No decision: nothing in this document builds one |
| Twelve packs and 300 lines are defaults a repository may change, and the check prints the numbers in force | Rulings 8 and 21 | pyforge-knowledge-packs:AD-4, pyforge-knowledge-packs:AD-8 |
| A step that starts a model session or sends anything outside runs on a person's ask, each time | The Dream's last Constraint; INV-3 | pyforge-knowledge-packs:AD-3, pyforge-knowledge-packs:AD-19, pyforge-knowledge-packs:AD-20 |

**Every invariant has a decision.** INV-1: pyforge-knowledge-packs:AD-1. INV-2 and INV-6: pyforge-knowledge-packs:AD-14. INV-3,
INV-4 and INV-9: pyforge-knowledge-packs:AD-3. INV-5: pyforge-knowledge-packs:AD-1. INV-7, INV-8 and INV-14: pyforge-knowledge-packs:AD-8.
INV-10: pyforge-knowledge-packs:AD-9. INV-11: pyforge-knowledge-packs:AD-16. INV-12: pyforge-knowledge-packs:AD-4. INV-13 and INV-15 to
INV-18: pyforge-knowledge-packs:AD-5.

**The folder and the tag carry the prefix.** The operator ruled on 2026-12-25, for every product, that a product's
folder under `src/domains/` and its release tag carry the `pyforge-` prefix as its package does; steward's record of
the pattern holds the ruling (`docs/dreams/pyforge-steward.md`, *Every product's package, folder and release tag carry
the brand's prefix*). So the folder is `src/domains/pyforge-knowledge-packs/` and the tag is
`pyforge-knowledge-packs-<version>`. The Spec unit keeps its slug, `pyforge-knowledge-packs`.

**The Constraints this spine traces.** Scribe's ticket holds two Constraints lines for the unit `pyforge-knowledge-packs`: it is
a product built in this repository, independent and reusable, installed and used by another repository, which follows
the estate's pattern for products; and the PRD's invariants bind each of its epics. pyforge-knowledge-packs:AD-1,
pyforge-knowledge-packs:AD-2 and pyforge-knowledge-packs:AD-14 implement the first. The unit's thirteen capability lines,
`KNWPCK-CAP-1` to `-13`, were registered after this document was first written; the decisions here cite the PRD's epics
and invariants.

**Read in the tree on 2026-12-25,** because several decisions rest on it:

- The estate's `pixi.lock` reads `version: 7`. An environment lists, for each platform, references of the form
  `conda: <address>`. 3,197 of its 3,233 package entries are of that kind and carry neither a `name` nor a `version`
  key, so both come from the archive's file name: 3,166 end in `.conda` and 31 in `.tar.bz2`, and every one splits
  from the right into name, version and build on two hyphens. The other 36 are `conda_source` entries of the form
  `<name>[<hex>] @ <path>`, with no version. The lock held no `pypi` entry.
- In that lock one package stands at more than one version: of its 34 environments, nine hold `rattler-build`
  0.81.0, one, `grayskull`, holds 0.76.1, and the rest hold none.
- The `uv.lock` of a checkout of the public project `kedro-dagster`, on the operator's machine, reads `version = 1`, with `revision`,
  `requires-python` and `resolution-markers` beside its `[[package]]` tables. One of its 187 packages, the project
  itself, has no `version`.
- `docs-site/package-lock.json` reads `lockfileVersion: 3`. Its `packages` are keyed by path, and 8 of its 453 names
  stand at more than one version.
- The estate's one currency test reads five pins. For two it takes the **highest** version of a package anywhere in
  the lock, whatever the environment. For one it reads a requirement string, `conda-smithy==<version>`, and takes its
  exact version. For one it reads a specifier, `requires-pixi = ">=0.85.0"`, takes the highest of its lower bounds,
  and fails only when that is above the record. For the last it reads the first item of a list in a YAML file.
- The estate's own packages build with `hatchling`. Its environment `pyforge-guild`, on `linux-64`, held
  `python-build` 1.6.1, PyYAML 6.0.5, `packaging` 26.4 and pytest 9.2.0; other environments of the lock hold other
  versions.

## Coupling radar

What two builders could get incompatibly wrong, and the decision that stops it.

| Shared thing | Epics that touch it | Decision |
|---|---|---|
| The shape of a pack on disk, and what the standard refuses | E02, E03, E05 to E13 | pyforge-knowledge-packs:AD-5 |
| The one file of settings and registry, its keys, and the repository's root | All | pyforge-knowledge-packs:AD-4 |
| What a reader returns, and what kind of value it found | E04, E05, E09, E11, E13 | pyforge-knowledge-packs:AD-6 |
| How two versions are compared, and what a place is | E04, E05, E11 | pyforge-knowledge-packs:AD-7 |
| The join, a finding, its code and level, and the exit of a command | E02, E05, E06, E08, E09, E13 | pyforge-knowledge-packs:AD-8 |
| Who may open the network or start a program | All | pyforge-knowledge-packs:AD-3 |
| Who may write, where, and what may be written twice | E01, E03, E07, E08, E10, E13 | pyforge-knowledge-packs:AD-9 |
| The name of the folder, the package, the module and the command | All | pyforge-knowledge-packs:AD-1, pyforge-knowledge-packs:AD-2 |

## Design paradigm and boundaries

**A library of plain functions under a thin command line.** The product has no service, no database and no state
between commands. Each command reads files of the repository it is run in, computes, and writes files or prints. The
same input gives the same output. That is why the check can stand on a pull request, and why the page generator can
promise the same bytes (INV-11).

```mermaid
flowchart LR
    subgraph repository
      C[pyforge-knowledge-packs.toml<br/>settings and registry]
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

**The modules, and what each may import.** The import package is `pyforge_knowledge_packs` (pyforge-knowledge-packs:AD-2).

| Module | Does | May import, of the product |
|---|---|---|
| `model` | The plain data: pack, snapshot, record, pin, sighting, finding, and the list of finding codes | Nothing |
| `contract` | Reads a pack from disk and judges its form (the standard) | `model` |
| `config` | Finds the repository's root and the one file, and reads it | `model` |
| `readers` | One reader for each kind of version file | `model` |
| `versions` | Compares two versions under a rule | `model` |
| `check` | Joins records, registry and sightings into findings | `model`, `contract`, `config`, `readers`, `versions` |
| `scaffold` | Lays a pack, the links, the skill and the first config | `model`, `contract`, `config` |
| `report` | Turns findings into text or JSON | `model` |
| `cli` | Parses arguments, calls one function, prints, exits | Every module above |
| Later: `pages`, `coverage`, `adopt` | Releases Show and Share | As `check` |
| Later: `proof`, `watch` | Release Prove | As `check`, and they alone reach outside (pyforge-knowledge-packs:AD-3) |

Only `cli` reads the arguments, prints and decides the exit code. No module below it prints or exits.

## AI and probabilistic boundaries

One step starts a model: the sessions of the proof, in release Prove, through a harness, on a person's ask given on
that call (INV-3). Its grading is not a model's: an answer agrees when it holds the expected strings, and the grading
runs again on recorded transcripts with no session and no ask (PRD, `E10`). Nothing in release Keep starts a model,
calls one or reads what one wrote. No command writes a pack's content with a model (PRD, *Never*).

## Decisions of the first release

### pyforge-knowledge-packs:AD-1 — One folder that stands alone [ADOPTED]

- **Binds:** all.
- **Prevents:** a product that cannot leave the tree it grows in, and a test that passes only inside that tree.
- **Rule:** All of the product lives in one folder, with its own `pyproject.toml`, lock, `LICENSE` (Apache-2.0),
  `tests/` and the definitions of its test lanes. Nothing in it reads a path outside it, and it imports nothing of the
  estate. The folder later moves to `python-foundry` as it is. What this shares with the estate's other products is in
  steward's record of the pattern; this decision copies none of it.
- **The folder's name** is `src/domains/pyforge-knowledge-packs/` (the pattern; see
  [Context](#context-and-inherited-invariants)).
- **The manifest and the lock** (the lock is ruled, ruling 31; the rest *proposed*). `pyproject.toml` is the one manifest: it holds the package's metadata
  and, in its `[tool.pixi]` tables, the folder's own workspace, whose lock is the `pixi.lock` beside it, as the first
  product's folder has a pixi lock. *From memory, pixi reads a workspace from `pyproject.toml`; the first Story
  confirms it on the estate's pixi before it relies on it. If it does not hold, a `pixi.toml` beside the
  `pyproject.toml` is the fallback.*
- **Test:** copy the folder alone to an empty place, build, install the built package into a clean environment and run
  every lane from there (INV-1). A scan of the built package finds no import of the estate's `pyforge` namespace.

### pyforge-knowledge-packs:AD-2 — One distribution, one module, one command, none of them inside the estate's namespace [ADOPTED]

- **Binds:** all.
- **Prevents:** a product that is imported as a part of the estate, or started as a sub-command of the estate's
  command.
- **Rule:** The distribution is `pyforge-knowledge-packs` (ruling 22). The import package is
  `pyforge_knowledge_packs`, a top-level package of its own; it is never `pyforge.knowledge_packs`, because the
  estate's code is imported as `pyforge`. The command is the one word `pyforge-knowledge-packs`, and
  `python -m pyforge_knowledge_packs` does the same. It is not a sub-command of the estate's `pyforge` command.
- **`--version`** prints the release, the contract versions and the config schema that the release reads (PRD `E01`,
  line 6).
- **Runs on** (*proposed*): Python 3.11 and every later version that upstream still supports on the day of a
  release; Linux, macOS and Windows. 3.11 is the floor because the product reads TOML with the standard library's
  `tomllib`.
- **Depends on** (ruling 32): PyYAML and `packaging`, and nothing else at run time; a third library needs the operator's yes. Arguments are parsed with the
  standard library. *Why so few: the product is installed as a tool into repositories it does not know, and a
  conda-forge recipe for a pure Python package with two common dependencies is a short one.*
- **Test:** the built package's metadata names exactly those two requirements.

### pyforge-knowledge-packs:AD-3 — Only two modules may reach outside, and neither is in the first release

- **Binds:** all. **Keeps:** INV-3, INV-4, INV-9.
- **Prevents:** a check that opens the network on a pull request, and a helper that starts a program in passing.
- **Rule:** No command of release Keep opens a network connection or starts a program. Finding the repository's root,
  reading files and making a link are calls of the standard library on the file system; none of them starts `git`.
  In release Prove two steps reach outside, and each refuses unless the person's ask is given on that call: the step
  of `proof` that makes the scratch copies and runs the sessions, which may start `git` and one harness; and `watch`,
  which may ask the release lists that the packs name. The grading step of `proof` reaches nowhere and needs no ask.
- **Two guards, one cheap and one true.** The cheap one: an import-contract test fails when a module of the product,
  other than `proof` and `watch`, imports `subprocess`, `socket`, `urllib`, `http`, `ssl`, `asyncio`, `ftplib`,
  `smtplib`, `multiprocessing` or `webbrowser`, or names `os.system`, `os.popen`, `os.fork` or an `os.exec`,
  `os.spawn` or `os.posix_spawn` function. It sees the product's own lines only, not what a dependency imports. The
  true one is a gate: the installed commands of Keep run, on Linux, inside a sandbox of the operating system that has
  no network and refuses the start of a process, and each ends as it does outside (INV-9's own check). The first
  Story picks the sandbox tool.

### pyforge-knowledge-packs:AD-4 — One file holds a repository's settings and its registry, and the root does not depend on it

- **Binds:** all. **Keeps:** INV-12, and ruling 21.
- **Prevents:** two files that must agree, a tool that cannot find its own configuration, and paths that mean one
  thing at the root and another in a sub-folder.
- **The repository's root** is found first, the same way by every command: the folder given by `--root`; else the
  nearest folder at or above the working directory that holds an entry named `.git`, a folder or a file; else the
  working directory. Every path in the config, and every path a command prints, is relative to that root, wherever
  the config file itself sits. A relative path given on the command line or in the environment variable is read
  against the working directory, as any argument is.
- **The file** is `pyforge-knowledge-packs.toml`. A command finds it in this order: the `--config` argument; the environment
  variable `PYFORGE_KNOWLEDGE_PACKS_CONFIG`; `pyforge-knowledge-packs.toml` at the root; `.agents/pyforge-knowledge-packs.toml` under
  the root. A file named by the argument or the variable that does not exist cannot be judged, and nothing else is
  tried. A config **exists** when this order finds one. `check`, `new`, `links`, `skill` and `refresh` need one and
  exit 2 without it (`config-missing`); `init`, `page`, `--version` and `--help` need none. `init` writes
  `pyforge-knowledge-packs.toml` at the root, or the path given with `--config`.
- **Its keys** (*proposed*; the owner is `E01`, which writes the first file):

  | Where | Key | Holds | Unless set |
  |---|---|---|---|
  | top | `schema` | The config's schema number | Required; this release reads `1` |
  | `[settings]` | `skills-root` | The folder that holds the packs | `.agents/skills` |
  | | `link-folders` | A list of folders in which each pack gets a link | Empty |
  | | `links` | `symlink` or `copy` | `symlink` |
  | | `pages-folder` | Where `pages` writes (Show) | None; `pages` then refuses |
  | | `refresh-page` | A page of the repository's own that the check's message names | The product's page |
  | | `max-packs`, `min-snapshot-lines` | The two limits of ruling 8 | 12 and 300 |
  | | `retired-marks` | Marks the standard refuses in a snapshot refreshed by rewrite | Empty |
  | | `template` | A folder of the repository that replaces the packaged pack template | The packaged one |
  | | `max-read-bytes` | The largest file a reader opens | 64 MiB |
  | | `proofs-file`, `tools-list`, `manifests`, `publish-snapshots` | Used from Show and Prove on (pyforge-knowledge-packs:AD-16 to pyforge-knowledge-packs:AD-19) | None |
  | `[[pack]]` | `name`, `owner`, and from `adopt` on `origin` | One block for each pack | Required: `name` |
  | `[[pack.snapshot]]` | `file` | The snapshot's file name under the pack's `references/` | Required |
  | `[[pack.snapshot.pin]]` | `name` | The pin's name, as the record has it | Required |
  | | `held` | `false` where the repository does not hold this pin at all | `true` |
  | | `reader`, `file`, `lookup` | Which reader, which file, and the package name, key path or pattern | Required where `held`; `adopt` leaves them out until a person fills them (`pin-unmapped`) |
  | | `value` | For a key or pattern reader: `version` or `requirement` (pyforge-knowledge-packs:AD-6) | `version` |
  | | `rule` | `equal` or `floor` | `equal` |
  | | `environments`, `platforms`, `groups`, `markers`, `paths` | The places the pin speaks for: lists of exact strings | Empty: every place |
  | `[[known-gap]]` | `pack`, `snapshot`, `pin` or `statement`, `recorded`, `tree`, `reason`, `since` | A difference a person accepted | All required, but `pin` or `statement` |
  | `[[wanted]]` | `tool`, `reason` | A tool the owner wants covered (Show) | |

  How a snapshot is refreshed is in the snapshot's own record and nowhere in this file. No block holds a version, but
  for a known gap (INV-12).
- **The schema.** The table above is schema `1` in full, the keys of later releases among it: the first release
  accepts them all and uses its own. Any change to the set of keys or to what one means raises the number, and a
  release reads every schema it lists. An unknown key in a known schema is a typing error and is refused. An unknown
  `schema` cannot be judged (`contract-unknown`), and the message names the command that prints the page on how to
  move (INV-18).
- **Who writes it:** `init` writes the file once. `new` and, later, `adopt` add a block at its end as text; each first
  builds the new text, parses it whole, and writes nothing if it does not parse or if a pack of that name is already
  there. No command rewrites a line that is already there, so a person's comments and order survive, and no command
  writes a `[[known-gap]]` or a `[[wanted]]` row (INV-14; PRD `E09`, line 3).
- **A config that cannot be read** cannot be judged (`config-invalid`): a file that does not parse, two `[[pack]]`
  blocks of one name, a key this release does not know, a required key that is missing, or a value outside its
  allowed set. A pin block with no reader is the one exception (pyforge-knowledge-packs:AD-21). Exit 2, with the line named
  where the parser gives one.
- **The estate** keeps its file at its own path and passes `--config`; nothing in the product knows that path.

### pyforge-knowledge-packs:AD-5 — The pack contract, version 1

- **Binds:** E02, E03, E05, E06, E07, E08, E09, E10, E11, E12, E13. **Keeps:** INV-13, INV-15, INV-16, INV-17, INV-18.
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

- **The card.** Frontmatter with `name`, equal to the folder's name, and `description`, of at most 400 characters
  (PRD `E02`, line 8); `license` and `compatibility` where wanted; and `metadata`, a map of strings, in which
  `knowledge-pack: "1"` marks the folder as a pack and names the contract version, and `draft: "true"` marks a pack
  not yet filled. At most 150 lines.
- **What the standard refuses in a pack** (INV-16, INV-17): a card with `allowed-tools` or with any field that the
  Agent Skills specification does not define; a folder named `scripts`; and a relative Markdown link, in the card or
  in a snapshot, that resolves outside the pack's folder. Each is a finding. A path written in prose or in code is
  not judged.
- **`pack.toml`** holds what travels with the pack because it is true of the tool and not of a repository: its
  upstream sources (`[[upstream]]`, below); the packages it covers
  (`[[package]]`: an `ecosystem`, one of `conda`, `pypi`, `npm` or `other`, and a `name`); and `tools`, a list of
  names that no check judges. *The PRD left this place to this document. It is in the pack so that a pack taken by
  another repository arrives whole (`E13`).* The scaffold lays the file and the standard judges its form.
- **An upstream source.** `[[upstream]]` holds `kind`, `github-tags` or `pypi`; `repo` (`owner/name`) for
  `github-tags`, or `name` for `pypi`; `pin`, the pin a release is compared with; for `github-tags`, `pattern`, a
  regular expression with one group that finds the version in a tag; `compare`, `version` where absent, or `commit` for a pin whose
  record holds a commit; and `docs` and `changes`, addresses, where upstream has them. An unknown `kind` or
  `compare`, a missing field, or a `pattern` without exactly one group is `pack-toml-invalid`.
- **A snapshot's record.** YAML frontmatter: `captured`, a quoted date; `refresh`, `addendum` or `rewrite`; and
  `verified-against`, a map of pin name to quoted version. An unquoted version is refused, because YAML reads `3.10`
  as a number. A pack that is no draft names at least one pin in each record (PRD `E02`, line 4).
  A record that does not parse, or that holds an unquoted version, cannot be judged (`record-invalid`).
- **Questions.** `references/questions.md` holds list items, each with an `Answer:` line, a `Source:` line that names a
  snapshot file and one of its headings, and an `Expect:` line of one or more quoted strings (scribe's AD-10). A pack
  that is no draft holds at least ten.
- **Marks.** The eight marks and the rule for what counts as one are those of scribe's AD-10, unchanged.
- **A draft** is exempt from the count of questions, from the pin rule and from the short-snapshot rule, and from
  nothing else (PRD `E02`, line 9).
- **The contract's number.** A release lists the contract versions it reads; this release lists `1`. A card that
  names another cannot be judged: exit 2, with the command that prints the page on how to move (INV-18;
  pyforge-knowledge-packs:AD-12).
- **Test:** one fixture pack for each rule, three of them for INV-16; the specification's reference validator accepts
  every fixture that the standard accepts (INV-13).

### pyforge-knowledge-packs:AD-6 — A reader returns sightings, each with its kind, and never one bare version

- **Binds:** E04, E05, E09, E11, E13.
- **Prevents:** a reader that returns "the version" of a package that stands at three, a check that believes it, and
  two builders who read the same string as a version and as a range.
- **Rule:** every reader is one function from a file and a lookup to a list of **sightings**. A sighting holds the
  name; the **kind**, `held` or `declared`; the version, where the kind is `held`, or the specifier, where it is
  `declared`, or neither; the file; and the **place**, which has five optional parts: environment, platform, group,
  marker and path. A reader never picks one sighting for its caller.
- **Kinds.** A lock reader gives `held` sightings. A key or pattern reader gives what the pin's `value` says: with
  `value = "version"` the text found is a version and the sighting is `held`; with `value = "requirement"` it is a
  specifier and the sighting is `declared`. A requirements file is a manifest: the `requirements` reader gives
  `declared` sightings, each with its specifier (PRD `E04`, line 5).
- **A requirement text** is read as a requirement or a bare specifier in the form of PEP 440 and PEP 508. A text
  that is neither cannot be judged (`value-not-read`). In the first release no other range grammar is read: a conda
  match specification that is not also a PEP 440 specifier, and an npm range, cannot be judged.
- **A value that is not text.** A TOML or JSON reader that finds an integer reads its digits; one that finds a
  float, a date or a table cannot judge (`value-not-text`), because the parser has already changed what was
  written. The `yaml-key` reader reads every scalar as the text that stands in the file, so `3.10` stays `3.10`.
- **The readers of the first release** (*proposed*; a reader that fails its trial leaves only on the operator's word):

  | Reader | Reads | Format versions it accepts | How it finds name and version |
  |---|---|---|---|
  | `pixi-lock` | `pixi.lock` | 7 | A `conda` entry: its own `name` and `version` keys where it has them; else the archive's file name with `.conda` or `.tar.bz2` taken off, split from the right on two hyphens. A `pypi` entry: its `name`, and its `version` or none (T2). A `conda_source` entry: the name before the square bracket, and no version. Environment and platform are the place |
  | `uv-lock` | `uv.lock` | 1 | `[[package]]` `name` and `version`; an entry with no `version` is a sighting with none |
  | `pylock` | `pylock.toml` | `1.0` | `[[packages]]` `name` and the optional `version` (T2) |
  | `poetry-lock` | `poetry.lock` | Lock versions 2.x | `[[package]]` `name` and `version`; groups and markers are the place |
  | `requirements` | A requirements file | None exists | See below |
  | `package-lock` | `package-lock.json` | 2 and 3 | The name is what follows the last `node_modules/` in an entry's path, so a scoped name keeps its scope; the `version` beside it; the path is the place. The root entry `""` is skipped |
  | `toml-key`, `json-key`, `yaml-key` | Any such file | None | A key path; the pin's `value` says what the text is |
  | `text-pattern` | Any text file | None | A regular expression with one group; the pin's `value` says what the group is |

- **The `requirements` reader** reads one file. It joins a line that ends in a backslash with the next; drops
  comments and `--hash` options; skips a line that starts with `-`, such as `-r`, `-c` and `-e`, and a line that is
  an address; and reads each line left as a PEP 508 requirement. A marker after `;` is the place. It follows no
  other file: a repository that splits its pins names each file in a pin of its own. A skipped or unreadable line
  whose text holds the pin's name makes that pin cannot-judge (`lines-skipped`), and so does a lookup that finds
  nothing in a file with any such line.
- **A key path** is a list of keys joined by dots. `[n]` picks the n-th item of a list, and `[field=value]` picks the
  one row of a list whose field has that value, as in `source[name=skf].ref`. A key or a value that holds a dot,
  a bracket or `=` is written in double quotes inside the path, as in `dependencies."ruamel.yaml"` and
  `source[ref="v14.2.0"].commit`. A path that matches nothing, or more than one row, cannot be judged
  (`path-not-found`).
- **No sighting is not an answer.** A pin that the repository holds and that speaks for no sighting cannot be
  judged (`pin-not-found`), whether the reader returned none or the pin's places left none
  (pyforge-knowledge-packs:AD-7). A misspelt name, a misspelt environment and a place that this reader never sets must not
  pass. The message lists the places the reader did find. Where a reader skipped lines, the code is
  `lines-skipped` in its place.
- **An unknown format version** is refused, never guessed at: the check exits 2 and names the file and the version
  (PRD `E04`, line 3). A reader accepts a format version only when a fixture of that version stands in its tests.
- **A file larger than `max-read-bytes`** cannot be judged.
- **Names** from `uv-lock`, `pylock`, `poetry-lock`, `requirements` and the `pypi` entries of `pixi-lock` are compared
  as PEP 503 has them. Every other name is compared exactly.
- **Test:** a fixture file for each reader and each format version it accepts, with the reader's whole answer written
  beside it.

### pyforge-knowledge-packs:AD-7 — Places, and two rules with one meaning each

- **Binds:** E04, E05, E11.
- **Prevents:** a `floor` that means one thing in the registry and another in the check, and a pin whose places two
  builders match two ways.
- **Places.** A pin speaks for a sighting when, for each of the five place keys the pin gives, the sighting's part is
  one of the listed strings, compared exactly. A pin that gives none speaks for every sighting. **Every listed value
  must match:** a string in a place list that no sighting of that name has, makes the pin cannot-judge
  (`pin-not-found`), so one misspelt environment among several does not pass in silence.
- **One version or several** (PRD `E04`, line 2). Where a pin gives no place and the sightings it speaks for hold more
  than one version, the pin cannot be judged: the check lists the versions with their places (code `pin-ambiguous`).
  Where a pin gives places, every sighting it speaks for is judged by itself.
- **A sighting with nothing to compare.** Where any sighting a pin speaks for has neither a version nor a
  specifier, the pin cannot be judged (`version-missing`), however many others have one.
- **The rules:**
  - `equal` judges a `held` sighting's version, and is a finding when it differs from the record. It judges a
    `declared` sighting only where the specifier is one `==<version>` clause with no wildcard, and then compares that
    version.
  - `floor` judges a `declared` sighting. It takes the highest of the specifier's lower bounds, among its `>=`,
    `>`, `==` and `~=` clauses, a `==1.2.*` counting as `1.2`, and is a finding when that is above the record: the
    repository now asks for more than the pack was verified against.
  - These cannot be judged: a rule used on a sighting it does not judge (`rule-not-for-kind`), a specifier with no
    lower bound under `floor` (`no-lower-bound`), a sighting with neither version nor specifier
    (`version-missing`), and a `floor` side that does not parse as a version (`version-not-compared`).
- **How versions compare:** as PEP 440 versions where both parse, so that `1.0` equals `1.0.0`; otherwise, for
  `equal`, as exact strings, which is how a commit, a tag or a conda version that PEP 440 does not read is compared.
  `floor` needs both to parse. A pre-release and a local version label compare as PEP 440 orders them. A conda build
  string is not part of a version.
- **Why no "highest" rule.** The estate's one currency test takes the highest version of a package anywhere in its
  lock. The product does not: a pin names the environments it speaks for, as scribe's AD-10 already asks. On the
  estate's own lock the two differ today for one package (see [Context](#context-and-inherited-invariants)), and the
  estate's pin for it will name its environments.
- **A third rule,** such as "the same minor version", waits for the PRD's OKR-3 to show the need.

### pyforge-knowledge-packs:AD-8 — The check: one join, one model of a finding, one way to an exit code

- **Binds:** E02, E05, E06, E08, E09, E13. **Keeps:** INV-7, INV-8, INV-14, and ruling 21.
- **Prevents:** a command that prints a problem and exits 0, an error that looks like a judgment, and two commands
  that word the same problem two ways.
- **The join** (PRD `E05`, line 1). The packs are the `[[pack]]` blocks of the config and the folders under the skills
  root whose card carries the pack mark. The check goes through them in the order of their names:
  1. a block with no folder is `pack-folder-missing`; a block whose card carries no pack mark is
     `pack-not-marked`; a marked folder with no block is `pack-not-in-registry`. A card that cannot be parsed and
     whose text holds `knowledge-pack` cannot be judged (`file-unreadable`); one whose text does not is no pack;
  2. a draft is listed as a note, and nothing more of it is judged;
  3. a snapshot block with no file is a finding (`snapshot-missing`); a Markdown file in `references/`, other than
     `questions.md`, with no snapshot block is a finding (`snapshot-not-in-registry`), whether or not it holds a
     record; a file with no record, or with a record that cannot be read, is `record-invalid`, and its pins are not
     joined;
  4. a pin in a record with no block, and a pin block with no entry in the record, are findings;
  5. a pin with `held = false` is listed as a note, and nothing is asked of it; a pin block with no reader is
     `pin-unmapped`;
  6. every other pin goes to its reader, its sightings through the places and the rule of pyforge-knowledge-packs:AD-7.
- **A finding** has a **code**, a **level**, the pack, snapshot and pin it is about, the recorded and the held
  version, where the held one was read, the next step, and `detail`: a map of the named values that its code's
  message uses, which the design system lists code by code. The levels are `finding`, `cannot-judge` and `note`.
- **The codes of the first release** are a closed list in `model`, begun by the thin path, which builds the first
  join, and completed by `E02`. A code is never renamed after a release, and its level never changes; a new code
  may be added. Each code belongs to the standard, to the currency join, or to both.

  | Half | Level | Codes |
  |---|---|---|
  | standard | `finding` | `card-invalid`, `card-over-limit`, `field-not-allowed`, `scripts-folder`, `link-leaves-pack`, `no-pin`, `question-invalid`, `expect-missing`, `too-few-questions`, `too-many-packs`, `lone-short-snapshot`, `retired-mark`, `pack-toml-invalid`, `link-missing`, `link-broken`, `copy-stale`, `no-held-pin` |
  | standard | `note` | `draft-lacks`, `skill-older`, `limits-in-force` |
  | currency | `finding` | `pin-moved`, `floor-passed`, `pin-not-in-registry`, `pin-not-in-record`, `snapshot-missing`, `snapshot-not-in-registry`, `gap-closed`, `pin-unmapped` |
  | currency | `cannot-judge` | `pin-not-found`, `pin-ambiguous`, `version-missing`, `value-not-text`, `value-not-read`, `rule-not-for-kind`, `no-lower-bound`, `version-not-compared`, `path-not-found`, `lines-skipped`, `format-unknown`, `file-too-large` |
  | currency | `note` | `known-gap`, `pin-not-held` |
  | both | `finding` | `pack-not-in-registry`, `pack-folder-missing`, `pack-not-marked` |
  | both | `cannot-judge` | `config-missing`, `config-invalid`, `skills-root-missing`, `contract-unknown`, `file-unreadable`, `record-invalid`, `path-leaves-root` |
  | both | `note` | `draft`, `no-packs` |

  A missing skills root is the note `no-packs` only where the config has no `[[pack]]` block and does not set
  `skills-root`; otherwise it is `skills-root-missing`. A pack that is no draft, and of which the repository holds
  no pin, is `no-held-pin` (PRD `E02`, line 4). The standard reads the config's `held` keys to say so, so
  `--only standard` reports it.
- **A known gap** has the seven fields of pyforge-knowledge-packs:AD-4, its reason and its date among them. A gap for a pin
  excuses every sighting the pin speaks for that holds the gap's `tree`, while the record holds its `recorded`. For a
  `declared` sighting, `tree` is the version the rule compares: the exact version under `equal`, the lower bound under
  `floor`. An excused sighting's difference is a note; a sighting that holds any other version is judged as if the gap
  were not there. A gap that excuses no sighting is the finding `gap-closed`, so a closed gap cannot stay in the file
  (INV-14). A gap never makes an ambiguous pin unambiguous, and the gaps of a pin that cannot be judged are neither
  matched nor closed. A gap that names a statement
  and no pin is a note and is never judged (scribe's AD-10).
  Every gap row is printed by every run of `check` (ruling 27): as the note `known-gap` where it excuses, where it
  names a statement, or where its pin cannot be judged, the last saying so; else as the finding `gap-closed`.
- **The exit** is computed in `cli` alone: 2 when any item is `cannot-judge`, else 1 when any is a `finding`, else 0.
  Every item is printed whatever the exit. A `note` never changes it.
- **An error is never a judgment.** `cli` catches every error that no function turned into an item, prints it, and
  exits 2. Exit 1 is reached only through a `finding`. An interrupt, a closed output pipe and a write that fails end the same
  way: one sentence on standard error where it can be written, no traceback, exit 2. No command ends with any other
  value than 0, 1 or 2. *Check: a fixture with a lock that does not parse, one with a file that is not UTF-8, one that
  makes a function raise, one that raises an interrupt and one whose output pipe is closed, each exit 2.*
- **The limits in force** are printed by every run of `check`, with whether each is the product's default or the
  repository's own (ruling 21), and the JSON holds them.
- **`links` judges nothing:** it exits 0, or 2 when it left an entry broken, which it could not repair.
- **Two forms of output:** text for a person, and with `--format json` one document with `schema: 1` that holds the
  same items, so that a tool of the repository can show them without importing the product (PRD `E05`, line 4).
- **One command checks both.** `check` runs the standard and then the join; `--only standard` reports the codes of
  the standard and of both halves, and `--only currency` those of the join and of both. The message for `pin-moved` and for `floor-passed` holds the seven parts that INV-8 names.
- **Test:** for every code, a fixture that raises it and the expected exit; the text and the JSON of one run hold the
  same items.

### pyforge-knowledge-packs:AD-9 — Writes are few and named, and only two things may be written twice

- **Binds:** E01, E03, E07, E08, E10, E13. **Keeps:** INV-10.
- **Rule:** a command of release Keep writes in four places only: the config file (once, by `init`; then blocks added
  at its end), a new pack's folder under the skills root, the entries of the link folders, and the product's own
  skill. `init` refuses where a config exists, and `new` refuses where the pack's folder or its block exists, each
  with exit 2 and nothing written. Every write is listed on standard output. Later releases add two writes: `pages`
  writes its own files in the pages folder again on every run, and `proof` adds a row.
- **Every refusal comes before the first write.** The name, the free paths and the parse of the config with the new
  block are all checked first; `init` with a tool's name checks the pack's name before it writes the config. If `new`
  still fails after it made the pack's folder, it removes that folder, which it made in the same run.
- **Two things are the product's own, and it may write them again:** its own skill, whose folder and whose entries in
  the link folders the `skill` command lays again from the installed package (PRD `E07`, line 3); and the entries of
  the link folders for packs, which the `links` command makes or repairs. No other file is overwritten by a command
  of Keep.
- **Links.** An entry of a link folder is a relative symbolic link to the pack's folder. A link folder that itself
  resolves to the skills root needs none: none is written, no command reports an entry for it and no pack folder
  changes, in both modes. Where the settings say `copy`, the entry is a copy of the pack's folder. `links` never
  removes a person's content. In both modes it makes a missing entry and replaces a plain file whose whole text is the
  relative path to the pack's folder, which is what a checkout without symbolic links leaves. In `symlink` mode it
  also replaces a symbolic link. In `copy` mode it also replaces a symbolic link at a pack's name, which it unlinks
  and never follows, and a folder whose card names the same pack and carries the pack mark. Anything else it leaves,
  reports as `link-broken` and names. `new` writes the pack's
  folder, then its block, then its entries; if an entry cannot be made the command says so, names the `copy` setting
  and exits 2, and `links` finishes the work later (PRD `E01`, line 5).
- **What the standard holds of them:** an entry that is missing (`link-missing`), one that is neither a link to the
  pack nor, in `copy` mode, a folder (`link-broken`, which is what a checkout without symbolic links leaves), and a
  copy that differs from its pack (`copy-stale`).
- **Test:** a watch on the file system around each command on a fixture repository; a second run of `init` and of
  `new` changes nothing; a fixture checkout in which links arrive as plain files; a link folder that holds a folder
  of the repository's own; a link folder that is itself a link to the skills root.

### pyforge-knowledge-packs:AD-10 — The scaffold lays what the standard accepts as a draft

- **Binds:** E01, E03.
- **Rule:** the template of a pack is data inside the installed package, read through the standard library's resource
  interface and never from the product's own source tree; a repository may name a folder of its own in `template`,
  which then replaces it (PRD `E03`, line 3). `new <tool>` lays the card, `pack.toml`, one snapshot with its record
  and the questions file. `init <tool>` writes the config and then calls the same function (PRD `E03`, line 4).
- **The pack's name** is formed from the tool's name: lower case; every run of characters outside `a` to `z`, `0` to
  `9` turned into one hyphen; hyphens taken off both ends; then `-knowledge`. Where nothing is left before
  `-knowledge` is added, or the whole name is longer than the 64 characters the specification allows, the command
  refuses with exit 2, and the person gives a name with `--name`.
- **Test:** what `new` lays passes the standard as a draft, with a `draft-lacks` note for each part still missing;
  a name of 80 characters and a name of punctuation alone are refused; `C++` gives `c-knowledge`.

### pyforge-knowledge-packs:AD-11 — What the product knows of a harness is one dated table

- **Binds:** E01, E12.
- **Rule:** the package holds one table as data, owned by `E01`: for each harness, its name, the folder under a
  repository where its vendor documents that it looks for skills, the address of that page and the day the page was
  read. `init` proposes link folders from it. The first table holds the seven harnesses the estate serves, from T4.
  The product's own skill names no harness (PRD `E07`, line 1); outside this table only the proof's adapters do
  (pyforge-knowledge-packs:AD-19).
- **Why a table and not code:** T4 found one vendor's pages moved to another host and one harness's default changed.
  A row is cheap to change and easy to date.

### pyforge-knowledge-packs:AD-12 — The pages a message names ship in the package, and a command prints them

- **Binds:** E02, E05, E06.
- **Rule:** the page that says how to refresh a pack, and the page that says how to move a pack to a newer contract,
  are Markdown files inside the package; from `E12` the table of harnesses is a third page, `page harnesses`. A message names the command that prints the page,
  `pyforge-knowledge-packs page <name>`, so that the text a person reads is the text of the release that is
  installed, and no address has to be right. Where the settings give `refresh-page`, the check's message names that
  path of the repository in its place (INV-8). `refresh <pack>` prints, for each record, the pins that moved with
  both versions, and the upstream's page of changes where `pack.toml` names one. It judges nothing and writes nothing:
  it exits 0 when it could read what it prints, and 2 when it could not. `E02`, the first epic whose message names the
  `page` command, builds that command and the page on how to move.

### pyforge-knowledge-packs:AD-13 — The product's own skill is laid like a pack, and is none

- **Binds:** E07.
- **Rule:** the skill is a folder inside the package, `pyforge-knowledge-packs/SKILL.md`, in the form of the Agent
  Skills specification. The `skill` command lays it into the skills root, with an entry in each link folder. Its
  `metadata` holds the release that laid it and no `knowledge-pack` key, so no command counts it as a pack. Its
  entries follow pyforge-knowledge-packs:AD-9; in `copy` mode the command replaces its own copy, known by that release. A
  folder of the skill's name with no release, in the skills root or a link folder, is left, and nothing is written. The check
  adds the note `skill-older`, with the command that lays it again, when the laid skill is of an older release than
  the installed product.

### pyforge-knowledge-packs:AD-14 — Built from the folder, tagged, published to PyPI first [ADOPTED]

- **Binds:** E01, and every release. **Keeps:** INV-2, INV-6. **Implements:** rulings 17 and 22, and the pattern.
- **Rule:** the build backend is `hatchling`, as the estate's own packages have. The version is calendar-based,
  `YYYY.M.D`, written once in `pyproject.toml`; a second release on one day takes a fourth part, as the estate's date rule has it.
- **The tag** is `pyforge-knowledge-packs-<version>` (the pattern; see [Context](#context-and-inherited-invariants)).
- **The release workflow** is one ordinary workflow file of its own, not a reusable one, because PyPI's trusted
  publishing does not accept a reusable workflow as the publisher (T3). It publishes on tags that match one of two patterns and on no other: `pyforge-knowledge-packs-[0-9]+.[0-9]+.[0-9]+`
  and the same with a fourth part. It also runs on a pull request that changes it, and there it builds and checks and
  never publishes: the publish job and the GitHub release run only for such a tag. Its first
  step fails unless the tag is exactly the prefix and the version written in `pyproject.toml`. It then builds the
  sdist and the wheel from the folder, installs the wheel into a clean environment and runs the lanes. A publish job
  that does nothing else takes those two files to PyPI through the environment `pypi-pyforge-knowledge-packs` with the
  PyPA action, which makes attestations by default (T3), and a last step attaches the same two files to a release on
  GitHub that is not marked as the latest.
- **Who can publish.** Only the publish job holds `id-token: write`. Every action in the product's workflows is pinned
  to a full commit SHA. The environment names a required reviewer, and a ruleset refuses moving or deleting a tag of the
  product; both are the operator's acts, made before the first tag, and Story 70.3 reads each back.
- **A bad release** is yanked on PyPI by the operator, and the fix is published under the next version, with a fourth
  part on the same day. A tag is never moved and a version is never used twice.
- **conda-forge** comes later and on the operator's explicit ask. Its recipe takes the sdist from PyPI, so that its
  version is read from PyPI and not from this repository's tags (T3, the researcher's inference).
- **The test lanes start from a workflow of the product's own,** with a path filter on the folder (Stories 69.1 and
  70.1). How the estate's local gate learns of them is steward's to say; until it does, the local gate runs none of
  them, and the pull request's own checks do.

### pyforge-knowledge-packs:AD-15 — A pack is data, and a path from the config stays inside the repository

- **Binds:** all.
- **Rule:** no command executes, imports or evaluates anything it finds in a pack or in the config. YAML is read with
  the safe loader, and for a key lookup with the base loader, which makes only text, lists and maps; each is the C
  loader where PyYAML has it, because a large lock takes several times longer to read without it. Every path that comes from the config, and the folder of every pack, is resolved, and one that
  leaves the repository's root, by `..` or through a link, cannot be judged (`path-leaves-root`). A symbolic link in a
  link folder must resolve into the skills root; one that points elsewhere is `link-broken`. A copied entry is a
  folder of its own and is judged by pyforge-knowledge-packs:AD-9. A pattern given to `text-pattern` is the repository's own and runs on the
  repository's own files; a file over `max-read-bytes` is not read and cannot be judged. What a card or a snapshot says in prose is never
  resolved; its relative links are the standard's to judge (pyforge-knowledge-packs:AD-5).
- **Test:** fixtures with a config path that escapes, a link folder entry that escapes, and a pattern on a file over
  the bound.

## Decisions for later releases

Written as far as is known today, so that no release starts unplanned. Each release is revisited before it is built
(PRD, *Scope*), and the epic that builds it may add to these.

### pyforge-knowledge-packs:AD-16 — Pages are a pure function of four inputs (Show)

- **Binds:** E08. **Keeps:** INV-11.
- **Rule:** `pages` writes `index.md` (the catalog), `<pack>.md` (the card) and `<pack>--<snapshot>.md` into the pages
  folder, from the config, the packs, the list of tools and, from `E10` on, the proof rows, and from nothing else. It
  skips a draft (INV-15). Where the settings say `publish-snapshots = false` it writes no snapshot page (PRD `E08`,
  line 4). A link of a card into a file that has no page, a snapshot where none is published or `questions.md`, is
  written as its text, with no link. Packs and rows are written in the order of their names. No page holds a date of
  generation, or anything that changes when only a version in a version file moves.
- **What it owns:** a file in the pages folder that carries the generator's first line is its own. `pages` rewrites it,
  and removes it when nothing produces it any more; every other file there it leaves. `--check` compares and writes
  nothing: a page that differs, is missing, or is its own and no longer produced, is the finding `page-stale`.
- **Refusals:** `pages` without a `pages-folder`, or with one that leaves the repository's root.
- **Test:** two runs compare equal; a fixture lock refresh changes nothing; a removed pack's pages go; a hand-written
  file stays.

### pyforge-knowledge-packs:AD-17 — Coverage reads declared names through the same readers (Show)

- **Binds:** E09.
- **Rule:** the tools a repository uses are the names of the **declared**, direct dependencies of the files that
  `manifests` lists, or the names in the list file that `tools-list` names. Where `tools-list` is set, it stands in
  place of `manifests` (PRD `E09`, line 1), which is not read.

  | Reader | Reads | Ecosystem |
  |---|---|---|
  | `pixi-toml` | `dependencies` and `pypi-dependencies`, of the workspace and of each feature and target | `conda`, `pypi` |
  | `pyproject` | `project.dependencies`, `project.optional-dependencies` and `dependency-groups` (PEP 735) | `pypi` |
  | `package-json` | `dependencies` and `devDependencies` | `npm` |

  Names compare as PEP 503 has them for `pypi`, and exactly otherwise. A name is listed once per ecosystem, however
  many groups hold it.
- **The list file:** one name to a line; a line that starts with `#` is ignored; a line in square brackets names the
  group of the names after it. A name with no group stands first; a name listed in two groups stands in the first.
  A name from a manifest has no group.
- **Matching:** a name is covered by a pack whose `[[package]]` has the same ecosystem and name; a list-file name, which
  has no ecosystem, by a `[[package]]` or a `tools` entry of the same name. A package a pack names that no source holds
  is the note `package-not-used`, never a finding (PRD `E09`, line 2). `[[wanted]]` rows are printed as written.
- **Test:** one fixture for each reader and one for the list file, each with its whole answer.

### pyforge-knowledge-packs:AD-18 — The harness table gains evidence, as files (Prove)

- **Binds:** E12.
- **Rule:** the table of pyforge-knowledge-packs:AD-11 is one TOML file in the package: for each harness its name, folder,
  vendor page and the day it was read, and the evidence files of this release. An **evidence file** is a Markdown file
  in the product's folder whose frontmatter holds `harness`, `version`, `date`, `by`, `level` (`seen` or `measured`), `commit`
  and `result` (`pass` or `fail`); a file whose `result` is not `pass` raises no level. A `measured` file also holds `proofs`: the rows of a run that the release's maintainers made, copied
  as written; without them the release build fails. A row in an adopter's `proofs-file` changes nothing in this
  table. A harness with no file stands at `documented`. A row's level is computed
  from what it names, never written by hand. A row whose vendor page was read more than 90 days ago, counted on the day
  a release is built, is marked as old (PRD `E12`, line 2); the release build fails on an evidence file that does not
  parse.
- **The last proof** that a catalog shows for a pack is the row of the latest `date` for that pack in the
  repository's `proofs-file`, the later row in the file where two share a date, with its harness and version.
- **Test:** the level of each fixture row, a `measured` file with and without `proofs`, and a build on a row 91 days
  old.

### pyforge-knowledge-packs:AD-19 — The proof drives a harness through one small adapter (Prove)

- **Binds:** E10. **Keeps:** INV-3.
- **Rule:** an adapter has four functions: start one session with one question in a given folder and return its
  transcript; say which flags limit the session to reading and searching files; name the files the transcript shows
  it opened; and report the harness's version and, where the harness names it, the model. A harness for which the
  second or third cannot be written has no adapter, and is proved by hand (PRD `E10`, lines 3 and 5). The first
  adapter is for Claude Code.
- **The scratch copies** are made under the `--scratch` folder, which must lie outside the repository, from the
  repository's tracked files (`git ls-files`, allowed here because this step needs an ask). Neither holds the pack's
  questions file. The second holds no file of the pack: not its folder, its entries in the link folders or its pages
  (PRD `E10`, line 2). A question on which a transcript shows a read outside the session's copy counts for neither side
  (PRD `E10`, line 8).
- **A transcript for grading** is one JSON file for each question and arm, `DIR/transcripts/<question>-<arm>.json`,
  where `<question>` is the question's number in `questions.md`: `pack`, `question`, `arm` (`with` or `without`),
  `answer`, and `opened` where the capture can tell. A person who captures by hand writes these files. `--grade` reads
  no other file of `DIR` than these and `run.toml`.
- **The run file.** `prove` writes `run.toml` into the scratch folder before any session: `pack`, `date`, `harness`,
  `version`, `model` (empty where not named), `how` (`adapter` or `hand`) and `limited` (whether the tools were). For a
  harness with an adapter, `model` is written into the run file after the sessions and before the row. For a
  harness with no adapter it lays both copies and the run file, with `how = "hand"` and `limited = false`, says how to
  go on by hand, starts no session and exits 2; the person fills `version` and writes the transcripts.
- **The row** holds `pack`, `date`, `harness`, `version`, `model`, `questions`, `with`, `without`, `set_aside`, `how`
  and `limited`, and is appended to the `proofs-file` as TOML: by `prove` after the sessions of an adapter, and by
  `prove --grade DIR`, which reads `DIR/run.toml` and the transcripts. A row equal in every field to one the file
  holds is not appended again. The answers go to a results file under `--scratch`, never into the tree. A pack whose
  `with` is not above `without` is noted `proof-no-gain`; a set-aside question is noted `read-outside`.
- **Refusals,** each with nothing written and no session: no `proofs-file` in the config; a harness that the table
  does not list; and, for `--grade`, a run file that is missing or whose `pack`, `date`, `harness` or `version` is
  empty, or a question with no transcript for either arm.
- **Exit:** 0 when the row was made or already stands, 2 otherwise; never 1. `prove --grade` needs no ask.
- **Not fixed here:** the flags of any harness. T4 read them on one day, and the epic reads them again.

### pyforge-knowledge-packs:AD-20 — The watch asks public release lists, and nothing else (Prove)

- **Binds:** E11. **Keeps:** INV-3.
- **Rule:** `watch` asks only the places that the `[[upstream]]` sources of the packs name (pyforge-knowledge-packs:AD-5),
  with the standard library alone, and sends nothing of the repository, and reads no token or credential. A release is
  newer when its version is above the record's as PEP 440 orders them; where `compare = "commit"`, the commit of the
  newest matching tag is compared (PRD `E11`, line 3). A tag that the `pattern` does not match is passed over; where
  no tag matches, the list is unreadable. A source of an unknown kind is not asked, and is unreadable.
- **What it reports:** `release-newer` (note) for each pack and pin with a newer release; `upstream-unreadable`
  (`cannot-judge`) where an answer is refused, limited, not parseable or does not come; never "nothing newer" for what
  it did not read. It redirects only to the host it asked.
- **Exit:** 0 or 2 (PRD `E11`, line 1). **Test:** recorded answers for each kind, a refused and a limited answer, a
  tag that does not match, and a cut network.

### pyforge-knowledge-packs:AD-21 — Taking a pack adds a block, and maps its pins (Share)

- **Binds:** E13.
- **Rule:** `adopt <pack>` reads a marked pack that is already under the skills root. It refuses, with nothing written,
  when there is no config, when `--origin` is absent, when there is no folder of that name or its card carries no pack
  mark, when the card or a record does not parse, when the contract number is not read, or when a block of that name
  exists. It adds the
  `[[pack]]` block with the `origin` the person gives (PRD `E13`, line 3), and one `[[pack.snapshot.pin]]` for each pin
  of each record with no reader, file or lookup. Such a pin is the finding `pin-unmapped` until a person fills it or
  sets `held` to `false`. It makes the pack's entries in the link folders. It downloads nothing.
- **What travels:** the pack's records, questions and `pack.toml`; never the other repository's registry, gaps or
  wanted tools.
- **Test:** a pack made in a `pixi.lock` repository, adopted into a `uv.lock` one, right both ways after mapping.

### pyforge-knowledge-packs:AD-22 — A later release adds codes and never changes one

- **Binds:** E08, E09, E10, E11, E13.
- **Rule:** the codes of release Keep keep their meaning and level for ever. Later releases add these, each with one
  level:

  | Release | Code | Level |
  |---|---|---|
  | Show | `page-stale` | `finding` |
  | Show | `package-not-used` | `note` |
  | Prove | `proof-no-gain`, `read-outside` | `note` |
  | Prove | `release-newer` | `note` |
  | Prove | `upstream-unreadable` | `cannot-judge` |

  Share adds none: `pin-unmapped` and `no-held-pin` are Keep's.

## Alternatives considered

| Decision | Option not taken | Why not |
|---|---|---|
| pyforge-knowledge-packs:AD-2 | The module inside the estate's `pyforge` namespace, `pyforge.knowledge_packs` | The product would be imported as a part of the estate, and INV-1 could not be checked |
| pyforge-knowledge-packs:AD-2 | A command-line library, for nicer help | One more dependency in every repository that installs the tool, for a dozen commands |
| pyforge-knowledge-packs:AD-2 | Support for Python 3.10 and older | No `tomllib`; upstream support for 3.10 has ended, from memory |
| pyforge-knowledge-packs:AD-3 | The import contract alone as the proof of INV-9 | It sees the product's own lines, not what a dependency does. The sandbox gate is the proof |
| pyforge-knowledge-packs:AD-4 | The root as the folder that holds the config | A config under `.agents/` or under the estate's `docs/governance/` would then move every path |
| pyforge-knowledge-packs:AD-4 | Two files, settings and registry | Two things to find and to keep in step, for no gain |
| pyforge-knowledge-packs:AD-4 | Settings in `pyproject.toml` | A repository with no Python project has none (PRD `E01`, line 3) |
| pyforge-knowledge-packs:AD-4 | A library that rewrites TOML and keeps comments | One more dependency; adding a block at the end needs none |
| pyforge-knowledge-packs:AD-4 | How a snapshot is refreshed in the registry too, as scribe's AD-10 has it | Two places for one fact, and nothing to compare them |
| pyforge-knowledge-packs:AD-5 | Upstream sources and covered packages in the registry, as scribe's AD-10 has them | A pack taken by another repository would arrive without them |
| pyforge-knowledge-packs:AD-5 | Those facts in the card's `metadata` | The specification makes `metadata` a map of strings; lists do not fit |
| pyforge-knowledge-packs:AD-6 | One library that reads every lock | T2 found none that reads the set |
| pyforge-knowledge-packs:AD-6 | Calling a scanner program for the versions | A program to install in every repository, and INV-9 forbids starting one in a check |
| pyforge-knowledge-packs:AD-6 | Reading conda and npm ranges in the first release | Two more grammars to get wrong; a pin on such a range says that it cannot be judged, which is honest |
| pyforge-knowledge-packs:AD-7 | A rule that takes the highest version in a lock, as the estate's test does | It hides an environment that was left behind, which is drift of the kind the check exists to show |
| pyforge-knowledge-packs:AD-7 | `floor` as "the held version is at or above the record" | Not what the estate's test means by it, and it would pass on any upgrade |
| pyforge-knowledge-packs:AD-8 | A finding outranks "cannot judge" in the exit code | INV-7 forbids a merely red answer for something that was not read; 2 says the run is incomplete |
| pyforge-knowledge-packs:AD-8 | A known gap that excuses a whole pin | One accepted difference would hide a second one in another environment |
| pyforge-knowledge-packs:AD-9 | Copies by default, for Windows | A copy can go stale without a word; a link cannot. `copy` is a setting, and the standard then compares |
| pyforge-knowledge-packs:AD-12 | A public address in the check's message | An address must be right for every release for ever; a command prints the page of the release in hand |
| pyforge-knowledge-packs:AD-14 | A lock made by another tool than pixi | The first product's folder has a pixi lock; one way for both |

## Consistency conventions

- **Words.** The nouns are the PRD's: pack, card, snapshot, record, pin, question, registry, reader, known gap, draft,
  link folder, catalog. This document adds **sighting**, **kind** and **place** (pyforge-knowledge-packs:AD-6,
  pyforge-knowledge-packs:AD-7), **finding**, **note** and **code** (pyforge-knowledge-packs:AD-8), **entry** for what a link folder
  holds for a pack (pyforge-knowledge-packs:AD-9), and **config** for the one file of pyforge-knowledge-packs:AD-4.
- **Commands** are one verb after the command's name. Their names are the design system's to settle; this document
  uses the PRD's placeholders and adds `links`, `skill` and `page`.
- **Exit codes** are 0, 1 and 2 for every command, with the meanings of INV-7. For a command that judges nothing, 2
  means that it refused or could not do what was asked, and 1 is never used.
- **Output.** What a person reads goes to standard output, one item to a line, with paths relative to the
  repository's root and written with forward slashes on every system. Nothing is coloured unless the output is a
  terminal. Standard error holds only what stopped the command.
- **Files.** UTF-8, read and written; a line ends with a line feed. Lists that a command writes are sorted by name.
- **Dates** in a record are `YYYY-MM-DD`. A version of the product is `YYYY.M.D`.
- **No clock, no host name, no user name** in anything a command writes, but for two dates: `captured` in a new
  pack's record, which `new` sets to the day of the run, and the day in a proof row.

## Stack

| Name | Version | Seen in |
|---|---|---|
| Python | 3.11 and later; the environment `pyforge-guild` held 3.14.10 | `pixi.lock`, 2026-12-25 |
| PyYAML | 6.0.5 there, 6.0.3 in other environments; the floor is set at the first Story | `pixi.lock` |
| packaging | 26.4 there. From 26.0 it also parses `pylock.toml` (T2, medium confidence), which the `pylock` reader may use | `pixi.lock`; T2 |
| hatchling, to build | 1.33.0 in most environments of the lock | `pixi.lock`; `src/shared/packages/pyforge-core/pyproject.toml` |
| python-build, to build in a lane | 1.6.1 | `pixi.lock` |
| pytest, for the lanes | 9.2.0 | `pixi.lock` |
| pixi, for the folder's own lock | 0.85.0 in the lock; 0.87.0 on the workstation | `pixi.lock`; the workstation |
| The Agent Skills specification's reference validator, in one test lane only | `skills-ref` 0.1.1 on PyPI (read 2026-12-25); it calls itself a demonstration (T1) | T1 |

The first Story sets a floor for each runtime dependency, and one lane installs exactly the floors.

Nothing else is needed at run time. No row of this table was compared with the newest release; each is read again
before the Story that needs it.

## Structural seed and operations

### Folders

```text
src/domains/pyforge-knowledge-packs/
  pyproject.toml  pixi.lock  LICENSE  README.md  .gitignore
  src/pyforge_knowledge_packs/
    model.py  contract.py  config.py  versions.py  check.py  scaffold.py  report.py  cli.py
    readers/            one module for each reader
    data/               the pack template, the skill, the two pages, the harness table
  tests/
    unit/               each module by itself
    fixtures/           one small repository for each reader, each rule and each finding code
    isolation/          the import contract, and the commands in the sandbox
    built/              what runs against the installed wheel in a clean environment
  gates/                the line list, the risk register, the waivers and the signed records the gate reads
  contracts/            the schemas of the contract index
```

The repository's own `.gitignore` drops `pixi.lock` and the folders `lib`, `build`, `dist`, `env` and `logs` at any
depth, so a fixture's lock would be left out without a word. The folder's `.gitignore` takes each file of the product
back in. The folder's glob stands on the `surface` of the unit's ticket from the commit that first tracks a file in it.

### Gates before a release

- **Alone:** the folder, copied by itself, builds; the wheel installs into a clean environment; every lane passes
  from there, on Linux, macOS and Windows and on the oldest and the newest Python that pyforge-knowledge-packs:AD-2 names.
- **Closed:** the import contract of pyforge-knowledge-packs:AD-3 passes, and the installed commands of Keep run in the
  sandbox without network and without the start of a process.
- **True to its fixtures:** every reader gives the written answer for every fixture of every format version it
  accepts; every finding code has a fixture; the specification's validator accepts what the standard accepts.
- **On the estate's own tree:** the wheel, installed outside this repository's environment, runs `check` on a copy of
  this repository, with a config and packs written by hand whose records are set wrong, so that the check prints each
  version held and where it was read; its sightings for the estate's six kinds of source are compared by hand: with what the estate's
  one currency test reads, for the three kinds that test reads, and with the files themselves for the others. This is a rehearsal by hand, not a lane, until the estate has packs.
  Each later release has a rehearsal by hand of its own (Stories 64.4, 67.3 and 68.4).
- **Supply:** the package's licence scan, the sdist's contents listed and read, the attestations made, and the tag
  equal to the version.

### What must be proved first

The thin path, on fixtures and on a copy of this repository, before any other work of Keep. It is wider than the
PRD's, which names one reader and the join; the [table of differences](#where-this-document-and-the-prd-differ) says
why. Each trial ends in a short written result.

| Trial | Question | If the answer is no |
|---|---|---|
| **Readers** | Do `pixi-lock`, `uv-lock` and `package-lock` give the right sightings, with their places, on this repository's real lock, on a `uv.lock` that uv made for a fixture project, and on `docs-site/package-lock.json`? | The result goes to the operator, who says whether the reader leaves the first release. If `pixi-lock` fails, the estate cannot adopt and Keep waits |
| **Keys** | Can `toml-key`, `json-key` and `yaml-key`, with the key path and the two values of pyforge-knowledge-packs:AD-6, read the estate's five sources that are no package lock, the requirement string and the specifier among them? | The key path grows, here, before a second reader is written around it |
| **Join** | With pins that name the environments the conda-forge skill runs in, does the join give green on the estate's five pins, and red after each is moved in a copy? Does a pin that names no environment come back as `pin-ambiguous` for the package that stands at two versions? | The rules of pyforge-knowledge-packs:AD-7 are wrong, and are changed before anything rests on them |
| **Alone** | Does the folder build by itself, and does the wheel run in a clean environment on the three systems, links included? | The `copy` setting becomes the default on the system that fails, and the decision says so |

## Contract index

Each file is to be written by its owning epic under the folder's `contracts/`. None exists yet. An owner is the first
epic that needs the contract, so that no epic waits for a later one.

| Contract | Owner | Readers |
|---|---|---|
| The config, schema 1, with the keys of pyforge-knowledge-packs:AD-4 | E01 | Every epic; the estate's wiring |
| The harness table | E01 | E07, E12 |
| The pack, version 1: card, `pack.toml`, record, questions | E02 | Every epic; scribe's recall (the estate's Story 52.1), which reads packs without importing the product |
| A finding, the list of codes, and the JSON output, schema 1 | The thin path, then E02 | E05, E06, E08, E09, E13; a repository's own tools |
| A sighting | The thin path, then E04 | E05, E09, E11, E13 |
| The proof row, the run file and the grading transcript | E10 | E10, whose pages show it |
| The list file of tools | E09 | E09, and the estate's code that writes it |
| The evidence file of a harness | E12 | E12 |
| `[[upstream]]` in `pack.toml` | E02, which judges `pack.toml` | E11 |

## Capability map

Made from each decision's "Binds" line. pyforge-knowledge-packs:AD-1, pyforge-knowledge-packs:AD-2, pyforge-knowledge-packs:AD-3,
pyforge-knowledge-packs:AD-4 and pyforge-knowledge-packs:AD-15 bind every epic and are left out of the rows.

| Epic | Decisions that bind it |
|---|---|
| E01 Install and prepare | pyforge-knowledge-packs:AD-9, pyforge-knowledge-packs:AD-10, pyforge-knowledge-packs:AD-11, pyforge-knowledge-packs:AD-14 |
| E02 The standard | pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-8, pyforge-knowledge-packs:AD-12 |
| E03 The scaffold | pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-9, pyforge-knowledge-packs:AD-10 |
| E04 Registry and readers | pyforge-knowledge-packs:AD-6, pyforge-knowledge-packs:AD-7 |
| E05 The currency check | pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-6, pyforge-knowledge-packs:AD-7, pyforge-knowledge-packs:AD-8, pyforge-knowledge-packs:AD-12 |
| E06 The refresh procedure | pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-8, pyforge-knowledge-packs:AD-12 |
| E07 The skill | pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-9, pyforge-knowledge-packs:AD-13 |
| E08 Pages | pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-8, pyforge-knowledge-packs:AD-9, pyforge-knowledge-packs:AD-16, pyforge-knowledge-packs:AD-22 |
| E09 Coverage | pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-6, pyforge-knowledge-packs:AD-8, pyforge-knowledge-packs:AD-17, pyforge-knowledge-packs:AD-22 |
| E10 The proof | pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-9, pyforge-knowledge-packs:AD-19, pyforge-knowledge-packs:AD-22 |
| E11 The upstream watch | pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-6, pyforge-knowledge-packs:AD-7, pyforge-knowledge-packs:AD-20, pyforge-knowledge-packs:AD-22 |
| E12 Harness evidence | pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-11, pyforge-knowledge-packs:AD-18 |
| E13 Taking a pack | pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-6, pyforge-knowledge-packs:AD-8, pyforge-knowledge-packs:AD-9, pyforge-knowledge-packs:AD-21, pyforge-knowledge-packs:AD-22 |

## Where this document and the PRD differ

| The PRD says | This document says | Which stands |
|---|---|---|
| The check's message names "the page that says how to refresh" (INV-8) | It names the command that prints that page, or the repository's own page (pyforge-knowledge-packs:AD-12) | Both: the command is how the page is named |
| A package that a pack names is a plain name (`E09`) | It has an ecosystem (pyforge-knowledge-packs:AD-5) | This document: one name can stand in two ecosystems |
| No command repairs the entries of a link folder, prints a page or lays the skill again by name | The commands `links`, `page` and `skill` (pyforge-knowledge-packs:AD-9, pyforge-knowledge-packs:AD-12, pyforge-knowledge-packs:AD-13) | This document; the design system names them |

## Explicitly deferred decisions

| Decision | Deferred to | Because |
|---|---|---|
| The names of the commands, the wording of messages, a short second name for the command | The design system | They are what a person sees |
| The floor of each dependency | The first Story | It needs a solve on three systems |
| Whether pixi reads the folder's workspace from `pyproject.toml` | The first Story (pyforge-knowledge-packs:AD-1) | From memory only |
| The sandbox tool of pyforge-knowledge-packs:AD-3, and what stands in for it on macOS and Windows | The first Story | It depends on what the runners offer |
| Conda and npm range grammars for `floor` | When a repository needs one | No pin of the estate needs one; coverage needs names, not ranges |
| The flags of each harness | `E10` | They change, and T4 read them on one day |
| Release lists beyond GitHub tags and PyPI | When a pack needs one | Two kinds cover what is known |
| A third rule for a pin | After three months of the estate's use | The PRD's OKR-3 measures the need |
| How the estate's local gate learns of the product's lanes | Steward | The first product left the same question open |

## Open questions

| Question | Who | By when |
|---|---|---|
| Is the name clear to use, and who owns the PyPI project? | Operator (the PRD's decision table) | Before release Keep is published (Story 70.3) |
| How does the estate's local gate learn of the product's test lanes? | Steward | Blocks no Story of this product |

## Assumptions

Nobody has confirmed these.

- The list of readers, the format versions each accepts, the key path, the two values, and the names and levels of
  the finding codes.
- Python 3.11 as the floor.
- The name and the places of the config file, its keys, and how the repository's root is found.
- `pack.toml` as the name of the file that travels with a pack, and an ecosystem for each package it names.
- That the thin path's four trials are enough to start the rest of Keep.
- That pixi reads a workspace from `pyproject.toml`, and that upstream support for Python 3.10 has ended: both from
  memory.
