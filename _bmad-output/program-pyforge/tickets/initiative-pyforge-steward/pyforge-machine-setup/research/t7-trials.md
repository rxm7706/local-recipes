# T7 trials: what the tools below the product did when they were run

Run on 2026-12-27 on one Linux machine by the lead session, in home folders made for the purpose. The real home was not touched. **Nothing
here ran on macOS or Windows.** Versions: `mise` 2026.12.19, `pixi` 0.87.0, `age` 1.4.0 and `pyrage` 1.4.0, each from conda-forge. Each
finding was seen in the output of the run; what is inferred says so.

## 1. `mise` writes settings

A folder of our own held a `mise.toml` with a `[dotfiles]` table, and `mise -C <folder> dot apply` ran against a trial home.

| Asked for | What happened |
|---|---|
| A line at the top of `.bashrc` (`line`, `position = "prepend"`) | Written once, above a file that returns early |
| Lines at the end (`block`) | Written between markers that name `mise` |
| A key merged into a JSON file with comments (`merge`, `format = "jsonc"`) | The key was added. The comment and the person's own `permissions` stayed |
| The same without `format` | Refused: "failed to parse the JSON target" |
| Keys merged into `.gitconfig` (`format = "ini"`) | Added in a section of their own. A blank line was added |
| A whole file with `permissions = "0600"` | Written with that mode |
| A second run | The same bytes |
| A person changes a merged key | `status --missing` names the file and ends at 1; `apply` puts it back |
| `dot diff` | Shows each change as a patch, and with it the text around the change |

**Four things the product must allow for.**

1. **One bad file stops the rest, after some were written.** With one JSON file that could not be read, the whole-file entries were
   written first, no line or key was changed, and the run ended at 1. So the product must read every target before it calls `mise`.
2. **It takes no line back.** `dot unapply` refuses while one entry is a `line`, "line edits have no ownership marker", and then removes
   nothing. So the way back is the product's own copy.
3. **It keeps a history of its own** in a Git folder below its state folder. A private value that it copied into place was not found
   in that folder. The history was not looked at with a file that had changed twice, so the product gives `mise` no private file.
4. **A person's own `mise` settings can join.** With `MISE_CONFIG_DIR`, `MISE_STATE_DIR`, `MISE_DATA_DIR`, `MISE_CACHE_DIR` and
   `MISE_SYSTEM_CONFIG_DIR` set to folders of the product, a setting planted in the person's own file played no part, and the result was right.

A `block` cannot stand at the top of a file: `position` is refused for it. A `line` can.

## 2. `mise` reports programs

`mise bootstrap packages status --json` gave, for each source, whether it can be used here and a state for each package: `installed` for an
`apt` package, with its version; `skipped` for a `winget` package on Linux; `error` for a Homebrew cask while the network was switched off,
because it reads the cask's page to judge. So a check without a network cannot judge casks (code: could not judge). `conda:` packages are not
known to it without a plugin, which does not matter, because `pixi` installs those.

## 3. The lock

The design of the archive was run twice: with the `age` program and its `batchpass` plugin, and inside one Python process with `pyrage`.

| Step | Result |
|---|---|
| A random key locked by a passphrase, and again by a recovery code | Each opened it alone |
| Content locked by the key | Opened with it |
| A wrong passphrase, one changed byte, a file cut short, a file made with another key, a file that is not `age` | All refused; none gave content |
| Which of these it was | The library gives nearly the same message for all. The product cannot tell them apart |
| A file that `pyrage` wrote, opened by the `age` program | Opened |
| Time | About 2 seconds for each lock or unlock with `pyrage`, half a second with `age`; 5 MB took the same 2 seconds |

`pyrage` is on conda-forge for Linux x86-64, Apple silicon and Windows x86-64 (read from the channel's record). With it, no passphrase
passes through another process, a file descriptor or the environment.

## 4. The start-up files

The guide's lines were run on Linux in 14 trial homes: three laid out as Ubuntu's, six as macOS's, four as Windows', and one inside a pixi
environment. Among them are Ubuntu's own files, a file that returns early, a `.bash_profile` that hides `.profile`, two files that call each other,
zsh, and pixi's bash missing or broken. Each home got the lines twice. The guide's first text failed 13 of 30 checks. The present text fails none. Three causes matter to the product:

- `pixi global`'s launcher for bash sets `CONDA_PREFIX` to bash's own environment, which misleads build scripts. The lines
  start bash's program file directly.
- A `.bash_profile` that is created makes bash skip `.profile`. The lines call it.
- Ubuntu has no `curl` at first. `wget` is there.

## 5. The two tables of a save and a restore

After the review of 2026-12-27 the rules for a save and a restore were tried as a model, before any code: one file, three computers, and every order of an edit, a deletion, a save and a restore, up to
nine steps, five archives and six versions. A fault is a version that disappears although nobody saw it or chose against it.

| Rules | Steps tried | Result |
|---|---|---|
| The first draft: any archive may be saved from, and one agreed version is trusted for every archive | 825,189, up to seven steps | Versions lost, the shortest after three steps: edit, save, restore the archive from before |
| The PRD's two tables | 18,229,142, up to nine steps | None lost |
| The same, with saves that another file caused | 22,004,190, up to eight steps | None lost |
| The same, from an archive that does not hold the file yet while two computers have one | 89,933,344, up to eight steps | None lost |

The model says nothing of `settings` keys, of a new lock or of a stop half-way. Stories 217.4, 218.2 and 218.3 test the program itself.

## What is still open

1. All of part 1 on Windows and macOS, with `mise` from conda-forge.
2. `winget`, `brew` and casks from `mise`, on a real computer, with the administrator's question.
3. Bash as the default in Windows Terminal, and in each harness's own terminal.
4. `pyrage` and a private access list on Windows.
