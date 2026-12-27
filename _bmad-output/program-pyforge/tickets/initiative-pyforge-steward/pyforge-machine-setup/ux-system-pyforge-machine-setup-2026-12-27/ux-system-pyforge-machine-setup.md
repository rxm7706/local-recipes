---
title: "Design system: pyforge-machine-setup"
template: ux-system
version: 1.1.1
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

One program, `pyforge-machine-setup`, and four commands.

| Command | Does | Writes |
|---|---|---|
| `check` | Says what this computer lacks for this repository | Nothing |
| `setup` | Shows the programs, settings and start-up lines it would put in place | Nothing |
| `setup --apply` | Shows them, asks, and puts them in place | Yes; a person only |
| `save --first` | Makes the first archive and its two secrets | One new file; a person only |
| `save ARCHIVE` | Shows what a new archive would hold, asks, and makes it from the last one and this computer | One new file; a person only |
| `restore ARCHIVE` | Shows the private files it would write, asks, and writes them | Yes; a person only |

| Option | On | Means |
|---|---|---|
| `--lists PATH` | all | Read this lists file. Without it: `machine-setup.toml` at the checkout's root, then `docs/governance/machine-setup.toml` |
| `--json` | `check`, `setup` without `--apply` | The same content as JSON |
| `--only KIND` | `check`, `setup` | `programs`, `settings`, `shell`, `private`, `accounts` or `steps`. The last line says what was not looked at |
| `--to FOLDER` | `save` | Where the new archive goes. Without it: the home folder |
| `--keep here NAME`, `--keep archive NAME` | `restore` | Which one to keep where both changed. Can be given several times; `NAME` may be `all` |
| `--older` | `restore` | Use an archive older than the last one used here |
| `--drop NAME` | `save` | Leave this file out of the new archive, when the lists no longer name it. Nothing else ever takes a file out |
| `--new-lock` | `save ARCHIVE` | Make a new key, passphrase and recovery code |
| `--recovery` | `save`, `restore` | Ask for the recovery code in place of the passphrase |
| `--version`, `--help` | all | |

There is no `--yes`, and no option for a secret.

**How a command is printed.** What the product prints for a person to type is always the whole line, `pixi run --frozen --manifest-path … pyforge-machine-setup setup`, taken from the way it was started, with `--lists` when that was given. Below, *(setup)*
in brackets stands for that line, and `…` for its long part.

## Output

Findings in groups, in the order in which a person acts: programs, settings, shell, private files, accounts, your own steps, and last this product itself. One finding is one line of
state, name and what is so, and one line of what to do. The state is a word, and never only a colour or a sign. A command that several findings need is printed once, at the end.

```text
local-recipes on this computer (Ubuntu 26.04)

Programs
  second         gh is found first in /usr/bin and not in pixi's folder.
  missing        node 24.11.1 is missing.
  17 as listed

Private files
  changed        tokens.env differs from the archive of 2026-12-27 09:14.

Accounts
  signed out     GitHub is signed out, or cannot be reached. It is needed to push.
                 Next: gh auth login --web

Your own steps
  open           Print the recovery code and put it away. It opens the archive without the words.

5 things differ from the list. 23 are as listed. 1 is yours to check.
Next, to see what would be put in place:
  pixi run --frozen --manifest-path … pyforge-machine-setup setup
Next, with your last archive:
  pixi run --frozen --manifest-path … pyforge-machine-setup save ARCHIVE
Last restored here: 2026-12-27 09:14 +00:00. This check cannot see whether a newer archive exists.
```

A green run ends: `All 27 are as listed. This does not say that the list is complete or that a build passes.` When a row is not required and missing, or a step has no check, the line counts them apart: `All 27 are as listed, 1 is not
required and missing, 2 are yours to check, 1 way to start a program cannot be set.` Then comes the line on the last save or restore, or `No archive was saved or restored here.`

**A preview of `restore`** begins: `Archive of {time}, saved on {system}.`

**The preview** names each change with `add`, `change` or `install`, the file or the program, and the lines or the source. It ends: `Nothing was changed. To
make these 6 changes:` and the whole line. A changed version reads `change gh 2.86.0 to 2.108.0`, and says `lower` where it goes down.

**The question** is `Make these 6 changes? Type yes:`. Anything else than `yes` prints `Nothing was changed.` and ends at 130.

**A new archive's secrets.** First: `Two secrets come next. Nobody should see this window, and no agent should read it.` Then they are shown once, each alone on its line, between two empty lines. Then: `Type the third and the seventh word:` and `Type the last group of the code:`. A wrong answer is asked again, three times; then `typed-wrong`, and no archive
exists, so the two secrets open nothing.

## Messages

Every refusal says what happened, why, and the next step. A code never appears without its text. The values in braces come from outside and are escaped (E01-L06). *Word* is the state that is printed. An agent runs a
next step only where the last column says so; each other one is the person's.

| Code | Kind | Word | Group | Text | Next step | Agent |
|---|---|---|---|---|---|---|
| `program-missing` | differs | missing | programs | {name} {version} is missing. | *(setup)*, or the page for a program that a person installs | yes; no for a page |
| `program-other-version` | differs | other version | programs | {name} {found} is here. The list has {version}. | *(setup)* | yes |
| `program-not-first` | differs | second | programs | {name} is found first in {folder} and not in pixi's folder. | *(setup)* | yes |
| `source-missing` | differs | no installer | programs | {name} comes from {Homebrew, or: winget}, which is not on this computer. | Its page; then *(setup)* | no |
| `setting-missing` | differs | missing | settings | {file} does not hold {key, or: the listed line}. | *(setup)* | yes |
| `setting-differs` | differs | different | settings | {key} in {file} is not as listed. | *(setup)* | yes |
| `shell-not-default` | differs | not default | shell | bash is not the default shell. | The step for this system | no |
| `shell-other-program` | differs | second | shell | {way to start} finds {name} in {folder} first. | *(setup)* | yes |
| `lines-undone` | differs | second | shell | {way to start} finds {name} in {folder} first. The listed lines are in {file}, and a later line undoes them. | Look at {file}, after the product's first line | no |
| `private-missing` | differs | missing | private files | {name} is missing. | *(restore ARCHIVE)* | no |
| `private-changed` | differs | changed | private files | {name} differs from the archive of {time}. Or: {name} is not in the archive of {time}. | *(save ARCHIVE)* | no |
| `private-exposed` | differs | exposed | private files | Others can read {name}. Or: git tracks {name}. Or: git does not ignore {name} in this checkout. | `chmod 600 {file}` or Windows' own command; or: add it to `.gitignore`, and replace the key if it was ever pushed | no |
| `signed-out` | differs | signed out | accounts | {account} is signed out. It is needed to {why}. Without a `reach` in its row: {account} is signed out, or cannot be reached. | The account's `sign-in` | no |
| `step-open` | differs | open | steps | {name}. {why} | The step's `do` | no |
| `skill-old` | differs | old, or: missing | product | The skill in {folder} is from version {found}. Or: There is no skill in {folder}. | *(setup)* | yes |
| `lock-damaged` | differs | damaged | private files | One of the two locked keys in this archive changed. The {words, or: recovery code} may not open it any more. | *(save ARCHIVE --new-lock)* | no |
| `start-told` | note | cannot be set | shell | {way to start} finds {name} in {folder} first. No start-up file reaches it. | Start it from a terminal, if it needs {name} | no |
| `step-yours` | note | yours | steps | {name}: this cannot be checked. | The step's `do` | no |
| `table-old` | note | old | product | The table of {name} is {n} days old. | A newer version of the product | no |
| `private-unlisted` | note | not listed | private files | {name} is in the archive, and the lists do not name it. Or: they name it for {systems} only. It is kept there. | `--drop {name}` at the next save, if no list names it and it is not needed | no |
| `account-unknown` | unjudged | unknown | accounts | {account} could not be checked: {its program is missing, no network, no answer in 20 seconds}. | *(check)* again; or the page | yes |
| `program-unknown` | unjudged | unknown | programs | {name} could not be checked: {source} gave no answer. | *(check)* again with a network | yes |
| `shell-unknown` | unjudged | unknown | shell | {way to start} gave no answer in 10 seconds. | Open one yourself and look at what it waits for | no |
| `private-unknown` | unjudged | unknown | private files | {name} is here, and this computer has no record of an archive to compare it with. | *(restore ARCHIVE)*; or *(save --first)*, if there is no archive at all | no |
| `not-looked` | unjudged | not looked at | product | {groups} were not looked at. | *(check)* | yes |
| `file-unreadable` | refused | refused | settings | {file} is not valid {kind}, at line {n}. Nothing was changed. | Repair that line | no |
| `lists-missing` | refused | refused | product | No lists file at {places}. | `--lists PATH` | no |
| `list-wrong` | refused | refused | product | {table} {name}, line {n}: {what is wrong}. Or: The list has no row for {system}. | What is allowed there | no |
| `list-value` | refused | refused | product | {table} {name}, line {n}, seems to hold {a secret, this computer's name, a home folder}. It is not printed here. | Take it out; replace the key if it was ever pushed | no |
| `trust-key` | refused | refused | product | {key} in {file} grants trust or stops a harness from asking. It does not travel. | Take it off the row's `keys` | no |
| `name-taken` | refused | refused | programs | {name} is already offered by {environment, or: a file} in pixi's folder. | `pixi global list`, then take the name out of that environment, or move that file | no |
| `lock-replaced` | refused | refused | private files | The secrets of this archive were replaced on {time}. Nothing was written. | The newer archive, or `--older` | no |
| `lock-needed` | refused | refused | private files | This archive needs a new lock: {one of its two locked keys changed, or: its secrets were replaced on {time}}. Nothing was written. | *(save ARCHIVE --new-lock)* | no |
| `both-changed` | refused | both changed | private files | {name} changed here on {time} and in the archive of {time}. Nothing was written. | `--keep here {name}` or `--keep archive {name}` | no |
| `restore-first` | refused | refused | private files | This archive is not the last one used here, which is from {time, or: none}. Nothing was written. | *(restore ARCHIVE)* with this archive, and then save again | no |
| `changed-meanwhile` | refused | refused | product | {file} changed after the preview. Nothing was written. | Run it again | no |
| `place-public` | refused | refused | private files | {folder} is in a git checkout. | `--to FOLDER` outside it | no |
| `place-not-ignored` | refused | refused | private files | git {tracks, or: does not ignore} {file}. A key there could be pushed. | Add it to `.gitignore`; if git tracks it, take it out of git and replace the key | no |
| `too-large` | refused | refused | private files | The private files are {n} MB together. The limit is 64. | Take a file off the lists | no |
| `archive-unknown` | refused | refused | private files | {file} is not an archive of this product, or was made by a newer version. Or: There is no file {file}. | The right file, or a newer version of the product | no |
| `archive-locked` | refused | refused | private files | This secret does not open this file. The words may be wrong, or the file changed. These look the same. | Type it again; then download the file again; then `--recovery` | no |
| `archive-wrong` | refused | refused | private files | The archive holds {a link, a path outside its place, two names that differ only by case}. | Do not use this file. Take an earlier one | no |
| `archive-foreign` | refused | refused | private files | This archive belongs to {repository}. | The archive of this repository | no |
| `archive-older` | refused | refused | private files | This archive is from {time}. The last one used here is from {time}. | The newer one, or `--older` | no |
| `typed-wrong` | refused | refused | private files | What was typed is not what was shown. No archive was made. | *(save --first)* again | no |
| `needs-person` | refused | refused | product | This command writes, and a person runs it. {There is no terminal here, or: {marker} says that an agent started it}. | Run it yourself in a terminal: {the whole line} | no |
| `tool-missing` | refused | refused | programs | {git, Homebrew, winget, or pixi {floor}} is needed for {what}, and is not here. | Its page | no |
| `system-unknown` | refused | refused | product | {system} is not one that this product knows. | The list of systems | no |
| `usage` | refused | refused | product | {what does not fit: an option that is not known, one that is missing, two that do not go together}. | `--help` | no |
| `write-failed` | failed | failed | product | {file} could not be written: {no room, not allowed, in use}. Done: {names}. Not done: {names}. | Clear the cause and run it again; it goes on from there | no |
| `tool-failed` | failed | failed | programs | {pixi or mise} ended with {value} at {name}. The others were done: {names}. | {The command of that tool alone}, to see its own words | no |
| `unexpected` | failed | fault | product | This is a fault of the product, in {module}, line {n} ({type of error}). | The address for reports | no |

What a tool prints is never shown, because it can hold a line of a person's file. The next step gives the command that shows it.

## Endings

Each command ends in one of these ways. The words stand on the last lines.

| Ending | Last words | Value |
|---|---|---|
| `check`, the preview: as listed | The green line above; for `setup`: `Nothing to change.` | 0 |
| The same: something differs, or would be changed | The count, and the next command | 1 |
| The same: nothing differs, something was not judged | `Nothing differs, and {n} could not be judged.` | 3 |
| Refused | The refusal, its next step, `Nothing was changed.` | 2 |
| `setup --apply`, done | `Made 6 changes. The files from before are in {folder}. Open a new terminal, and then:` with the steps and sign-ins left | 0 |
| `save`, done | `{file} is written and closed. It is only on this computer: move it to where you keep it.` Then each file that was carried over or lacks | 0 |
| `save --new-lock`, done, added to the line above | `Old copies still open with the old secrets. On each other computer, restore this file before you save there. If someone saw the old secrets, replace the keys too.` | 0 |
| `save --first`, on a computer with a record, before the question | `This starts a new line. Not on this computer, and so not in it: {names}.` | None yet |
| `restore --recovery`, done, added to the line below | `The words were not used. If you no longer have them, make a new lock: (save ARCHIVE --recovery --new-lock)` | 0 |
| `restore`, done | `Wrote {n} files. The files from before are in {folder}. They hold the old keys until you delete them.` | 0 |
| Nothing to do | `Nothing to change.` Or, for `save`: `Nothing changed since the archive of {time}. No new one was made.` | 0 |
| `setup --apply`, with a program that has no installer here | The findings `source-missing`, and what was done | 2 |
| Something failed after a write | The failure, done and not done, the folder of copies | 2 |
| The person did not say `yes` | `Nothing was changed.` | 130 |
| Ctrl-C | `Stopped.` For a command that writes, also done and not done. While secrets are shown: `No archive was made. The words above open nothing.` | 130 |
| The reader of a pipe goes away | None | 130 |

**Exit values.** 0 as listed, or done. 1 something differs. 2 refused before any write, or failed; a failure says what was done. 3 nothing differs, and something could not be judged or `--only` left
a group out. 130 stopped.

## JSON

`check --json`, schema 1: `schema`, `product`, `repository`, `system`, `exit`, `findings` (each with `code`, `kind`, `word`, `group`, `name`, `text`, `next` as the whole line to type, and `who`: `agent` where the table of codes says yes, else `person`),
`counts`, `not_looked_at`, `last_archive` (time and what was done, or null). It holds no value, no name of a computer and no path of a person's home: `~` stands for it.
Fields are only added within a schema.

## The skill

One file, under 120 lines. Its description says when to use it: a program is missing, a sign-in fails, a new computer, "is this computer ready". It holds, in this order:

1. Run `check --json`. Read `code` and `next`.
2. Run what has `who: agent`. Give the person each command that has `who: person`, one at a time, and say what it will ask.
3. Run only `check` and `setup` without `--apply`. They start the checks of sign-ins and steps that the repository's lists name, so ask the person first in a repository that they do not know.
   Never run `setup --apply`, `save` or `restore`. Never open a file that a `[[private]]` row names, and never ask the person for a passphrase, a code or a key.
4. To add a program or a file, change the lists in a pull request. Put no value in them.
5. What the product cannot do: stop a program that runs as the person from reading a file.

It lists no allowed tools, because in one harness that would allow them without a question (T4).

## Later releases

Names and screens are drawn at each revisit. Decided now: a new command follows look, plan, ask, act; the page of computers (E11) is one HTML file that meets WCAG 2.2 AA and is
never written into a checkout.

## Voice

- Plain words, short sentences, the person's own names for things. A file, not an artifact.
- Say what is so, and then what to do. No blame and no praise.
- "Private file", never "secret" for a file that is only personal. "Locked", never "secure".
- Never say that a computer is "safe" or "in sync". The product knows neither.
- One sentence up to 100 characters in the text's fixed parts. A finding of two sentences may take two lines. A whole line to type is never cut.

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
| Another computer saved since | `save ARCHIVE` says to restore first; `restore ARCHIVE`; `save ARCHIVE`; move the new file |
| Forgot the words, or someone saw them | `restore ARCHIVE`, with `--recovery` if they are forgotten; `save ARCHIVE --new-lock`; move the new file; restore it on each other computer; delete the old files; replace the keys if someone saw the words |
| Both changed | `restore` names the file with both times; `--keep here` or `--keep archive` |
| The way back | the guide's page; the folder of copies, which each writing command names |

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
| Each ending's words and value | E01-L08 |
| One table for each file at `save` and at `restore` | E05-L03, E06-L05 |
| `archive-locked` does not say which | E06-L03 |

## Open calls

1. The whole line is long to type, so the product prints it for copying. A repository can give it a short task of its own; the product adds no second name.
2. Whether `check` should say "as listed" for each row or only count them. Drawn as a count; `--json` has the counts too.

## Assumptions

- English only.
- A person reads the first and the last line and skips the rest. So the count and the next step stand there.
