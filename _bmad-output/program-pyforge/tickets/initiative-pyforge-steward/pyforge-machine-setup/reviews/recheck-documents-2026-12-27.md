# Recheck of the documents at version 1.1.0, 2026-12-27

A fourth independent session read the reworked documents and the outcomes of the first two reviews. The outcomes are the lead session's; the report below them is as it was written, with decision ids written
in full and finding 20 shortened. It completes the outcomes of findings 9 and 15 of the PRD's review and 7, 8, 15 and 23 of the design's.

## What became of each finding

| Finding | Outcome |
|---|---|
| 1 | Fixed. Such a start is the note `start-told`, counted apart and outside the exit value; E02-L07 names all five notes; OKR-3 speaks of the ways that are held |
| 2 | Fixed. Restore takes out a named key that the archive's version lacks, after the copy, and INV-14 excepts it. `--drop` works only when the lists no longer name the file, so no save brings it back |
| 3 | Fixed. Such a file has no last agreed version: a conflict at `restore`, `private-changed` at `check`, which is known and not unjudged |
| 4 | Fixed. Both tables go by the row's systems first |
| 5 | Fixed as far as it can be. The manifest and the state hold the replaced locks; `lock-replaced` and `lock-needed` (E06-L12). A computer that never saw the new lock cannot know of it, so the product says it when the lock is made |
| 6 | Fixed. The main checkout, found through git. The field `checkout` is gone. `--lists` is defined |
| 7 | Fixed. Judged by its commands, which are required; a program with none is a step |
| 8 | Fixed. `source-missing` stops only its own rows; the press release names Homebrew |
| 9 | Fixed. `lines-undone`, for the person |
| 10 | Fixed. A `line` for a harness's file is refused, and one that holds a known option anywhere; the limit is stated |
| 11 | Fixed. Sign-in and step checks in all three places; the claim on the preview is dropped |
| 12 | Fixed. The test design and INV-6 tell the two kinds of row apart |
| 13 | Fixed. The preview of a restore begins with the archive's time and system (E06-L01) |
| 14 | Fixed. The three texts stand in *Endings* |
| 15 | Fixed. The limit is in the sentence |
| 16 | Fixed. INV-2 lists the whole files that the product writes itself, and pyforge-machine-setup:AD-9 agrees |
| 17 | Fixed. `restore` goes on; `save` refuses with `lock-needed` |
| 18 | Fixed. The folder carries an ignore file of its own |
| 19 | Fixed by narrowing the line. An environment that conda activates is not kept first, and the README says so |
| 20 | Fixed. The faults stand as faults that a tool must guard against |

## The report

Read at `cd7449972`. **The branch moved while I read**: four commits followed, the last `51fcfe521` (02:28). The findings below were checked
again at `51fcfe521`. Line numbers are those of `51fcfe521`.

Short names. All plan paths are under `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/`.
PRD = `prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md`. SPINE = `arch-spine-.../arch-spine-pyforge-machine-setup-2026-12-27.md`.
DESIGN = `ux-system-.../ux-system-pyforge-machine-setup.md`. TEST = `test-design-.../test-design-pyforge-machine-setup.md`.
PRFAQ = `prfaq-.../prfaq-pyforge-machine-setup.md`. DREAM = `docs/dreams/pyforge-machine-setup.md`.

Counts: **1 BLOCKER, 10 MAJOR, 9 MINOR.**

### The two outcome tables

The 8 blocker outcomes hold by the text, with the gaps in findings 2 to 4. Of the 41 major outcomes, these do not fully hold:
review 1 nos. 9 and 15 (findings 17, 16); review 2 nos. 7, 8, 15 and 23 (findings 18, 14, 11, 15).

### BLOCKER

**1. BLOCKER. PRD:447, 453-454 against PRD:106, 315-318. On a Mac, `check` can never end at 0.**
What is wrong: the table of starts marks "A program started from the desktop" as *Told* on macOS and Windows, and *Told* means that
`check` names a difference that no line repairs. The new-computer journey ("`check` ends at 0"), OKR-1 and the rehearsal (Story 220.4,
"from pixi to a green check") need 0.
Evidence: an app started from the Dock gets the system's path, not pixi's (research T2, line 43), so it finds Apple's `git` and
`python3`. The only code is `shell-other-program`, kind `differs` (DESIGN:113), so the exit is 1. PRD E02-L07 allows only three noted
things, and this is not one. OKR-3 "100% of all ways listed" is out of reach for the same reason. Windows has the same where WSL's
`bash.exe` or the Store's `python` alias is present.
Fix: make a *Told* row a note with its own code, counted apart on the last line and outside the exit value. Add it to E02-L07.

### MAJOR

**2. MAJOR. SPINE:118; PRD:305, 524, 221. A key that was removed from a settings file comes back.**
What is wrong: computer A removes a listed key (a token that was withdrawn) and saves. B restores. The table says "Writes the
archive's", but the editor only replaces a value or adds a key, "and touches no other byte", and INV-14 forbids removing a person's
line. B keeps the old key. The state records the archive's version, so `check` says `private-changed`, and B's next save puts the old key
back into the archive for every computer.
The same return happens with `--drop NAME` while the row is still listed: PRD:296 adds the file again at the next save on any computer
that holds it, and it is not named as re-added.
Fix: say that restore removes a named key that the archive's version lacks (after the copy), and except that from INV-14. Record a
dropped name in the manifest so that a later save asks before adding it again.

**3. MAJOR. PRD:302-309; SPINE:133-136. No rule for a single file with no last agreed version.**
What is wrong: a row added to the lists, or renamed, after the last archive used here has no hash in the state, while the record is
otherwise good and the archive follows. None of the three stated cases applies (PRD:309), and "Changed" and "The last agreed version"
have nothing to compare with. One builder writes the archive's file over the person's own; another calls it a conflict. `check` has the
same gap: PRD:405 names only a missing record, so a builder may end at 0.
A rename adds one more effect: the old name is "no longer on the lists" and is carried in the archive until someone types `--drop`.
Evidence: the model of T7 part 5 used one file and says nothing of several.
Fix: "A file that the last archive used here did not hold has no last agreed version." Give it `private-unknown` in `check`, and a fixture.

**4. MAJOR. PRD:242, 297, 302-307; SPINE:135. `restore` ignores `systems`.**
What is wrong: the save table speaks of "another system"; the restore table, E06, DESIGN and `decide(here, archive, agreed)` do not. A
`[[private]]` row with one path and `systems = ["windows"]` is "Missing" on Linux, so the key is written there. On save, such a file that
exists here matches two rows at once (PRD:295 and 297).
Fix: add to the restore table and to E06 "a file whose row does not name this system is not written, and is named".

**5. MAJOR. PRD:279-283, 290; SPINE:133. A new lock can be undone without a word.**
What is wrong: after A makes a new lock, B still holds the old archive. `save OLD` on B is accepted, because it is the last one used
there, and writes a new archive under the exposed secrets with B's current keys, perhaps the replaced ones. A later `restore` of that
archive on A sees two parted lines; where no file differs it writes nothing, records it as the last used, and A's next save stays on the
old lock. The state holds nothing about the lock, though the manifest has the hash of both locked keys.
Fix: keep those hashes in the state and refuse, or warn on, an archive with a replaced lock. Make `--new-lock` print "save on no other
computer until it has restored this file".

**6. MAJOR. PRD:238, 252; SPINE:64, 133. A git worktree is not decided, and can put an old key into the archive.**
What is wrong: "relative to the checkout" then means the worktree, but the state is one file for each repository. In a worktree an
ignored `.env` is missing, so `check` differs and `restore` writes another copy of the keys there. A stale copy in a worktree passes
`restore-first`, and "Here, and different" makes `save` take it over the newer one. `[repository] checkout` is in the schema and no line
uses it. With `--lists` outside a checkout, the base is not stated.
Fix: say which folder relative paths start from (suggest the main checkout, found through git), what `checkout` is for, and what
`--lists` does.

**7. MAJOR. SPINE:71; PRD:247, 392; DESIGN:107. A program with the source `person` cannot be judged or built as written.**
What is wrong: SPINE sends "every other source" to `mise bootstrap packages`, and `person` is not a manager of `mise`. No line says how
`check` knows such a program is there; a desktop app may name no command. One builder treats it as missing (never 0), another as done
(false green). DESIGN also marks its next step, a download page, as one that an agent runs.
Fix: judge a `person` row by its `commands`, require them or treat the row as a step (`step-yours`); `who: person` for its next step.

**8. MAJOR. SPINE:88; DESIGN:148; PRD:432. On a new Mac without Homebrew, `setup --apply` may refuse everything.**
What is wrong: SPINE checks before the first action "that each source can be used", and `tool-missing` (Homebrew, winget) is of the kind
`refused`. PRD E03-L08 says that a program that cannot be installed does not stop the others. The journey and PRFAQ:43 ("What do I
install by hand? pixi") name no Homebrew.
Fix: an absent installer fails only its own rows, or the lists and the guide say that Homebrew is installed by hand first.

**9. MAJOR. SPINE:126; DESIGN:113; TEST:124. `check` says to run `setup`, and `setup` says there is nothing to change.**
What is wrong: a start-up file is "judged by its text" and "gets nothing twice". In TEST row 11 (a later line undoes the line), or where
a person's own line puts a system copy first, `check` gives `shell-other-program` or `program-not-first` with next step `(setup)`, agent
"yes". `setup` adds nothing and ends at 0. An agent loops.
Fix: when the lines are present and another copy still wins, give a different next step: the file to look at, `who: person`.

**10. MAJOR. SPINE:117-118; PRD:201. A `line` setting can switch off a safety prompt.**
What is wrong: `travel` judges a row by its `keys`, and a harness file never travels whole as a private file. A `[[setting]]` with `line`
has no keys. A line written into a harness's TOML file, or an alias with a skip-permissions flag written into a start-up file, is not
refused. Story 215.3 now tests "a trust key in a `[[setting]]` row", which a `line` row does not have.
Fix: refuse a `line` row for any file of the trust table, and check start-up lines against the known flags or state the limit.

**11. MAJOR. PRFAQ:47, 84; DESIGN:191; PRD:623. Review 2 no. 15 is not settled: step checks are not told.**
What is wrong: `check` also runs `[[step]] check` commands. The press release and the skill speak only of sign-in checks, so a person or
agent in an unknown repository is not warned. PRD:623 says "the preview shows them", and no line makes the preview show any check command
(E03-L01 names programs and files).
Fix: say "sign-in and step checks" in all places, and either add the commands to the preview in a line or drop that claim.

### MINOR

**12. MINOR. PRD:199, 400; DESIGN:117; TEST:118.** TEST row 5 gives `account-unknown` for a check without network. E02-L05 and DESIGN give
`signed-out` for a row without `reach`, also offline. INV-6 says accounts without network "could not judge". Fix: limit row 5 and INV-6 to
rows with `reach`.

**13. MINOR. DESIGN:92; PRD:309.** On a computer with no record (new, or state folder deleted) an old archive restores with no warning, and
nothing requires the preview to show its age. Fix: the `restore` preview begins with the archive's date and time.

**14. MINOR. DESIGN:157-180. Review 2 no. 8.** No words exist for E06-L07 ("say to make a new lock"), E05-L09 ("old copies still open") or
E05-L01 ("which files are not here"). Fix: add the three texts to *Endings*.

**15. MINOR. PRFAQ:36. Review 2 no. 23.** "refuses a write that a coding agent started" has no limit, while the same page says this claim
had to be given up. Fix: add the stated limit to the sentence.

**16. MINOR. PRD:184-187; SPINE:78-81. Review 1 no. 15.** INV-2 lets the product write only private files, copies, state and the archive.
The skill folders, `path.sh`, `hand-over.sh`, the bash link and the terminal fragment are not in what SPINE gives `mise`. Fix: list them
in one of the two places.

**17. MINOR. PRD:526; DESIGN:120. Review 1 no. 9.** "`save` asks for `--new-lock`" does not say whether `save` stops. `lock-damaged` is
`differs`, not `refused`, so one builder writes the new archive with the damaged block. Fix: say which.

**18. MINOR. PRD:212; DESIGN. Review 2 no. 7, one case.** A home folder that is a git work tree holds the folder of copies (old keys).
INV-11 forbids it; no code or words say what happens. Fix: a code, or say that the folder carries its own ignore file.

**19. MINOR. PRD:460; SPINE:122-126; the guide's `path.sh`.** E04-L02 keeps an active conda environment first. The lines that the package
ships are the guide's, which handle pixi and `VIRTUAL_ENV` only. Fix: add the conda case to the guide's lines.

**20. MINOR. Public page.** Shortened here on purpose. No name, address, computer name, hardware, storage place or value found. Two places said more than they need about the operator's computer. *Outcome:* both are reworded.

### Found at `cd7449972` and already mended by `51fcfe521`

A restore that wrote no file left no state (SPINE pyforge-machine-setup:AD-10); TEST's invariant table did not match the Stories; Story 215.3 allowed exit 1
after `--apply` and had no trust check; Story 220.1 could not pass before 220.4's records and read no PRD.

### What I checked by script

The names of the 47 codes against PRD, SPINE, TEST and the Stories (no unknown name). Every `Enn-Lnn` citation in DREAM, PRD, SPINE,
DESIGN, TEST and PRFAQ (each cited line says what is claimed). All 59 lines of E01 to E07 are in a Story's `covers`. The risk table's Story
numbers exist.

### What I did not check

- Nothing ran: there is no product. Nothing on macOS or Windows; finding 1 rests on T2 and the PRD's words.
- The research files t1 to t6 (searched only), the naming study, the report on the Stories, the ready-to-build page.
- Epics 221 to 225. Story descriptions and surfaces; Verify texts only in part after `51fcfe521`.
- Whether the trust table of T4 is complete, and whether `mise` behaves as SPINE says.
