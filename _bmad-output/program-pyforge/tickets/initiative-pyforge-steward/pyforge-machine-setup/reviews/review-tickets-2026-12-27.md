# Review of the epics and Stories, 2026-12-27

An independent session's report on Epics 212 to 225 at version 1.1.0 of the documents. The outcomes are the lead session's; the report below them is as it was written, with decision ids written
in full.

## What became of each finding

| Finding | Outcome |
|---|---|
| T1 | Fixed. Trust and named keys are tested through `setup` (217.2), `save` (217.3) and `restore` (218.3); the archive made by hand moved to 218.3 |
| T2 | Fixed. The copy is in the checks of 215.3, 216.1 and 218.3, also with `--keep archive` |
| T3 | Fixed. 220.1 ends when the gate names the three rehearsal records and nothing else; 220.4 asks for exit 0 |
| T4 | Fixed. 218.2 proves the function and the preview; `--keep`, the three homes and the ten waiting changes are run on the writer in 218.3 |
| T5 | Fixed. Marker values, written files, and the run without a person stand in 215.2, 215.3, 217.3 and 218.3 |
| T6 | Fixed. 218.3 runs a save after a restore, also after one that wrote no file; pyforge-machine-setup:AD-10 says that such a restore writes the state |
| T7 | Fixed. 217.4 covers E05-L02 too |
| T8 | Fixed. The question and any answer but `yes` are checked for each command that writes |
| T9 | Fixed. 0 |
| T10 | Fixed. Tried on `--apply` among ten waiting changes |
| T11 | Fixed. 215.3 waits on 215.2, and the three checks are there |
| T12 | Fixed. `step-open` and a passing step |
| T13 | Fixed. 213.3 tells the systems apart, and 215.2 runs a fixture of another Linux |
| T14 | Fixed. 212.1 makes the four lanes, each with one small test |
| T15 | Fixed. Every Story of the release is dispatched with `--hold-landing` |
| T16 | Fixed. 220.2 waits on the Stories that build what it runs |
| T17 | Fixed. The guard is in 212.1, with a planted test that must fail |
| T18 | Settled. The repository allows all actions (read from GitHub on 2026-12-27), so no act is owed |
| T19 | Fixed. Both paths are in the surfaces, and the policy file is in the entry of Epic 212 |
| T20 | Fixed. `too-large` |
| T21 | Fixed. The PRD's words |
| T22 | Fixed. Both are said, with a failure shown for the supply gate and the risks |
| T23 | Fixed. One line of the record for each |
| T24 | Fixed. The question stands in 213.1's `unknown` |
| T25 | Fixed. One clause each; 216.2 and 216.3 cover E04-L02 and E04-L06 too |
| T26 | Fixed. An epic's invariants are now those of its Stories |

## The report

**Verdict: not ready to dispatch. Three blockers, each mended by a few clauses in a Verify; no Story needs to be cut again.**

Judged: commit `a0d8d488d` on `portable-checkout`. The later commits up to `d15b7bf9b` change no ticket, and `cd7449972` mends the Story counts of ready-to-build.

Paths are under `tickets/epic-pyforge-machine-setup-…/tickets/`. "L30" is the `Verify:` line of the Story file.

### Findings

| No. | Severity | Story, line | What is wrong | Smallest fix |
|---|---|---|---|---|
| T1 | blocker | 217.2 L29, 217.3 L30, 218.1 L31, 218.3 L30, 215.3 L29 | INV-7, E05-L04, E05-L05 and E06-L10 are proved on the `travel` module only, before `save` and `restore` exist. No Verify of `save`, `restore` or `setup` refuses a trust key, keeps an unnamed key out of the archive, or keeps the other keys of a settings file at restore ("each file has … the named keys" is true after the file was overwritten). A build that never calls `travel` passes every Story. Also, 217.2 asks for "an archive made by hand" but waits only on 213.2, so neither the lock (217.1) nor a reader (218.1) is there. | 217.3: add "a trust row gives `trust-key` and no archive; a key that the row does not name is not in the opened archive". 218.3: add "a hand-made archive holding a trust key gives `trust-key` with nothing written; other keys, comments and line ends stay; an unreadable file gives `file-unreadable` with nothing written". 215.3: "a trust `[[setting]]` row gives `trust-key`". Move 217.2's archive case to 218.3. |
| T2 | blocker | 218.3 L30; 216.1 L29 | Both claim INV-11. Neither Verify mentions a copy. 218.3 overwrites a person's key files; "after a copy" stands only in its Description. A restore with no copy passes, and the old key is gone. 216.1 rewrites start-up files with the same gap. 218.2's `--keep archive` ("after a copy", PRD) has it too. | Add to both: "the copy holds the bytes from before, only the person can read it, it is in no work tree, and the first copy is still there after four more writing runs". |
| T3 | blocker | 220.1 L25 | "`gate-release` exits 0" cannot happen. The test design's *Records* gate needs the three rehearsal records, committed by the operator. 220.4 creates them later (`after` 220.1), and its own Verify says the gate exits 1 with one missing. The builder can only fake a record or leave the gate out. | 220.1: "`gate-release` exits 1 and names only the three rehearsal records; the jobs run the other gates and are green". 220.4 then asks for exit 0, as it does now. |
| T4 | major | 218.1 L31, 218.2 L27 | Order. The only restore writer is 218.3, which comes after both. 218.2's Verify needs writes ("`--keep` … each choice's bytes"; three homes, "two saves and two restores"). 218.1's "after each refusal ten waiting changes are not made" and 218.2's "nothing written" are true of a build that cannot write at all, and 218.3 does not run them again. | 218.2 proves `decide` as a pure function and says so (shared page rule). Move the `--keep`, three-homes and ten-waiting-changes checks into 218.3's Verify. |
| T5 | major | 218.3 L30; also 215.3, 217.3 | INV-4 and INV-5 are on epic 218 and in none of its Stories. 218.3 has no marker value, no run without a terminal, and no record of written files (INV-8): a restore that leaves the opened tar in `/tmp` passes. The test design names 218.3 as closing R-01; the gate of 220.1 would find it only later. INV-4 rests on 213.4's scan, written when no writer exists, with no word on how it finds one; no later writer is run without a terminal. | 218.3: add the marker sandbox (every written file, also after a stop) and "without a terminal, and with a marker variable, exit 2, `needs-person`, nothing written". Add the last clause to 215.3 and 217.3. |
| T6 | major | 217.4 L29, 218.3 L30 | No Verify runs `restore` and then `save`, apart from 218.2's three homes, which stand before the writer (T4). The state must record the archive also when a restore writes nothing (all left, or `--keep here`); pyforge-machine-setup:AD-10 says state is not written "when nothing changed". A build that misses this answers `restore-first` for ever, which breaks the flow "Two computers changed". | 218.3: "after a restore, also one that wrote no file, `save` goes on; a kept file shows as `private-changed` and the next save holds it". |
| T7 | major | 217.3 L30, 217.4 L29 | E05-L02 (both old secrets open the new file; no file is written over) is claimed only by 217.1, where no `save` exists. A `save ARCHIVE` that makes new secrets each time passes. | 217.4: "after `save ARCHIVE` both old secrets open the new file and the old file is unchanged". |
| T8 | major | 215.3, 217.3, 218.3 | No Verify of any Story checks the question. E03-L02 (p0) and E06-L01 say "write on a yes"; the design has `save ARCHIVE` and `restore` show and ask. 213.1 checks the words of that ending, not that any command asks. A command that writes without asking passes. | In each: "shows the changes, asks; any answer but `yes` writes nothing and exits 130". |
| T9 | major | 215.3 L29 | "A second run writes nothing and exits 0 or 1 as `check` does" contradicts INV-10, pyforge-machine-setup:AD-13 (`--apply` gives 0 or 2) and the design's "Nothing to change." with 0. | "… and exits 0". |
| T10 | major | 215.1 L28, 215.3 L29 | E03-L05 and INV-9 (p0): an unreadable file is tried on the preview only, which writes nothing anyway. The trial that motivates the line is a write that stopped half-way. | 215.3: "one unreadable target among ten waiting changes: `--apply` gives `file-unreadable` and no file changes". |
| T11 | major | 215.2 L30, 215.3 L29 | Claimed and not verified: E03-L06 (administrator marked in the preview), E03-L07 (the list of what is left, equal to `check`), the order of E03-L08. 215.2 and 215.3 both build `setup --apply` (ask, look again, do) and neither waits on the other. | 215.3 `after` 215.2; add the three checks to 215.2 and 215.3. |
| T12 | major | 214.3 L29 | E02-L06 (open, done, not checkable): only `step-yours` is checked. A build that never runs a step's check passes; `step-open` is in no Story. | "a step whose check fails gives `step-open`; one that passes is counted as listed". |
| T13 | major | Epics 213 to 215 | PRD *Supported* has no Story: a Linux that is not Ubuntu runs `check` and installs only pixi's programs, the Linux subsystem of Windows counts as Ubuntu, other systems are refused (`system-unknown`, in no Story). The test design's INV-12 names 213.1, 216.2 and 216.3, whose Verify texts do not say it. A build on Debian would call `apt`. | 213.3: refusal of an unknown system. 215.2: "on a fixture of another Linux only pixi's programs are planned". |
| T14 | major | 213.3, 215.2, 216.1 to 216.4 | Their Verify needs `test-contract`, `test-shells` or a sandbox lane in CI on macOS and Windows. 212.1 creates jobs that run `test` only, and these Stories' surfaces lack the workflow file, so they cannot add the lanes. | Let 212.1 create the `test-contract`, `test-shells` and sandbox jobs, each with a count of one smoke test; or add the workflow and its three companion files to these surfaces. |
| T15 | major | ready-to-build lines 52-53 | The list of Stories that need `--hold-landing` is short. 213.3, 213.4, 214.1 to 214.3, 215.3, 217.1, 217.3, 218.3 and 219.1 also say "on each system". They would land without anyone reading the macOS and Windows jobs. | Say: every Story of Epics 212 to 220 is dispatched with `--hold-landing`. |
| T16 | major | 220.2 L25 | Its `after` is 211.8, 211.9, 213.2 and 217.2. The Verify runs `check` on the full lists (built by 214.1 to 214.3) and compares the package's start-up lines with the guide's (216.1 to 216.3). Picked when its `after` is done, `check` exits 2 as not built. | `after` adds 214.1, 214.2, 214.3, 216.2 and 216.3. |
| T17 | major | 212.1 L25 | The test design's guard (each test gets a fresh home; an open for writing outside it fails the run) is built by no Story. The builds run on the operator's computer, and the Stories of 215 and 216 write shell files and install programs. | 212.1: "a planted test that writes into the real home fails the run". |
| T18 | minor | 212.1 | The operator must allow the workflow in the actions policy (ready-to-build, *Acts owed*), but `hitl: false` and no `unknown`; its Verify cannot pass before. | Mark it, or do the act before dispatch and say so. |
| T19 | minor | 212.1 to 212.5 surfaces | 212.1 creates paths that must be added to `marshal-policy.toml`, which is not in its surface. 212.2 to 212.5 lack `scripts/pixi_version_registry.py`; a new `setup-pixi` step changes its counts. | Add both. |
| T20 | minor | 218.1 L31 | Content over the limit gives `archive-wrong`; pyforge-machine-setup:AD-7 and the design have `too-large`, and `archive-wrong`'s text names no size. | Use `too-large`. |
| T21 | minor | 218.3 L30, 212.4 L25 | Access list "the person and the system's administrators"; E06-L02 says "the person, the system and its administrators". A builder may drop the SYSTEM account. | Use the PRD's words. |
| T22 | minor | 220.1 L25 | "They read only files of the folder" against the test design: the lines gate reads the PRD when it runs in this checkout. No shown failure for the *Supply* gate or for a risk missing from `risks.toml`. | Say both. |
| T23 | minor | 220.4 L25 | The record need not say the result of the conflict, the recovery code, the way back, or the agent's session. A record without them passes. | Name one line of the record for each. |
| T24 | minor | 213.1; ready-to-build, "Before 213.1" | The operator's timed run of the guide must come before 213.1, which has `hitl: false` and no `unknown`. A dispatcher will not wait. | Put it in 213.1's `unknown`. |
| T25 | minor | 217.3, 217.4, 216.2, 216.3 | Not verified: `save --first` naming the files that are not here (E05-L01), the last lines of a save (E05-L08), `save` asking for `--new-lock` after `lock-damaged` (E06-L11), E04-L02 (p0) and E04-L06 on macOS and Windows. | One clause each. |
| T26 | minor | epic files 214, 218, 219 | The epics list invariants that no Story of theirs has (214: INV-14; 219: INV-4; 218: see T5). | Add them to a Story or take them off the epic. |

### Findings of my first pass that the new commits settle

- Windows `bash` and `git`, the exposed commands and the `python3` alias: `commands` with `name=program`, shared environment, `--expose`.
- A save losing files of other systems: the first table, and 217.4 checks each row.
- Save and restore disagreeing about a conflict, and `--keep` unchecked: `restore-first` in 217.4, `--keep` in 218.2 (its place: T4).
- A Windows terminal not opening without bash: 216.3 and pyforge-machine-setup:AD-9.
- An environment variable written outside `pixi` and `mise`: it is now a `[[step]]`.
- Guide's folder against product's folder: pyforge-machine-setup:AD-9 uses the guide's.
- 216.1 not waiting on the writer: it waits on 215.3.
- Offline read as signed out: the `reach` field. A check that lies: stated as a limit.
- Which code an agent may act on: the *Agent* column.
- Harness markers unnamed: pyforge-machine-setup:AD-12 names them.
- Manifest fields and a foreign repository's archive: 217.3 and 218.1.
- `profile` refused by the reader: `profiles` is a field.
- Version pins for `brew` and `cask`: `any` only.
- Trial records judged by age: they are judged by the versions they name.
- Empty `reviews/` folder and the Story counts: both mended by `cd7449972`.

### Checked and found right

- All 59 lines of E01 to E07 are in some Story's `covers`.
- Each Story file of 212 to 220 holds the Verify of its `tickets.toml` row; 32 Stories.
- No cycle in `after`. 217.3 waits on 213.4 and 214.2; 220.1 waits on 217.4, 218.3 and 219.1.
- 217.4 checks the first table row by row, and every way to `restore-first`. 218.2 names every cell of the second table and every way to have no last agreed version.
- Every code of the design's table is named in a Story or falls under "each code of the group", except `step-open` (T12) and `system-unknown` (T13). No Verify names a code that the table lacks.
- The test design's "Closed by" numbers point at Stories that exist, with 218 as three Stories.

### Not checked

- Nothing ran; the product does not exist, and no trial was repeated on macOS or Windows.
- The two review files and the documents' own quality (other reviewers' work).
- Epics 221 to 225 beyond their being outlines.
- GitHub's actions policy, and whether `mise`, `winget` and `pyrage` behave as the plan says.
