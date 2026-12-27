# Review of the design system, test design, press release and naming study, 2026-12-27

An independent session's report on version 1.0.0 of the four. Version 1.1.0 answers it. The outcomes are the lead session's; the report below them is as it was written,
with decision ids written in full and finding 33 shortened.

## What became of each finding

| Finding | Outcome |
|---|---|
| 1 | Fixed. `private-unknown`, of the kind `unjudged`; the note `never-saved` is gone |
| 2 | Fixed. Both tables stand in the PRD; Stories 217.4 and 218.2 test each cell |
| 3 | Fixed. The terminal's profile starts a program of Windows that falls back to `cmd`; the Shells trial picks its form; Story 216.3 has the line's own words; the rehearsal opens a terminal with pixi's bash renamed |
| 4 | Fixed. An account row may have `reach`; without it the text says that it is one of the two |
| 5 | Fixed. `lists-missing` everywhere |
| 6 | Fixed. One table of endings in the design system, with words and values; `failed` is a kind; `not-looked`; a closed pipe gives 130; a save with nothing changed writes nothing |
| 7 | Fixed. A code for each case; the table has 47 |
| 8 | Fixed. The section *Endings* |
| 9 | Fixed. The whole line is printed, and the short form is gone |
| 10 | Fixed. A conflict refuses the whole restore; changed only here is left and named |
| 11 | Fixed. `restore-first` refuses every archive but the last one used here |
| 12 | Fixed. The table has a column that says what an agent may run |
| 13 | Fixed. The table has the printed word of each code |
| 14 | Fixed. E06-L09, risk R-16, priority 0 |
| 15 | Fixed by saying so. The press release, the README's first section and the skill say that `check` runs the lists' commands, which is the same trust as running the repository's code |
| 16 | Fixed. The first copy is kept; the way back takes out the product's lines and leaves the person's; tested after four more runs |
| 17 | Fixed. E05-L10 and risk R-18 |
| 18 | Fixed. Each row of the set names its code; what a green run says in words stands apart; an account check that ends at 0 while signed out is a stated limit |
| 19 | Fixed. The seven lines, and seven more, are priority 0 |
| 20 | Fixed. Markers in settings files too; no tool's output is shown; encoded forms; a sandbox that records writes; a fault is injected; a warning stands before the secrets |
| 21 | Fixed. A table of the ways with what fails; the ancestor and author rules; no waiver for R-01 to R-03; skips need a reason |
| 22 | Fixed. E01-L08, risk R-17, a full disk and a stop in the tests |
| 23 | Fixed. Each claim is reworded, and the page lists what it gave up |
| 24 | Fixed. The six questions are there |
| 25 | Fixed. A rule for each trial; the guide is timed once before the build; the third rule points to the PRD's list |
| 26 | Fixed. A table of invariants with level and Story; each Story's `covers` names its lines |
| 27 | Fixed. The rule is now for one sentence, and the two texts are split |
| 28 | Fixed. The sample is drawn again |
| 29 | Fixed. Reworded, with a group for the product itself |
| 30 | Fixed. The spine says how a line is found and which code a broken file gets |
| 31 | Fixed. Both times are shown; `--new-lock` replaces the second first save |
| 32 | Fixed. The phrase is dropped and the cost is stated from release Match on |
| 33 | Fixed. See the note at the finding |
| 34 | Fixed, each of the eight |

## The report

2026-12-27. The reviewer wrote none of what was read and changed nothing in the repository.

**Short names used below.** DESIGN is the design system (`ux-system-pyforge-machine-setup.md`). TEST is the test design.
PRFAQ is the press release with hard questions. NAMING is the naming study. PRD and SPINE are the governing PRD and the
architecture spine. "Story 214.2" is entry 2 of epic 214 in that epic's `tickets.toml`.

**The worktree moved during the review.** Tickets were written and committed while I read. TEST, PRFAQ, SPINE, research
t4 and t6 were then edited, uncommitted, at 02:04. The diff I read after that shows id qualification and path notation
only, so the findings below still apply.

**Counts.** 3 BLOCKER, 22 MAJOR, 9 MINOR.

### What I read

- `docs/how-to/plan-and-build-a-pyforge-product.md`, `docs/dreams/pyforge-machine-setup.md`, the PRD: in full.
- DESIGN, TEST, PRFAQ, NAMING, SPINE: in full.
- Research t4 and t7 in full; t3 in part; t1, t2, t5, t6 by search only.
- `docs/how-to/set-up-macos-windows-or-linux.md`: most of it (lines 1-130 and 190-355).
- Sister product: test design in full; design system in part; press release and naming study by heading.
- Story checks in `tickets.toml`, selected ones, and pattern searches over all of them.

### Findings: BLOCKER

**1. BLOCKER — TEST, "The false-green set", row 8; DESIGN, Messages, `never-saved`; SPINE pyforge-machine-setup:AD-10, pyforge-machine-setup:AD-13.**
What is wrong: a state file that is missing, cut short or newer makes `check` print a note and exit 0, although it
cannot say whether any private file changed.
Evidence: pyforge-machine-setup:AD-10: such state "counts as never saved or restored here". DESIGN gives `never-saved` the kind `note`. pyforge-machine-setup:AD-13:
notes give 0. TEST row 8 lists this state under "Each has a test that must not end at 0", and the False green gate needs
every row shown failing. PRD E02-L07 (p0): not judged means 3. Story 214.2 asks for `never-saved` here and names no exit.
Story 220.1 needs each protection of the set to turn the gate red.
Fix: add an unjudged code (for example `private-unknown`: "{file} cannot be compared: there is no record of a save or
restore here.") when private files are listed and present and state is unusable. Keep `never-saved` as a note only when
no listed private file is present. Put the code in the table and in Story 214.2.

**2. BLOCKER — SPINE pyforge-machine-setup:AD-10, "the table of nine cases"; TEST R-08; DESIGN, Commands.**
What is wrong: no document says what `save` and `restore` do in each case. Only "both changed: refuse" is stated. Two
builders can differ in ways that lose a key.
Evidence: pyforge-machine-setup:AD-10 names nine cases and gives no outcomes. TEST R-08 (score 6) rests on "the nine cases of pyforge-machine-setup:AD-10". Story
217.4 passes when "a table of the nine cases gives the listed result"; there is no list. Undefined:
(a) `save` when only the archive's copy changed: a builder who saves what is on this computer reverts the newer value.
(b) `save` when the file is missing here (deleted by mistake, or a row for another system): carried from the last
archive, or dropped? PRD E05-L03 builds from what this computer has.
(c) `restore` when the person deleted the file here.
(d) What state records after `save --keep archive`, where the local file still differs. If it records the archive's
hash, the next save sees "changed here only" and silently overwrites the kept version.
Fix: write the 3 by 3 table for `save` and for `restore` into pyforge-machine-setup:AD-10, each cell with action, code, exit and what state
records. State the carry-over rule: an entry of the last archive that this computer does not hold is carried unchanged
and named.

**3. BLOCKER — SPINE pyforge-machine-setup:AD-9 (Windows); PRD E04-L04; PRFAQ, "Will it break my shell?".**
What is wrong: on Windows, a terminal that opens without pixi's bash is not designed. The check of the Story was
weakened to something a broken terminal passes.
Evidence: pyforge-machine-setup:AD-9 sets the terminal's default profile to a fragment and sets the variable that tells Claude Code which bash
to use. In the guide both point at `%USERPROFILE%\.pixi\envs\git\Library\bin\bash.exe` with no fallback. PRD E04-L04
(p0, closes R-02): "a new terminal shall still open, with the system's shell". Story 216.3 checks instead that "with
pixi's bash missing the command prompt's profile is still there". PRFAQ says "a new terminal opens even when pixi's bash
is gone". What Windows Terminal shows for a missing program was not run; that the default profile then fails is my
inference. TEST's shell lane cannot start Windows Terminal, and the rehearsal (220.4) does not break bash.
Fix: make the profile start a program of the system that runs pixi's bash if it starts and otherwise `cmd` or
PowerShell, or leave the default profile alone. Set the harness variable only while the file starts, and name it in
`check`. Restore E04-L04's words in 216.3, start the profile's own command with bash missing and broken, and add that
step to the rehearsal.

### Findings: MAJOR, design

**4. MAJOR — DESIGN, `account-unknown`; PRD E02-L05.**
What is wrong: an offline computer is told it is signed out.
Evidence: run in an empty home, with a fake token, in a network namespace with no network: `gh auth status` exits 1 and
says "The token in GH_TOKEN is invalid", with gh 2.108.0 and 2.86.0. An `[[account]]` row holds only a program and its
arguments; nothing says which result means offline; the product opens no connection (INV-6). So `check` gives
`signed-out`, exit 1, and tells the person to sign in again. Story 214.3 asks both "a check that ends at 1 gives
`signed-out`" and "one that ... is offline gives `account-unknown`"; with real `gh` both apply.
Fix: give the row a way to tell the two apart (a second probe, an exit value or a text for "could not reach"), or state
that any non-zero result is `account-unknown` unless the row says which result means signed out.

**5. MAJOR — PRD E01-L03 against DESIGN, Messages.**
What is wrong: two names for one code.
Evidence: PRD: "code `list-missing`, exit 2". DESIGN: `lists-missing`. Story 213.2 follows DESIGN. The PRD governs.
Fix: choose one name and change the other two places.

**6. MAJOR — Exit rules: PRD E01-L04, INV-9, INV-10; SPINE pyforge-machine-setup:AD-13; DESIGN, "Exit values".**
What is wrong: the three do not agree, and several endings have no value.
Evidence:
(a) DESIGN, TEST row 9 and Story 214.3: `--only` with nothing differing gives 3. pyforge-machine-setup:AD-13 derives the value from kinds only
and has no such kind. The PRD is silent.
(b) `write-failed` and `tool-failed` have the kind `refused`, so they give 2 after files were written. INV-9 (p0) checks
"for each code that refuses" that the home is unchanged. These two cannot pass.
(c) No value is stated for: `setup` preview with changes; answering anything but `yes`; `setup --apply` when sign-ins are
left; `save` that wrote an archive with `private-missing`.
(d) INV-10: a command that wrote, run again with nothing changed, writes nothing. `save` always writes a new file
(E05-L02).
(e) Closed pipe: "with the value it had". Before judgment ends there is none; `check | head -1` is undefined. Story 213.1
tests only that no message appears.
(f) pyforge-machine-setup:AD-13 says `unexpected` gives 3, but by its own order a run with a difference and `unexpected` gives 1.
Fix: one table in pyforge-machine-setup:AD-13 and DESIGN, command by outcome. Give failures after a write a kind of their own, outside INV-9.
Give a fixed value for a closed pipe. Say what `save` does when nothing changed.

**7. MAJOR — DESIGN, Messages: refusals and states with no code.**
What is wrong: the list is closed (E01-L05: a code outside it fails a test), yet these have no code.
Evidence and cases:
- a source that cannot be used, such as no Homebrew or no `winget` (pyforge-machine-setup:AD-4 checks it);
- a program name already offered by another pixi environment (TEST R-11 "refuse");
- archive content over 64 MB (pyforge-machine-setup:AD-7);
- archive not found, not an archive, or a newer format: it would read "This secret does not open this file", which is
  wrong;
- the person's pixi below the floor (SPINE, Assumption 1: "`check` says so");
- the folder of copies inside a git work tree (INV-11; `place-public` advises `--to`, which is wrong here);
- an empty lists file, or rows only for other systems (TEST row 10; Story 213.2 says "do not end at 0");
- a named private key absent or of another kind (TEST row 7);
- a shell start that passes the 10-second limit (pyforge-machine-setup:AD-5);
- `--keep` naming a file with no conflict (Story 217.4: exit 2); `restore` with no archive; `--json` with `--apply`
  (`usage` says "{option} is not known", which fits none);
- the skill absent (`skill-old` speaks of a found version);
- words or group typed back wrongly in `save --first`.
Fix: add a code, text, next step and kind for each.

**8. MAJOR — DESIGN: endings with no words.**
What is wrong: the person sees something, and the design does not say what.
Evidence: nothing to change in `setup`, `setup --apply` or `restore` (the preview's only end line is "To make these 6
changes"); INV-10 "says so"; a "no" answer "says so"; the end of `save` (E05-L08: where the file is, and that moving it
is the person's step; no file name pattern is given anywhere); E06-L07 "say to make a new lock"; E04-L07 "say for each
system how to go back" (no command and no message; DESIGN says `check` names the copies' folder, and no line or code does
that); after `setup --apply`, nothing says to open a new terminal, so on a new computer the next command listed, such as
`gh auth login --web`, is not found in the same window.
Fix: give each its words and exit value in DESIGN.

**9. MAJOR — DESIGN, Commands, `pms`; Messages; Output.**
What is wrong: the messages tell the person to run a program that does not exist.
Evidence: DESIGN calls `pms` a short form used in the document ("Below, `pms` stands for the whole line"), but the sample,
the preview and the next steps print `pms setup`. Open call 1: "the product adds no second name". A person or agent who
runs `pms setup` gets "command not found"; the DESIGN's own test fails on "a command that the product did not name".
Fix: state what is printed. Either the whole line, with `--lists` when it was given, or a short task in the folder's
`pixi.toml` that the line names.

**10. MAJOR — DESIGN, `both-changed`, against PRD E06-L05.**
What is wrong: one says nothing is written, the other leaves the conflicting file and, by implication, writes the rest.
Evidence: DESIGN: kind `refused`, "Nothing was written". E06-L05: "`restore` shall leave it, name it, and take a choice
for each file". Story 217.4: "a conflict gives `both-changed` with nothing written". Story 218.2: "a file that changed here
is left and named". E06-L05 also covers "changed here only", where "changed here and in the archive" is untrue.
Fix: decide one (INV-9 favours refusing all) and change the other; word the here-only case.

**11. MAJOR — PRD E06-L06; DESIGN, Options, `--older`.**
What is wrong: an older archive is refused by `restore` but accepted by `save`.
Evidence: computer B restored a newer archive from computer A. B then runs `save` with an older download. A new archive
is written without A's changes. It carries the newest date, so `archive-older` never fires later. State holds the newer
id, so the product could have seen it.
Fix: apply `archive-older` to `save` too.

**12. MAJOR — DESIGN, JSON and "The skill".**
What is wrong: the skill runs what has `who: agent`, and no document says which codes those are.
Evidence: the message table has no `who` column. Next steps include `gh auth login --web`, "Repair that line", "add it to
`.gitignore`", and `pms setup`.
Fix: add a `who` column. Allow `agent` only for `check` and the preview.

**13. MAJOR — DESIGN, Output and "Accessibility floor": the state words.**
What is wrong: "Each state is a word" is the floor, and the words are not defined.
Evidence: the sample shows five words. The table of 35 codes has no word column, and there is none for refused, unjudged
or note. The test with people fails a person who "takes a note for a fault", and the text gives no way to tell them apart.
Fix: add the printed word for each code.

**14. MAJOR — PRD, The lists and E06; SPINE pyforge-machine-setup:AD-11; TEST risk register.**
What is wrong: `restore` may write a private file into a public checkout. This is the first fault the Dream says the
product must not repeat.
Evidence: a private path may be relative to the checkout. A git work tree is refused for the archive (E05-L07) and for
copies (INV-11), never for a restored file. pyforge-machine-setup:AD-11: "A link is followed, and the file behind it is replaced", so a link
committed in a repository can send a key into a tracked file; E06-L04 refuses links inside the archive only. `check`
reports `private-exposed` afterwards. TEST has no risk and no fixture.
Fix: before the first write, refuse a target that git tracks or does not ignore, also when reached through a link. Add a
risk of score 6 or more and a p0 test.

**15. MAJOR — PRFAQ, "Do I have to trust the repository?"; DESIGN, "The skill"; TEST R-10.**
What is wrong: `check` runs the repository's commands without showing them. The press release says `setup` shows them
first.
Evidence: account checks and step checks are programs with arguments from the lists. `check` is the first command in the
journeys and the flows, and the skill tells an agent to run it. R-10's protection ("arguments only as lists; a scan for a
shell start") does not stop a row that names `bash -c`. A harness asks its person about `check`, not about what `check`
starts. INV-3 cannot be promised for programs the product does not know.
Fix: correct the answer. Either show each command and require the person's yes for that lists file before `check` runs
it (unjudged until then), or limit account checks to a closed set.

**16. MAJOR — SPINE pyforge-machine-setup:AD-11 against PRD E04-L07 and PRFAQ.**
What is wrong: the way back is lost after three more writing runs.
Evidence: pyforge-machine-setup:AD-11: "Copies of the last three runs are kept; older ones are removed". E04-L07: the start-up files "from
before, byte for byte". PRFAQ: "It keeps a copy of all that it changes." TEST R-02 would try the way back straight after
one `setup`, so it passes. A byte-for-byte return also drops lines the person added since (INV-14).
Fix: keep the first copy of each file until the person removes it, beside the last three. Test the way back after four
writing runs, and say what happens to later edits.

**17. MAJOR — SPINE pyforge-machine-setup:AD-7, pyforge-machine-setup:AD-11; DESIGN, `write-failed`: the archive itself.**
What is wrong: "whole or not at all" covers private files, not the archive.
Evidence: pyforge-machine-setup:AD-11 names private files. Nothing says how `save` writes the archive. A full disk or Ctrl-C can leave a cut
file under the final name. It later reads as "the words may be wrong", and the flows tell the person to move the new
file and, after new secrets, delete the old ones.
Fix: write under a temporary name, open it again with the key, then rename. Test with a full disk and a stop.

### Findings: MAJOR, test design

**18. MAJOR — TEST, "The false-green set": rows the design cannot express, and rows that are missing.**
Evidence: row 5 ("ends at 0 with an error in its text for a program known to do so") has no field in an account row and
no named program. Rows 7 and 10 have no code (finding 7). Row 6 maps in Story 214.2 to `private-changed`, whose text
needs a date that a never-saved computer lacks. Missing: a step with no check (`step-yours` is a note, exit 0, last line
"All 27 are as listed"); a missing row with `required = false` (same); a shell start that times out; a reader that fails
and returns no facts; an account check run offline (finding 4).
Fix: give rows 5, 6, 7 and 10 a field or code. Make the last line count "as listed", "not required and missing" and
"yours to check" apart. Add the missing rows.

**19. MAJOR — TEST, "Coverage plan", priority 0.**
What is wrong: lines that the top risks rest on are p1.
Evidence: p0 omits E02-L02 (judge the computer, not the environment), E02-L04 (`private-exposed`, the measured fault),
E02-L05 (account that cannot be checked), E04-L06 (early return and loop; a terminal that hangs, R-02), E05-L04 (only
named keys travel; otherwise a sign-in and trust go with the file), E05-L07 (archive into a git checkout), E06-L06
(older archive over newer files, R-08). R-03, the only score-9 risk, is about `check`, and of E02's eight lines
E02-L07 alone is p0.
Fix: raise these seven to p0.

**20. MAJOR — TEST, risks R-01 and "Marker" gate: ways to a leaked value that are missed.**
Evidence:
- Markers are planted in private files only (INV-5's check). A token in a settings file the product merges into or reads
  (an `env` block of a harness file) is never marked. It can reach the screen through `tool-failed` ("Its own last lines")
  or a `mise` diff, which shows the text around a change (t7).
- A raw search misses JSON-escaped, `\xNN`-escaped (the product's own escaping), UTF-16 and base64 forms.
- INV-8's "write trap over the whole disk" has no mechanism here; a guard inside the test process does not see writes by
  `mise` and `pixi`.
- DESIGN claims the `unexpected` detail file "holds no private value". Nothing injects a fault whose message carries one.
- `save --first` shows both secrets on a terminal. Some harnesses give an agent a tool that reads the person's terminal
  panel. `needs-person` does not help, since a person runs it. No document says so.
Fix: plant markers in settings files too; keep tool output off the screen or filtered; search encoded forms; name the
write trap (a sandbox that records all processes); add fault injection; warn before showing secrets and in the README.

**21. MAJOR — TEST, "Quality gates": gates that can pass or be waived without judging.**
Evidence:
- Lines: compares a version string. A line never put into `gates/lines.toml`, and with no test, is not noticed; Story
  220.1 reads only files of the folder, so it cannot compare with the PRD.
- Records: "signed by the operator" with no check of the commit's author, and no ancestor rule with source and lock
  unchanged. The shared page requires both. `by` (Story 220.4) is text anyone can write.
- Risks: "each of 6 and more names a passing test or a dated waiver" lets R-01, R-02 and R-03 be waived, against the
  Summary ("none may be waived"). "Open" is not defined; a waiver needs no owner or reason; any passing test counts.
- No rule on skipped tests. A test skipped on Windows (its terminal library is not chosen) is not a failure.
- No gate needs p1 or p2 tests to pass or be waived.
- Trial records "that the gates read": no gate row reads them. `gates/risks.toml` and `gates/waivers.toml` are not named,
  nor the jobs that prove "the three systems".
- "Ways a gate can pass" is a sentence, not a table saying what fails each.
- Stand-ins record a version; nothing fails when it differs from the locked `mise`.
Story 220.1 repairs some of this (a removed line, a skipped job, a trial record, a waiver date). Note there: "a trial's
record ... older than the code" would always fail, since trials run before the code, unless "code" is defined.
Fix: pass the PRD's path to the gate and compare the line ids; add the author and ancestor checks; forbid waivers for
R-01 to R-03; fail on skips without a written reason; add p1/p2 and trial rows; table the ways with their failing test.

**22. MAJOR — TEST: endings the shared page asks for are untested.**
Evidence: TEST has no row or fixture for Ctrl-C at a prompt, a full disk, or an unexpected error, and no fault injection
(searched: pipe, Ctrl, interrupt, disk, usage, unexpected). Stories test a closed pipe (213.1, message only) and usage
(213.3); none tests Ctrl-C, `write-failed` or `unexpected`. An uncaught Python error exits 1, which here means "differs".
The sister's test design has this as risk R-03.
Fix: add a risk, fault injection at each module boundary, and one row for each ending with its words and value.

### Findings: MAJOR, press release

**23. MAJOR — PRFAQ: claims that the PRD does not give, or that are false.**
Evidence:
- Headline, "a second one makes it so": `setup` does not restore private files, sign in or do a person's steps (E03's
  "Done when" leaves them).
- "On Windows, macOS and Linux": Supported is Ubuntu 24.04 and 26.04, Apple silicon and Windows 11 x86-64. Another Linux
  gets pixi's programs only. Intel Macs and Arm are not looked up (SPINE, Deferred).
- "with the same bash": a `[[program]]` row has one `version` for all systems, and conda-forge has no `bash` for Windows
  (t2, t5); there it comes inside the `git` package and cannot be named at bash's version.
- "the product takes no write from it": INV-4 states the limit (an agent that opens its own terminal and hides its marker
  gets past), and SPINE's open question 2 allows a harness with no marker.
- "Is a green check a promise? It says that everything on the repository's list is on this computer": not so for
  `step-yours`, `required = false` and `never-saved`.
- Verdict, "The promise holds": nothing is built and nothing has run on macOS or Windows.
Fix: "a few commands"; name the three supported systems; "the same git, GitHub tool and Python, and a bash from
conda-forge"; "it refuses a write that a harness started, with one stated limit"; state what green leaves out; "the
promise can hold".

**24. MAJOR — PRFAQ, Customer FAQ: hard questions a doubtful buyer would ask, missing.**
Evidence: (a) "Will my other computers tell me they are behind?" No (E02-L08). The Dream says "The check on each other
computer says so, by name"; release Match does not do that, and the page does not say it. (b) "How do I remove it, or
undo what it did?" (programs are never removed; start-up lines, default profile, a variable and copies stay). (c) "Why
not a dev container, chezmoi or a shell script?" (d) "What runs on my computer when I type `check`?" (e) "Which computers
does it run on?" (f) "Does anything leave my computer?"
Fix: add the six, each answered from the PRD.

**25. MAJOR — PRFAQ, "Stop rules".**
Evidence: rule 2 compares the rehearsal with "the guide by hand"; nothing times the guide (the OKR says "Not measured";
Story 220.4 times the product only), so the rule cannot fire. Only the Engine trial has a stop rule; Shells, Lock and
Start have none. Rule 3 counts "two of the five things": PRFAQ's five (with sign-ins) are not the PRD's five (with the
agent shown no value).
Fix: time the guide by hand once before the build and record it; give each trial a rule or say why not; point rule 3 at
the PRD's list.

### Findings: MINOR

**26. MINOR — TEST, "Coverage plan".** No line is left out, but 37 of the 50 lines are covered only by "the other
lines", and no line or invariant is given its own test, level or Story. Story numbers 212 to 220 are not explained (212 is the trials,
213 to 219 are E01 to E07, 220 the gates). SPINE pyforge-machine-setup:AD-9's host test (guide lines equal package lines) is absent; Story
220.2 has it. The sister design has an invariant-to-test table. Fix: add the table and the mapping.

**27. MINOR — DESIGN, "Accessibility floor", "up to 100 characters".** Two messages break it: the fixed text of
`archive-locked` is 115 characters and of `archive-wrong` 122 (measured). The whole start line is 104. Fix: split them.

**28. MINOR — DESIGN, Output, the sample.** It says "4 things differ" and shows 5. It is headed "Ubuntu 26.04" and lists
"Turn on Developer Mode. Windows needs it". Its first line matches neither `program-other-version` nor `program-not-first`.
Fix: correct the three; the sample will become a fixture.

**29. MINOR — DESIGN, Messages: texts that do not fit their case.** `private-changed` needs `{date}` when there is none.
`setting-missing` says "{file} has no {key}" for a `line` row, which has no key. `needs-person` does not say why (no
terminal, or which marker), against "what happened, why, and the next step". `skill-old`, `never-saved` and `table-old`
fit none of the six stated output groups without a guess, although JSON requires `group`. "Done: {n}" has no unit. Fix: reword and add a group.

**30. MINOR — DESIGN, `list-wrong` with SPINE pyforge-machine-setup:AD-6.** The message and E01-L02 need a row's line number. `tomllib` returns
none. No code is named for a file that is not valid TOML. Fix: say how lines are found, and which code a broken file gets.

**31. MINOR — DESIGN, choices and next steps that mislead.** `both-changed` shows no date or size to choose by, yet the
test with people judges that choice. `never-saved` on a new computer offers `save --first`, which starts a second line of
saves. `save --recovery` keeps the forgotten passphrase's block without saying so. "Forgot the words" says delete the old
archives, while `save --first` holds only this computer's files. Fix: show both times; offer `save --first` only when
there is no archive; warn; delete old files only after every system has saved.

**32. MINOR — NAMING.** "'Machine: Foundry' is an unrelated phrase" in the estate: a search of tracked files finds it
nowhere else. "After release Share it costs each repository an edit of its lists" understates a rename: release Match
already puts the name into `~/.config/pyforge-machine-setup/path.sh` and the start-up lines, the state and copies folders,
the archive's first line and the skill's folder. Fix: cite or drop the phrase; state the cost from release Match.
The first choice is confirmed free: PyPI, conda-forge, npm and crates.io each answered 404 on 2026-12-27.

**33. MINOR — Privacy (public repository).** Shortened here on purpose. A pattern search found no personal name, computer name, hardware model, email, postal address or secret value.
Three places said more of the operator's first archive than a public page should. *Outcome:* the details are out, and Story 220.3 adds to the guide that copies of it are deleted.

**34. MINOR — Words that a reader with plain English would misread.**
- PRD E05-L02, "write a new file beside no other" (meaning: never over another file).
- DESIGN, "2 refused, and nothing was written unless the text says what was."
- DESIGN, `private-exposed`, "The command that closes it" (closes the file? meaning: makes it readable by you only).
- DESIGN, "Fixed now: a new command follows look, plan, ask, act" ("fixed" reads as repaired; say "Decided now").
- TEST, "`gates/lines.toml` names the PRD's version and equals it" (what equals what).
- TEST, "are not older than its last change" (whose).
- PRFAQ, "puts those needs in one file of the repository" (reads as if the product writes it; a person does).
- PRFAQ, "the product takes no write from it".

### Code names and kinds

- The PRD names 25 codes. 24 stand in DESIGN's table under the same name. `list-missing` does not (finding 5).
- SPINE names `archive-locked` and `unexpected`. Both are in the table.
- The reverse: the table has 35 codes. Neither PRD nor SPINE names `changed-meanwhile`, `list-value`, `lists-missing`,
  `never-saved`, `program-unknown`, `system-unknown`, `table-old`, `tool-failed`, `usage`, `write-failed`.
- Kinds agree where the PRD gives an exit (`list-wrong` and `list-missing` 2; an account not checked 3). pyforge-machine-setup:AD-13 also turns
  any code into a `note` for a row with `required = false`, which the table's one kind per code does not show.

### Numbered lines and invariants that end in something seen, but lack code, words or value

E01-L03 (5); E02-L05 (4); E02-L07 (1, 18); E03-L01 and L02 (6, 8); E03-L03 (7); E03-L07 (8); E04-L04 (3); E04-L07 (8, 16);
E05-L01 (7); E05-L03 (2, 6); E05-L08 (8); E06-L03 (7); E06-L05 (10); E06-L07 (8); E07-L01 (7); INV-10 (6, 8); INV-11 (7).

### Coverage count

E01 7, E02 8, E03 7, E04 7, E05 8, E06 8, E07 5: 50 lines. 16 invariants. Priority 0: 13 lines and 8 invariants.
Priority 1: the other 37 lines and 7 invariants. Priority 2: INV-15. None is left out formally (finding 26). Each risk of
6 or more names a Story, and the Story numbers resolve in the tickets. Whether those close the risks: findings 2, 3, 14,
20, 21, 22.

### Ten runs: what the person would see

1. **First time on a computer.** pixi's own output while the folder's environment is built. `check`: programs `missing`,
   private files missing, sign-ins, `step-open`, the `never-saved` note; exit 1. `setup`: preview. `setup --apply`: the
   question, a line at the start and end of each long step, the list of what is left. Gaps: `pms` (9); no "open a new
   terminal" (8); exit not stated (6); `save --first` offered (31).
2. **Nothing to do.** `check`: "All 27 are as listed. This does not say..." and the last-restore line; 0. `setup`,
   `setup --apply`, `restore`: no words (8). `save`: writes a new file anyway, against INV-10 (6).
3. **Offline.** Cask rows "could not be checked"; `gh` shows `signed-out`, which is wrong (4). `setup --apply`:
   `tool-failed` after some writes, value 2 (6). On the very first run pixi cannot build the environment and no product
   message appears.
4. **Ctrl-C.** "Stopped. Done: {n}. Not done: {names}.", 130. For `check` the two lists mean nothing. While secrets are on
   screen, nothing says they now open no file. No test (22).
5. **Closed pipe.** No message; value undefined (6).
6. **Disk full.** "{file} could not be written: no room..." with the copies' folder; 2. A cut archive may stay (17).
7. **Wrong passphrase.** "This secret does not open this file..." then type again, download again, `--recovery`; 2. A file
   that is no archive reads the same (7). The line is too long (27).
8. **Both changed.** "{file} changed here and in the archive. Nothing was written." with the two `--keep` forms; 2.
   Nothing to choose by (31); what happens after `--keep archive` is unstated (2); `restore` disagrees with the PRD (10).
9. **A wrong list.** "{table} {name}, line {n}: {what}.", 2; line numbers (30). A missing file has two code names (5).
   An empty file has no code (7).
10. **An agent.** `check --json` with `code`, `next`, `who`; the repository's checks run as a side effect (15); `who` is
    undefined (12). A write gives "This command writes, and a person runs it...", 2, with no reason (29).

### What I did not read or could not check

- Nothing of the product exists, so nothing of it ran. Nothing ran on macOS or Windows. Windows Terminal's behaviour with
  a missing program is inferred.
- The offline `gh` run was on Linux, with a fake token in an empty home. It does not show what other account programs do.
- Research t1, t2, t5 and t6 were searched, not read through. Vendor pages behind the research were not opened.
- The PRD's figures from t1 (stars, release dates) and t5 (`pixi exec`) were not checked again.
- The sister's design system, press release and naming study were skimmed.
- Not every Story was read; the ticket wording, epic order and surfaces were not reviewed. Nothing outside the four
  documents and the named decisions was judged for its own sake.
- No detector or gate of the repository was run.
- The registry lookups cover the first choice only, and no trademark search was made.
