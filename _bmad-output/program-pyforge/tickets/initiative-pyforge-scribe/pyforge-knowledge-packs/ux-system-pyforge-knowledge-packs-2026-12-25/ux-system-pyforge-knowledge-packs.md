---
title: "pyforge-knowledge-packs: the command line and the pages"
template: ux-system
label: "System UX Design"
version: 1.5.0
category: ux-product
status: draft
created: "2026-12-25"
updated: "2026-12-25"
sources:
  - docs/dreams/pyforge-knowledge-packs.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prfaq-pyforge-knowledge-packs-2026-12-25/prfaq-pyforge-knowledge-packs.md
  - "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ (the first product's design system, read for form only)"
---

# pyforge-knowledge-packs: the command line and the pages

The product has no web app. Its surfaces are a command line and, from release Show, a set of Markdown pages. So this
is one document, with no visual tokens and no mock screens: the few choices about how output looks are in
[Output](#output). The [PRD](../prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md) says what each part
does, and the [spine](../arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md) how it is
built. Where this document names a command, a flag or a message, a builder follows it. Every name and message here is
*proposed* unless it cites a ruling; the command's own name, `pyforge-knowledge-packs`, is ruled (ruling 22).

## Table of Contents

- [Who reads what the product prints](#who-reads-what-the-product-prints)
- [Commands](#commands)
- [Output](#output)
- [Messages](#messages)
- [JSON](#json)
- [Pages](#pages)
- [Later releases](#later-releases)
- [Voice](#voice)
- [Accessibility floor](#accessibility-floor)
- [Key flows](#key-flows)
- [Testing with outside people](#testing-with-outside-people)
- [What a requirement should hold the build to](#what-a-requirement-should-hold-the-build-to)
- [Open design calls](#open-design-calls)
- [Assumptions](#assumptions)

## Who reads what the product prints

| Reader | Where | What they need first |
|---|---|---|
| A person | A terminal | What is wrong, and the one command or page to use next |
| A person | A continuous-integration log, after a red pull request | The same, without scrolling and without colour |
| A coding agent | The output it captured | A stable code, the file names and the next command, all on one line |
| A program of the repository | `--format json` | The same items, with no text to parse |

## Commands

One name, one verb. There is no second, shorter name for the command: `uvx pyforge-knowledge-packs check` works
because the package and the command are the same word, and a repository that wants a shorter word makes a shell alias
(see [Open design calls](#open-design-calls)).

| Command | Does | Release | Writes | Exit codes |
|---|---|---|---|---|
| `init [TOOL]` | Writes the config and, with a tool, lays a first pack in draft | Keep | Yes | 0, 2 |
| `new TOOL` | Lays a new pack in draft | Keep | Yes | 0, 2 |
| `check` | Judges every pack's form, then holds each pin to the repository | Keep | No | 0, 1, 2 |
| `refresh PACK` | Prints what moved since each record | Keep | No | 0, 2 |
| `links` | Makes or repairs the entries of the link folders | Keep | Yes | 0, 2 |
| `skill` | Lays the product's own skill | Keep | Yes | 0, 2 |
| `page refresh`, `page move`; from Prove `page harnesses` | Prints a page that ships in the package | Keep | No | 0, 2 |
| `pages` | Writes the catalog, the card pages and the snapshot pages; `--check` compares | Show | Yes | 0, 1, 2 |
| `watch --ask TEXT` | Names upstream releases no pack has read | Prove | No | 0, 2 |
| `prove PACK --harness NAME --scratch DIR --ask TEXT`; `prove --grade DIR` | Measures a pack with and without; `--grade` scores recorded transcripts | Prove | Yes | 0, 2 |
| `adopt PACK` | Takes a pack that is already in the skills root | Share | Yes | 0, 2 |

**Flags every command takes:** `--root DIR`, `--config FILE`, `--format text` or `json`, `--no-color`, `--help`.
`--version` is accepted alone or after any command (PRD `E01`, line 6) and prints one line, `pyforge-knowledge-packs <release> (contract 1, config schema 1)`.
A command that judges nothing never exits 1; `links` exits 2 when it leaves an entry it could not repair.

**Flags of one command:**

| Command | Flag | Meaning |
|---|---|---|
| `init` | `--harness NAME`, repeatable; with a tool, also the flags of `new` | Propose a link folder for this harness, from the product's dated table, which holds `claude-code`, `copilot`, `cursor`, `devin`, `codex`, `gemini-cli` and `antigravity` |
| `new` | `--name`, `--owner`, `--refresh addendum` or `rewrite`, `--snapshot FILE` | What the pack and its first snapshot are called |
| `check` | `--only standard` or `currency` | Run one half |
| `watch`, `prove` with a pack | `--ask TEXT` | The person's ask, required, non-empty, never read from a file or the environment. `prove --grade` needs none |
| `adopt` | `--origin TEXT` | Where the pack came from, as the person gives it |
| `pages` | `--check` | Write nothing; say whether the pages match |

**`--help`** lists the commands of the releases that are installed and no others, in the order of the table, each
with its line, and ends with the three exit codes and what each means.

## Output

**Lines.** One item to a line. A writing command prints `wrote <path>` for each file it made, then any items.

```text
<LEVEL>  <code>  <pack>[/<snapshot>][/<pin>]: <sentence> Next: <command or page>
<LEVEL>  <code>: <sentence> Next: <command or page>
```

The second form is for an item about the repository, such as `config-missing` or `too-many-packs`. A note has a
`Next:` only where its table gives one. A line break inside a value, such as a parser's reason, is printed as a
space, so an item is always one line. The bracket of places is left out where a reader has none.

`<LEVEL>` is `CANNOT` (could not judge), `FINDING` or `note`, padded to seven columns. Items are sorted: every
`CANNOT`, then every `FINDING`, then every `note`, each by pack, snapshot and pin. A pin that stands at two moved
versions makes one item for each version, ordered by version and then place, and lists the places that hold it, three by name
and the rest as a count. The JSON lists them all.

**The last line** says what the run means, in one of six forms:

```text
check: 5 pins judged, all versions agree. 3 notes. Exit 0.
check: 5 pins judged, 1 difference accepted as a known gap. 3 notes. Exit 0.
check: no pin was judged (2 drafts). 3 notes. Exit 0.
check: form only, no version judged. Exit 0.
check: 2 findings, 1 note. Exit 1.
check: 1 item could not be judged, so this run is incomplete; 2 findings. Exit 2.
```

A run that judges versions, exits 0 and finds no pin to judge takes the third form. Its brackets say `no packs`, or
each reason that applies with its count: the drafts, then the pins not held.
A run that judges versions, exits 0 and holds a known gap takes the second form and never says that all versions agree. It never
says "your packs are up to date" or "correct". Agreement of versions is all that green means.

**Colour** on a terminal only, and only on the level word: red for `FINDING`, yellow for `CANNOT`, dim for `note`.
The word carries the meaning; colour adds nothing it lacks. `NO_COLOR` and `--no-color` turn it off.

**Text** is ASCII: no symbols, no emoji, no spinner, no progress bar. Paths are relative to the repository's root,
with forward slashes. Standard error holds only what stopped the command, in one sentence, with the next step.

**A value read from a repository file** is printed with each control character, NUL, line breaks and the escape
character among them, and each byte that is not UTF-8, written as `\xNN`, so a file cannot move a terminal's cursor or forge a line. Standard output and standard
error are written as UTF-8 on every system, so a letter outside ASCII in such a value never stops a run.

**Example, a red pull request:**

```text
FINDING  pin-moved  kedro-knowledge/kedro-knowledge-base.md/kedro: verified against 1.9.0, pixi.lock holds 2.0.0 (environment pyforge-atlas, linux-64). Next: pyforge-knowledge-packs page refresh
note     limits-in-force  12 packs (default), 300 lines (default).
check: 1 finding, 1 note. Exit 1.
```

## Messages

The code list and each code's level are the spine's (pyforge-knowledge-packs:AD-8). `<...>` is filled in from the finding:
its own fields, or a value of the same name in its `detail`. "Next" is the command or page the line names. Where a
table says `page refresh` and the config sets `refresh-page`, the line names that path instead (INV-8).

### Version findings

| Code | Sentence | Next |
|---|---|---|
| `pin-moved` | verified against `<recorded>`, `<file>` holds `<held>` (`<places>`). | `page refresh` |
| `floor-passed` | verified against `<recorded>`, `<file>` now requires at least `<bound>` (`<places>`). | `page refresh` |
| `pin-not-in-registry` | the record names this pin and the registry does not. | Add `[[pack.snapshot.pin]]` to the config |
| `pin-not-in-record` | the registry names this pin and the record does not. | Add it to `verified-against`, or remove the block |
| `snapshot-missing` | the registry names this snapshot and the pack holds no such file. | Restore the file, or remove the block |
| `snapshot-not-in-registry` | the pack holds this snapshot and the registry does not name it. | Add a `[[pack.snapshot]]` block |
| `gap-closed` | the known gap of `<since>` no longer matches any sighting. | Remove the `[[known-gap]]` row |
| `page-stale` | `<page>` differs from what the packs say (release Show, `pages --check`). | `pages` |
| `pin-unmapped` | no reader says where this repository holds it. | Fill `reader`, `file` and `lookup`, or set `held = false` |

### Version items that could not be judged

| Code | Sentence | Next |
|---|---|---|
| `pin-not-found` | `<file>` holds no `<lookup>` in the places this pin names; it found `<places found or "none">`. | Correct the config |
| `pin-ambiguous` | the pin names no place and `<file>` holds several versions: `<version (places)>`, one for each. | Name the places in the pin |
| `version-missing` | `<file>` lists `<lookup>` without a version (`<places>`). | Name another source, or set `held = false` |
| `value-not-text` | `<lookup>` in `<file>` is a number or a date, which the file's format has already changed. | Quote it in the file |
| `value-not-read` | `<value>` is not a version or a specifier this release reads. | Name another source |
| `rule-not-for-kind` | the rule `<rule>` cannot judge `<kind>` `<value>`. | Change `rule` |
| `no-lower-bound` | `<specifier>` sets no lowest version. | Use a source with one, or change the pin |
| `version-not-compared` | `<value>` cannot be compared as a version. | Use `rule = "equal"` or another source |
| `path-not-found` | the key path `<path>` matches nothing, or more than one row, in `<file>`. | Correct `lookup` |
| `lines-skipped` | `<file>` has `<n>` lines this release does not read, and `<lookup>` could be in one. | Pin the file that names it |
| `format-unknown` | `<file>` is format `<version>`, which this release does not read. | Install a release that reads it |
| `file-too-large` | `<file>` is over `max-read-bytes`. | Raise the bound, or name another file |

### Pack form

| Code | Sentence | Next |
|---|---|---|
| `card-invalid` | the card breaks the Agent Skills specification: `<rule>`. | Correct `SKILL.md` |
| `card-over-limit` | the card is over this product's limit: `<rule>` (400 characters of description, 150 lines). | Shorten it |
| `field-not-allowed` | the card holds `<field>`, which a pack may not. | Remove the field |
| `scripts-folder` | a pack holds no `scripts` folder. | Remove it |
| `link-leaves-pack` | the link `<target>` leaves the pack's folder. | Link inside the pack, or write the path as prose |
| `no-pin` | the record names no version. | Name one in `verified-against` |
| `no-held-pin` | the repository holds no pin of this pack, so nothing of it is judged. | Set at least one pin `held = true` |
| `question-invalid` | question `<n>` lacks an `Answer:`, `Source:` or `Expect:` line, or its `Source:` names no heading. | Correct `questions.md` |
| `expect-missing` | question `<n>` expects `<text>`, which the text under its heading no longer holds. | Correct the question or the snapshot |
| `too-few-questions` | `<n>` questions; a pack needs ten. | Add questions, or keep the pack a draft |
| `too-many-packs` | `<n>` packs, over the limit of `<max>`; join a family pack. | Join two packs |
| `lone-short-snapshot` | one snapshot of `<n>` lines, under `<min>`; it joins a family pack. | Move it into a family pack |
| `retired-mark` | the snapshot uses `<mark>`, which this repository retired. | Use a current mark |
| `pack-toml-invalid` | `pack.toml` cannot be read: `<why>`. | Correct `pack.toml` |
| `link-missing` | `<link folder>` has no entry for this pack. | `links` |
| `link-broken` | `<path>` is not a pack's link or copy. | `links`; if it is a file or folder of your own, move it |
| `copy-stale` | the copy in `<folder>` differs from the pack. | `links` |

### Packs, config and repository

| Code | Level | Sentence | Next |
|---|---|---|---|
| `pack-not-in-registry` | finding | a marked folder has no `[[pack]]` block. | Add the block |
| `pack-folder-missing` | finding | the registry names this pack and no folder holds it. | Restore it, or remove the block |
| `pack-not-marked` | finding | the folder's card carries no `knowledge-pack` key. | Add it to `metadata`, or remove the block |
| `config-missing` | cannot | no config at `<places tried>`. | `init` |
| `config-invalid` | cannot | the config cannot be read: `<why>` (line `<n>`). | Correct it |
| `skills-root-missing` | cannot | the folder `<root>` does not exist. | Correct `skills-root` |
| `contract-unknown` | cannot | contract or schema `<n>` is not read by this release. | `page move` |
| `record-invalid` | cannot | the record cannot be read: `<why>`. | Correct the frontmatter |
| `file-unreadable` | cannot | `<file>` cannot be read: `<why>`. | Correct the file |
| `path-leaves-root` | cannot | `<path>` leaves the repository. | Correct the config |

### Notes

| Code | Sentence |
|---|---|
| `draft` | a draft: listed, and no pin of it is judged. |
| `draft-lacks` | the draft still lacks `<part>`. |
| `known-gap` | accepted since `<since>`: `<recorded and tree, or the statement>`. Reason: `<reason>`. Where its pin could not be judged, the line ends: not judged. |
| `pin-not-held` | the registry says this repository does not hold it. |
| `skill-older` | the laid skill is from `<release>`; the product is `<release>`. Next: `skill` |
| `limits-in-force` | `<max>` packs (`default` or `repository`), `<min>` lines (`default` or `repository`). |
| `no-packs` | the config lists no pack. Next: `new` |

### Refusals of a writing command

A refusal writes nothing, prints one sentence on standard error and exits 2.

| When | Sentence |
|---|---|
| `init` and a config exists | a config exists at `<path>`; nothing was written. Edit it, or remove it and run `init` again. |
| `new` and the pack exists | a pack named `<name>` exists; nothing was written. Pass `--name`, or edit that pack. |
| The name cannot be formed or is too long | `<tool>` gives no usable name; pass `--name`. |
| `--name` that the specification's name rule refuses | `<name>` cannot name a pack; nothing was written. Pass at most 64 lower-case letters, digits and hyphens, with no hyphen first, last or twice in a row. |
| `--snapshot` that holds a folder or `..`, or a name `new` lays itself | `<file>` cannot name a snapshot; nothing was written. Pass a file name with no folder, and not one that `new` writes itself. |
| `refresh` and a name that is no pack | `<name>` is no pack under the skills root. Give the name of a pack. |
| `page` and a name that is no page | `<name>` is no page of this release; pass one of `<names>`. |
| `skill` and a folder of its name that the product did not lay | `<path>` is not the product's skill; nothing was written. Move it, then run `skill` again. |
| `prove` or `watch` without `--ask` | this step needs a person's ask; pass `--ask "..."`. |
| `pages` and no `pages-folder` | set `pages-folder` in the config. |
| `pages` and a `pages-folder` outside the root | `<path>` leaves the repository; nothing was written. Set `pages-folder` to a folder inside it. |
| `prove` and no `proofs-file` | set `proofs-file` in the config. |
| `init --harness` or `prove`, and a harness the table does not list | `<name>` is not a harness of this release; pass one of `<names>`. |
| `prove` and a scratch folder inside the repository | `<dir>` is inside the repository; pass a folder outside it. |
| `prove --grade` and a run file that is missing or lacks a field | `<dir>/run.toml` lacks `<field>`; nothing was written. Add it, or run `prove` again. |
| `prove --grade` and a transcript that is missing | `<dir>/transcripts` lacks `<question>-<arm>.json`; nothing was written. Write it, or run `prove` again. |
| `adopt` and no config | no config; run `init` first. |
| `adopt` without `--origin` | `adopt` needs `--origin TEXT`, where the pack came from; nothing was written. |
| `adopt` and no folder, or a folder with no pack mark | `<name>` is no pack under the skills root; nothing was written. Copy the pack under the skills root first. |
| `adopt` and a card or a record that does not parse | `<path>` does not parse: `<why>`; nothing was written. Correct the file and run `adopt` again. |
| `adopt` and a contract number this release does not read | `<name>` names contract `<n>`; see `page move`. Nothing was written. |
| `adopt` and a block of that name | a block for `<name>` exists; nothing was written. Edit it, or remove it and run `adopt` again. |

A link that cannot be made is no refusal, because `new` has by then written the pack: it prints
`cannot link <path>; set links = "copy" in the config, then run links.` and exits 2.

### Endings that are no judgment

Every command ends with 0, 1 or 2. Each of these prints its sentence on standard error, where it can, shows no
traceback and exits 2.

| When | Sentence |
|---|---|
| A command line that cannot be read: an unknown command or flag, a missing value | `<what>`; run `pyforge-knowledge-packs <command> --help`. |
| An error that no part of the product turned into an item | unexpected error: `<type>`: `<message>`. Nothing was judged; report it to the maintainer. |
| An interrupt (Ctrl-C) | interrupted; nothing was judged. |
| The output pipe is closed by its reader | nothing |
| A write fails | cannot write `<path>`: `<why>`. |

### Lines of commands that judge nothing

`refresh PACK` prints one line for each pin that moved, and the upstream's page of changes where `pack.toml` names one:

```text
moved  kedro-knowledge/kedro-knowledge-base.md/kedro: verified 1.9.0, pixi.lock holds 2.0.0. Changes: <address or none named>.
```

## JSON

`--format json` prints one document on standard output, and nothing else there, for every command that prints items.
Keys that do not apply are absent. A level is `cannot-judge`, `finding` or `note`; `detail` holds the named values of
the code.
There is no clock, host name or user name in it.

```json
{
  "schema": 1,
  "command": "check",
  "release": "2027.1.5",
  "exit": 1,
  "counts": {"cannot_judge": 0, "finding": 1, "note": 1},
  "limits": {"max_packs": {"value": 12, "from": "default"},
             "min_snapshot_lines": {"value": 300, "from": "default"}},
  "items": [
    {"code": "pin-moved", "level": "finding",
     "pack": "kedro-knowledge", "snapshot": "kedro-knowledge-base.md", "pin": "kedro",
     "recorded": "1.9.0", "held": "2.0.0",
     "where": [{"file": "pixi.lock", "environment": "pyforge-atlas", "platform": "linux-64"}],
     "message": "verified against 1.9.0, pixi.lock holds 2.0.0",
     "next": "pyforge-knowledge-packs page refresh"}
  ]
}
```

`schema` rises when a key changes meaning or leaves; a new optional key does not raise it, and a reader ignores keys
it does not know.

## Pages

From release Show. Plain Markdown, no front matter the repository did not ask for, and no date.

- Each page starts: `<!-- Generated by pyforge-knowledge-packs pages. Do not edit. -->`
- **`index.md`, the catalog:** one table of packs (pack, tools, snapshots with their verified versions, known gaps,
  and from release Prove the last proof), then tables of tools, one for each group of the tools list: tool, the pack
  that covers it or "none", and "not used here" for a package a pack names that the repository does not use; then the
  wanted tools and why. A draft has no row and no page. A pack with a proof that found no gain reads "no gain".
- **`<pack>.md`:** the card's frontmatter as a table, then its body, with links into `references/` rewritten to the
  snapshot pages.
- **`<pack>--<snapshot>.md`:** a short table of the record (captured, refresh, verified against), then the snapshot's
  body unchanged. Where `publish-snapshots = false`, there is none, and a card's link into `references/` is written
  as its text; a link to `questions.md` always is.

"No date" means no date of generation: a record's `captured` is printed.

## Later releases

These add codes and lines; none of release Keep's changes (pyforge-knowledge-packs:AD-22).

### Coverage (Show)

`check` does not judge coverage. `pages` writes it into the catalog, and prints:

| Code | Level | Sentence |
|---|---|---|
| `package-not-used` | note | a pack names `<package>` (`<ecosystem>`), which this repository does not use. |

A tool with no pack reads "none" in its row. There is no line for it: it is a gap, not a fault.

### Proof (Prove)

```text
$ pyforge-knowledge-packs prove kedro-knowledge --harness claude-code --scratch ../proof --ask "Imre asked, 2027-03-02"
kedro-knowledge  claude-code 2.1.0  10 questions: 9 with, 3 without, 0 set aside.
wrote docs/governance/knowledge-proofs.toml
results: ../proof/kedro-knowledge-results.json (not in the repository)
```

Before the sessions it says which harness it will start, how many sessions, and where. It asks for no confirmation: the
ask on the call is the confirmation. `prove --grade <dir>` prints the same summary line.

For a harness with no adapter, `prove` lays both copies and `run.toml`, starts nothing and exits 2:

```text
no adapter for cursor. The copies are in ../proof/with and ../proof/without.
Ask each question of kedro-knowledge/references/questions.md in both copies, and write each answer to
../proof/transcripts/<question>-<arm>.json,
fill version in ../proof/run.toml, then run: pyforge-knowledge-packs prove --grade ../proof
```

| Code | Level | Sentence |
|---|---|---|
| `proof-no-gain` | note | `<with>` with the pack and `<without>` without: no gain. |
| `read-outside` | note | question `<n>` set aside: a session read `<path>` outside its copy. |

### Watch (Prove)

```text
$ pyforge-knowledge-packs watch --ask "weekly look, 2027-03-02"
note  release-newer  kedro-knowledge/kedro-knowledge-base.md/kedro: verified 1.9.0, upstream has 2.0.0. Changes: <address>.
watch: 4 upstream lists read, 1 newer release. Exit 0.
```

| Code | Level | Sentence |
|---|---|---|
| `release-newer` | note | verified `<recorded>`, upstream has `<newest>`. Changes: `<address or none named>`. |
| `upstream-unreadable` | cannot | `<list>` could not be read: `<why>`. |

The last line of `watch` counts the lists read and the newer releases, and says "incomplete" where any was unreadable.

### Taking a pack (Share)

```text
$ pyforge-knowledge-packs adopt vizro-knowledge --origin "skills add, team data-platform"
wrote pyforge-knowledge-packs.toml
wrote .claude/skills/vizro-knowledge (link)
FINDING  pin-unmapped  vizro-knowledge/vizro-knowledge-base.md/vizro: no reader says where this repository holds it. Next: fill reader, file and lookup, or set held = false
```

## Voice

Plain, short, present tense. A message names the thing, says what is true, says why when it refuses, and says the next
step. It claims nothing that the run did not check. It does not
apologise, joke or guess at a cause. The product says "versions agree", never "current" or "correct"; "could not
judge", never "error"; "a person's ask", never "permission". It uses the PRD's nouns: pack, card, snapshot, record,
pin, registry, known gap, draft.

## Accessibility floor

- Every meaning is in words. Nothing depends on colour, position or a symbol.
- Each item is one line, so a screen reader reads it whole and a search finds it whole. A number carries its unit.
- No animation and no output that rewrites a line.
- Commands run without a prompt; no command waits for a key.
- Generated pages have one heading of each level in order and a header row in every table.
- A site that renders these pages is meant to meet WCAG 2.2 AA. The product controls the Markdown alone, so it holds the
  two page rules above and no meaning by colour; the site's theme is the adopter's.

## Key flows

**A red pull request (Imre).** The log shows one `FINDING` line. Imre runs `page refresh`, then `refresh
kedro-knowledge`, reads the upstream's changes, corrects the snapshot, moves the record last, and runs `check`: exit
0.

**A first pack (Dana).** `init kedro --harness claude-code` prints what it wrote and, as `draft-lacks` notes, what is
missing. Dana fills the pack and runs `check` until only notes remain, then removes the draft mark.

**An agent meets a finding.** The agent reads one line, has the pack, snapshot and pin, and the command that prints
the steps. The product's skill says the same steps.

## Testing with outside people

Five tasks, each on a fixture repository, without help. Each works alone and thinks aloud. *Proposed; no share is
ruled, and one round finds problems rather than proves a share.*

| Task | It passes when | It fails when |
|---|---|---|
| Lay a first pack from an empty repository | A draft exists and `check` exits 0 | They ask where to start, or write the folder by hand |
| From a red log line alone, say which pack is behind and what to run next | Pack, pin and command named | They read the code of the product, or guess |
| Say what a green run does and does not mean | "the versions judged agree", not "the pack is right" | They say the pack is correct or up to date |
| Make a `pin-ambiguous` run green | They name the places in the pin | They loosen the rule, or write a gap |
| Accept a difference as a known gap, and say when it is flagged again | A dated row with a reason; flagged when either version moves | They think the gap silences the pin for good |

## What a requirement should hold the build to

- Every code of the spine has a fixture that prints exactly one line of the form in [Output](#output), and the test
  compares the whole line.
- The last line takes one of the six forms, and matches the exit code.
- No output of any command holds a byte outside ASCII that did not come from the repository's own files.
- With `NO_COLOR` set, or with output to a file, no escape sequence appears.
- A value from a repository file that holds the escape character, a line break or a letter outside ASCII prints as
  [Output](#output) says, with the output stream set to `cp1252` too.
- Each ending of [Endings that are no judgment](#endings-that-are-no-judgment) exits 2 with no traceback.
- The JSON of a run holds the same items, in the same order, as its text.
- `--help` of each command names every flag it takes and its exit codes.
- `page refresh` prints the file that ships in the installed release.

## Open design calls

| Call | This document proposes | The other choice |
|---|---|---|
| A short second name for the command | None; the package name is the command (ruling 22) | A second entry point such as `kpacks`, which breaks `uvx` by one word and is a second name to clear |
| The flag that carries the person's ask | `--ask TEXT` on `watch` and `prove` | `--operator-ask`, the estate's own live probe's name |

## Assumptions

Nobody has confirmed these: every command and flag name, every sentence, the line format, the order of items, the
six forms of the last line, the colours, the JSON keys, the page layout, and the five tasks.
