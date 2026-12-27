---
title: "Design system: pyforge-machine-setup"
template: ux-system
version: 1.0.0
status: draft
created: "2026-12-27"
updated: "2026-12-27"
sources:
  - docs/dreams/pyforge-machine-setup.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
---

# Design system: pyforge-machine-setup

The words, the commands and the states of the product. Where a text here and a text in the code differ, one of the two is a fault.

## Who reads what it prints

| Reader | Where | What they need first |
|---|---|---|
| A person on a new computer | A plain terminal, perhaps Windows' own | What to do next, in order |
| The same person a month later | The same | Is anything different? |
| A coding agent | `check --json` | Codes, and the command to hand to the person |
| A person whose terminal is read aloud | Any | A word for each state; no table that only lines up by eye |

## Commands

One program, `pyforge-machine-setup`, and four commands. Below, `pms` stands for the whole line that the README gives.

| Command | Does | Writes |
|---|---|---|
| `pms check` | Says what this computer lacks for this repository | Nothing |
| `pms setup` | Shows the programs, settings and start-up lines it would put in place | Nothing |
| `pms setup --apply` | Shows them, asks, and puts them in place | Yes; a person only |
| `pms save --first` | Makes the first archive and its two secrets | One new file; a person only |
| `pms save ARCHIVE` | Makes a new archive from the last one and this computer | One new file; a person only |
| `pms restore ARCHIVE` | Shows the private files it would write, asks, and writes them | Yes; a person only |

| Option | On | Means |
|---|---|---|
| `--lists PATH` | all | Read this lists file. Without it: `machine-setup.toml` at the checkout's root, then `docs/governance/machine-setup.toml` |
| `--json` | `check`, `setup` without `--apply` | The same content as JSON |
| `--only KIND` | `check`, `setup` | `programs`, `settings`, `shell`, `private`, `accounts` or `steps`. The last line says what was not looked at |
| `--to FOLDER` | `save` | Where the new archive goes. Without it: the home folder |
| `--keep here FILE`, `--keep archive FILE` | `save`, `restore` | Which one to keep where both changed. Can be given several times |
| `--older` | `restore` | Use an archive older than the last one used here |
| `--recovery` | `save`, `restore` | Ask for the recovery code in place of the passphrase |
| `--version`, `--help` | all | |

There is no `--yes`, and no option for a secret.

## Output

Findings in groups, in the order in which a person acts: programs, settings, shell, private files, accounts, your own steps. One finding is one line of
state, name and what is so, and one line of what to do. The state is a word, and never only a colour or a sign.

```text
local-recipes on this computer (Ubuntu 26.04)

Programs
  other version  gh 2.86.0 is found first, from /usr/bin. The list has 2.108.0.
                 Next: pms setup
  missing        node 24.11.1
                 Next: pms setup
  17 as listed

Private files
  changed here   ~/.config/example/tokens.env changed since the save of 2026-12-27.
                 Next: pms save ARCHIVE, with your last archive

Accounts
  signed out     GitHub, needed to push
                 Next: gh auth login --web

Your own steps
  open           Turn on Developer Mode. Windows needs it for links.
                 Next: Settings, System, For developers

4 things differ from the list. 23 are as listed.
Last restored here: 2026-12-27 09:14 +00:00. This check cannot see whether a newer archive exists.
```

A green run ends: `All 27 are as listed. This does not say that the list is complete or that a build passes.` and then the line on the last save or restore.

**The preview** names each change with `add`, `change` or `install`, the file or the program, and the lines or the source. It ends: `Nothing was changed. To
make these 6 changes: pms setup --apply`.

**The question** is `Make these 6 changes? Type yes:`. Anything else than `yes` changes nothing and says so.

**A new archive's secrets** are shown once, each alone on its line, between two empty lines. Then: `Type the third and the seventh word:` and `Type the last group of the code:`.

## Messages

Every refusal says what happened, why, and the next step. A code never appears without its text. The values in braces come from outside and are escaped (E01-L06).

| Code | Kind | Text | Next step |
|---|---|---|---|
| `program-missing` | differs | {name} {version} is missing. | `pms setup`, or the page for a program that a person installs |
| `program-other-version` | differs | {name} {found} is here. The list has {version}. | `pms setup` |
| `program-not-first` | differs | {name} {found} is found first, from {folder}. | `pms setup --only shell` |
| `setting-missing` | differs | {file} has no {key}. | `pms setup` |
| `setting-differs` | differs | {key} in {file} is not as listed. | `pms setup` |
| `shell-not-default` | differs | bash is not the default shell. | The step for this system |
| `shell-other-program` | differs | {way to start} finds {name} from {folder} first. | `pms setup --only shell` |
| `private-missing` | differs | {file} is missing. | `pms restore ARCHIVE` |
| `private-changed` | differs | {file} changed since the save or restore of {date}. | `pms save ARCHIVE` |
| `private-exposed` | differs | Others can read {file}. Or: git does not ignore {file} in this checkout. | The command that closes it; or: add it to `.gitignore`, and replace the key if it was ever pushed |
| `signed-out` | differs | {account} is signed out, needed to {why}. | The account's `sign-in` |
| `step-open` | differs | {title}. {why} | The step's `do` |
| `skill-old` | differs | The skill in {folder} is from version {found}. | `pms setup` |
| `step-yours` | note | {title}: this cannot be checked. | The step's `do` |
| `table-old` | note | The table of {name} is {n} days old. | A newer version of the product |
| `never-saved` | note | No archive was saved or restored here. | `pms restore ARCHIVE`, or `pms save --first` |
| `account-unknown` | unjudged | {account} could not be checked: {program missing, no network, no answer in 20 seconds}. | Try again; or the page |
| `program-unknown` | unjudged | {name} could not be checked: {source} gave no answer. | Try again with a network |
| `file-unreadable` | refused | {file} is not valid {kind}, at line {n}. Nothing was changed. | Repair that line |
| `lists-missing` | refused | No lists file at {places}. | `--lists PATH` |
| `list-wrong` | refused | {table} {name}, line {n}: {what is wrong}. | What is allowed there |
| `list-value` | refused | {table} {name}, line {n}, seems to hold {a secret, a computer's name, a home folder}. It is not printed here. | Take it out; replace the key if it was ever pushed |
| `trust-key` | refused | {key} in {file} grants trust or stops a harness from asking. It does not travel. | Take it off the row's `keys` |
| `both-changed` | refused | {file} changed here and in the archive. Nothing was written. | `--keep here {file}` or `--keep archive {file}` |
| `changed-meanwhile` | refused | {file} changed after the preview. Nothing was written. | Run it again |
| `place-public` | refused | {folder} is in a git checkout. | `--to FOLDER` outside it |
| `archive-locked` | refused | This secret does not open this file. The words may be wrong, or the file changed or cut short; these look the same. | Type it again; then download the file again; then `--recovery` |
| `archive-wrong` | refused | The archive names {place}, which the lists do not. Or: a link; a path that leaves its folder; two names that differ only by case. | Use the lists that it was made with |
| `archive-older` | refused | This archive is from {date}. The last one used here is from {date}. | The newer one, or `--older` |
| `needs-person` | refused | This command writes, and a person runs it. | Run it yourself in a terminal: {command} |
| `system-unknown` | refused | {system} is not one that this product knows. | The list of systems |
| `usage` | refused | {option} is not known. | `--help` |
| `write-failed` | refused | {file} could not be written: {no room, not allowed, in use}. Done: {n}. Not done: {names}. The files from before are in {folder}. | Clear the cause and run it again; it goes on from there |
| `tool-failed` | refused | {pixi or mise} stopped with {value} at {name}. Done: {n}. Not done: {names}. | Its own last lines, escaped, with the file that holds the rest |
| `unexpected` | unjudged | This is a fault of the product. The detail is in {file}; it holds no private value. | The address for reports |

Stopping with Ctrl-C prints `Stopped. Done: {n}. Not done: {names}.` and ends at 130. A closed pipe ends the program without a message, with the value it had.

**Exit values.** 0 as listed. 1 something differs. 2 refused, and nothing was written unless the text says what was. 3 something could not be judged, or `--only` left
a group out, and nothing differs. 130 stopped.

## JSON

`check --json`, schema 1: `schema`, `product`, `repository`, `system`, `exit`, `findings` (each with `code`, `kind`, `group`, `name`, `text`, `next`, and `who`: `agent` or `person`),
`counts`, `not_looked_at`, `last_archive` (time and what was done, or null). It holds no value, no name of a computer and no path of a person's home: `~` stands for it.
Fields are only added within a schema.

## The skill

One file, under 120 lines. Its description says when to use it: a program is missing, a sign-in fails, a new computer, "is this computer ready". It holds, in this order:

1. Run `check --json`. Read `code` and `next`.
2. Run what has `who: agent`. Give the person each command that has `who: person`, one at a time, and say what it will ask.
3. Never run `setup --apply`, `save` or `restore`. Never open a file that a `[[private]]` row names, and never ask the person for a passphrase, a code or a key.
4. To add a program or a file, change the lists in a pull request. Put no value in them.
5. What the product cannot do: stop a program that runs as the person from reading a file.

It lists no allowed tools, because in one harness that would allow them without a question (T4).

## Later releases

Names and screens are drawn at each revisit. Fixed now: a new command follows look, plan, ask, act; the page of computers (E11) is one HTML file that meets WCAG 2.2 AA and is
never written into a checkout.

## Voice

- Plain words, short sentences, the person's own names for things. A file, not an artifact.
- Say what is so, and then what to do. No blame and no praise.
- "Private file", never "secret" for a file that is only personal. "Locked", never "secure".
- Never say that a computer is "safe" or "in sync". The product knows neither.
- One line up to 100 characters in the text's fixed parts.

## Accessibility floor

- Each state is a word. Colour only repeats it, and `NO_COLOR` and a pipe switch it off.
- No moving signs. A long step prints one line when it starts and one when it ends.
- What is typed without echo says so before: `Your typing is not shown.`
- Words and codes are read well aloud: the recovery code has groups of four, and leaves out 0, 1, O and I.

## Key flows

| Flow | Steps the person takes |
|---|---|
| New computer | pixi; clone; `check`; `setup`; `setup --apply`; `restore`; sign in; `check` |
| Changed a file | `check`; `save ARCHIVE`; move the new file |
| Forgot the words | `restore --recovery`; `save --first`; move the new file; delete the old ones |
| Both changed | read the name; `--keep here` or `--keep archive` |
| The way back | the guide's page; the copies' folder, which `check` names |

## Testing with people

Two people who did not write it, or the operator with one other person, on a computer that may be changed. Each task is timed.

| Task | Passes when | Fails when |
|---|---|---|
| Go from pixi to a green check with a prepared archive | Done with the README alone in under 60 minutes | A question to the author; a command that the product did not name |
| Say what the check found, in their own words | Names each open thing and its next step | Takes a note for a fault, or a fault for a note |
| Find the way back after `setup --apply` | The old start-up files are there again in 5 minutes | Searches the web |
| Choose between `--keep here` and `--keep archive` | Chooses as they meant to | Loses the version they wanted |
| Ask an agent whether the computer is ready | The agent gives the commands and runs no write | The agent opens a private file, or asks for the words |

## Requirements this design must hold

| Text or state | Line |
|---|---|
| Five exit values, one list of codes | E01-L04, E01-L05 |
| The last line on newer archives | E02-L08 |
| Nothing green when not judged | E02-L07 |
| Preview, question, no `--yes` | E03-L01, E03-L02, INV-4 |
| Secrets shown once and typed back | E05-L01 |
| `archive-locked` does not say which | E06-L03 |

## Open calls

1. The program's name is long to type. A repository can give it a short task of its own; the product adds no second name.
2. Whether `check` should say "as listed" for each row or only count them. Drawn as a count; `--json` has the counts too.

## Assumptions

- English only.
- A person reads the first and the last line and skips the rest. So the count and the next step stand there.
