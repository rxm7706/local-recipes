# Reviews of the architecture spine, versions 1.0.0 and 1.1.0

## The first review: what was reviewed, by whom, and what came of it

One fresh session read version 1.0.0 of the architecture spine on 2026-12-25, as committed at `29b768e1`. It had no
part in writing it, changed no file, ran no test and used no web tool. It parsed the files the spine says it read,
went through the PRD's invariants and the numbered lines of its first seven epics, and tried each decision on
concrete cases. Its findings follow as it wrote them: 13 blockers, 18 should-fix and 12 notes. Every line number is a
line of version 1.0.0 at that commit.

The author checked against the tree the findings that rest on a fact of the tree (B2, B13, N1), and each held.
Version 1.1.0 of the spine answers all of them, with PRD 1.4.2 beside it; the section after the findings says how. A
second session then checked those answers; its findings and their answers are the second half of this file.

`spine:N` = that file, line N. `prd:N` = prd-pyforge-knowledge-packs-2026-12-25.md (1.4.1). Scripts are beside this file.

## Blockers

**B1. The root rule breaks every config that is not at the repository root; it is also circular.** `spine:235-239`
- "The repository's root is the folder that holds the file found", and all paths are relative to it and may not leave it (pyforge-knowledge-packs:AD-15). With `.agents/pyforge-knowledge-packs.toml` the skills root becomes `.agents/.agents/skills`; with the estate's `--config docs/governance/…` (`spine:250`) `pixi.lock` is unreachable. Search step 3 needs the root before a file is found. `init` uses `.git` instead.
- True if: the root is defined independently of where the config sits, the same way for every command, with a rule for no `.git`.

**B2. False: pyforge-knowledge-packs:AD-7 does not keep the estate test's way of judging.** `spine:112-114,321,330,581`
- `test_upstream_snapshot_currency.py:66` takes `max(versions)` over the whole lock. The real lock holds `rattler-build` 0.81.0 and also 0.76.1 (env `grayskull`, `pixi.lock:4291`); the record says 0.81.0. The test is green. `equal` over all sightings is red (or `pin-ambiguous`); over named environments it stops being "highest". The thin path's Join trial fails as written.
- True if: a "highest of the sightings" rule exists, or the claim and the trial's expected answer are changed.

**B3. A name that no lock sighting matches can exit 0.** `spine:290-309,321-325,341`
- Only a key path that "matches nothing" is cannot-judge (`spine:308`). A misspelt or removed package in a lock or requirements file gives an empty list; "fails when a version … differs" then holds vacuously. Breaks INV-7 (never 0 for what was not read).
- True if: zero sightings for a held pin is stated as cannot-judge, with a code.

**B4. An error nobody caught exits 1, which means "judged and found something".** `spine:338-341,513-515`
- The exit is computed from findings only. A broken lock, non-UTF-8 file, permission error or KeyError in Python exits 1. No rule maps a failure to 2; none covers a missing config or skills root. INV-7 cannot be kept as written.
- True if: every unhandled error and every unreadable input is required to exit 2.

**B5. The `requirements` grammar silently drops exact pins.** `spine:302`
- "Only lines of the form `name==version`; any other line is skipped". T2 (`research/t2-version-files.md:22`): pip-compile and `uv pip compile` write `--hash`, `\` continuations, markers after `;`. `pyyaml==6.0.3 \` is not that form. With B3 the check goes green. prd:676 asks for "a requirements file of exact pins".
- True if: hashes, continuations, markers, comments and extras are parsed, and a skipped line that could name a pinned package is cannot-judge.

**B6. Key, pattern and requirements readers: held or declared, version extraction and range syntax are all undefined.** `spine:290-306,321-326`
- Two builders get opposite exits for `equal`/`floor` on a `json-key` or requirements sighting. The estate's `CFE_CONDA_SMITHY_SPEC = "conda-smithy==2026.12.22"` (`pixi.toml:1124`) and `requires-pixi = ">=0.85.0"` are strings that are not versions (`Version()` raises InvalidVersion on both). `floor` names no range grammar (PEP 440, conda MatchSpec, npm `^`, `||`, no lower bound).
- True if: each reader states its kind, how a version is taken from the value, and which range grammars `floor` reads.

**B7. One matching known gap silences every difference of that pin.** `spine:347-349`
- It matches when "a sighting … still holds the second"; then "that pin's finding" is a note. Pin over linux and win: linux at the accepted version, win drifts to a third one: exit 0. Against INV-12 ("stops matching when either moves") and INV-14.
- True if: a gap excuses only the sightings that hold its two versions.

**B8. The rule for a pin that names no place is in no decision, and places have no shape.** `spine:244-245,321,622`
- `spine:622` says E04 line 2 "follows from pyforge-knowledge-packs:AD-6". pyforge-knowledge-packs:AD-6 says only that a reader never picks; pyforge-knowledge-packs:AD-7 `equal` (fail on any difference) gives exit 1 where prd:668 requires exit 2. No key names or matching rule for "the places it speaks for".
- True if: the one-version / several-versions rule and the place keys are written down.

**B9. pyforge-knowledge-packs:AD-10 contradicts E03 line 3.** `spine:373-374`
- "never from a path of a source tree"; prd:649 "A repository may name a template folder of its own. *Check: a fixture with its own template.*" No setting for it either (`spine:240-243`).
- True if: the decision allows a repository's template folder and the config has the key.

**B10. "It never overwrites" forbids re-laying the skill and leaves `copy` mode with no repair.** `spine:361-367`
- prd:747: the check shall "name the command that lays it again"; that command must overwrite. In `copy` mode every pack edit turns the standard red (`spine:366`) and no command may refresh the copy.
- True if: re-laying the product's skill and refreshing copies are named, permitted writes.

**B11. No decision carries INV-16's ban on a `scripts/` folder.** `spine:258-283,426-432`
- prd:402 "A pack shall hold no `scripts/` folder" (check: three fixtures); the press release says the standard refuses it. The spine's only `scripts` hits are lines 183 and 467 ("transcripts"). `allowed-tools` is excluded only by "no other field".
- True if: pyforge-knowledge-packs:AD-5 states both refusals and their fixtures.

**B12. INV-17 is not carried, and pyforge-knowledge-packs:AD-15 contradicts it.** `spine:428-432`
- prd:407-408: relative Markdown links resolve inside the pack's folder; "A path written in prose or in code is not judged". The spine checks "every path that comes from … a card" against the repository root, exit 2. A link from one pack into the repository passes; a prose path may fail.
- True if: the rule is links only, bounded by the pack folder, judged as a finding.

**B13. The `pixi-lock` rule states a false fact and leaves out `pypi:` entries.** `spine:104-106,298`
- "from the archive's file name, `<name>-<version>-<build>.conda`": 31 of the 3,197 end in `.tar.bz2` (python parse; `pixi.lock:158`). The right split still works on all, unless a builder requires `.conda`. T2:26 says conda `name`/`version` "are explicit, else derived from the URL" and pypi entries have `name`, optional `version`; neither is reported. A PyPI dependency of an outside pixi project is not read (then B3).
- True if: both archive suffixes, explicit keys first, `pypi:` entries and the `conda_source` name form are specified.

## Should-fix

**S1. The join is defined nowhere.** `spine:581` cites "the join of pyforge-knowledge-packs:AD-8"; that decision has findings and exit codes only. E05 line 1 (prd:694: both ways; missing pack or snapshot; pin not held) rests on the module table. True if: a decision states the join.

**S2. Shared contracts are not fixed, and their owners run against the build order.** `spine:344-346,584-595`
- "a closed list … such as" nine names; no level per code (is `version-missing` cannot-judge, as prd:672 needs?). E02 needs findings owned by E05; E01/E03 write a config whose schema E04 owns; prd:527 says an epic needs nothing of a later one. No key names inside the config blocks. True if: codes, levels and keys are listed, owned by the first epic that uses them.

**S3. The config's part list omits keys that other decisions read.** `spine:240-246` vs `:431` (size bound), `:449-451` (manifests, list file). The bound has no default and no rule for a file over it (must be cannot-judge). True if: the part list is complete.

**S4. Ruling 21 is weakened.** Dream line 169 and prd:618: "the check prints the numbers in force". No decision, output rule or finding carries it. True if: the output contract includes the limits.

**S5. A known gap has no reason and no date.** `spine:347` "names a pack, a snapshot, a pin and two versions". prd:393 (INV-14) and scribe's AD-10 require `reason` and `since`; OKR-1's 30-day counter needs the date. True if: both are required fields.

**S6. The name rule lays names the specification refuses.** `spine:374-376`. `C++` gives `c--knowledge`; `@dagster-io/ui` gives `-dagster-io-ui-knowledge` (sim.py). No 64-character rule. True if: hyphens are collapsed and trimmed and length is bounded.

**S7. Links fail in ordinary layouts, and E01 line 5 (prd:592) has no decision.** `spine:361-367`
- `.claude/skills` itself a link to `.agents/skills`: after the pack folder is written the link path "exists". A failed link after `init` wrote the config cannot be re-run (`spine:363`). A Windows checkout without symlink support leaves a text file that nothing detects. True if: each case has a rule and a command that repairs.

**S8. The INV-9 test cannot show INV-9.** `spine:224-229`. The ban misses `os.popen`, `os.fork`, `os.posix_spawn`, `multiprocessing`, `webbrowser`, `ftplib`, `importlib`; it sees direct imports only (`packaging.tags`, 26.0 here, imports `subprocess`). prd's check is a sandbox with no network and no process creation; in-process patches are not, and cannot wrap the built-wheel lane. True if: the gate runs the installed commands in a real sandbox.

**S9. The tag filter admits more than the tag form, and nothing ties tag to version.** `spine:409-413`. Trailing `*` also starts on `…-2026.1.1-rc1` or `…1abc` (INV-6 "that tag form only"). The version is typed in `pyproject.toml`; a different tag still publishes it. True if: two exact patterns, and the workflow fails on a mismatch.

**S10. "Binds" and the capability map disagree** (binds.py). pyforge-knowledge-packs:AD-5 binds E05 to E13 (E05, E06, E07, "every later epic"); none of those rows lists it. pyforge-knowledge-packs:AD-8 binds E09, row omits it. pyforge-knowledge-packs:AD-9 binds E08, E10, E13, rows omit it. Row E07 lists pyforge-knowledge-packs:AD-11, which does not bind E07. True if: both sides agree.

**S11. Reported or open choices read as ruled.** `spine:188,405,643`. pyforge-knowledge-packs:AD-1 and pyforge-knowledge-packs:AD-14 are `[ADOPTED]` "under the prefixed name", which `spine:51` defines as settled by a ruling or the pattern; the pattern on `origin/main` (8af983ad) has no prefix rule. `spine:643` says "the operator has ruled it there" as fact. The pixi lock and the two dependencies are rules without *proposed* (`spine:193,214`), though `spine:644-645` asks the operator. True if: "reported" and *proposed* stand at the rule.

**S12. pyforge-knowledge-packs:AD-11 misquotes E07 line 1 and contradicts pyforge-knowledge-packs:AD-19.** `spine:380-390`. "No other part of the product names a harness (PRD E07, line 1)"; prd:743 speaks of the skill only; the proof has a Claude Code adapter (`spine:468`). True if: the sentence is limited to the skill.

**S13. pyforge-knowledge-packs:AD-16 drops the draft rule and clashes with pyforge-knowledge-packs:AD-17.** `spine:441-451`. No "skip a draft" (prd:764, INV-15). "No page holds … anything read from a version file", yet the tool list comes from manifest sightings. True if: drafts are skipped and INV-11's narrower wording is used.

**S14. The ask and the reach-out rules are too wide or too narrow.** `spine:225-226,464-468`. "each refuses unless the person's ask is given" covers `proof` whole, but prd:346 says grading needs no ask. `watch` "one connection" for many sources. Copying "tracked files" needs `git`, a second program. True if: the rule is per step.

**S15. pyforge-knowledge-packs:AD-19 omits two rules that make the proof valid.** `spine:464-470`. prd:804: the second copy holds no file of the pack. E10 line 8: a read outside the copy sets the question aside. Only "neither with the questions file" is said. True if: both are in the rule.

**S16. A watch with findings would exit 1.** `spine:341,513` (every command; 1 when any is a `finding`) vs prd:833: the watch "is a report and no check … warns and never fails". True if: the exit rule excepts it.

**S17. E01 line 6 and half of INV-18 are dropped.** `spine:281-282`. No decision gives `--version` (prd:594); a refused contract number must also name "the page that says how to move" (prd:413). True if: both are stated.

**S18. The thin path differs from the PRD and the difference table is silent.** `spine:573-582,618-625`. prd:525: one reader and the join, on fixtures. The spine wants three readers, key readers, join and three systems, and lets a failing reader leave the first release, which ruling 19 and E04 line 6 fix. True if: listed, with the operator named for any reader dropped.

## Notes

- N1. `spine:115-116,529-531`: "its environment" is one of 34 and unnamed; `local-recipes` holds PyYAML 6.0.3; the lock holds hatchling 1.33.0.
- N2. `spine:620` is stale: PRD 1.4.1 already says the spine keeps both in one file.
- N3. Open questions omit "known gap after first adoption?" (operator, before E05, prd:1031) and name clearing.
- N4. `spine:312`: is a conda entry a "Python package"? `pack.toml` `packages` has no ecosystem, so conda, PyPI and npm names collide in E09.
- N5. No rule for two `[[pack]]` blocks of one name, or an inline `pack = []` that makes an appended block invalid TOML.
- N6. `refresh` mode is held in the record and in the registry (`spine:243,275`); nothing compares them.
- N7. `yaml-key` on an unquoted `3.10` yields 3.1; pyforge-knowledge-packs:AD-5 guards records only.
- N8. E02 line 8 (400 characters) and line 3 (ten questions) are not in "the pack contract, version 1".
- N9. pyforge-knowledge-packs:AD-21 records no origin (E13 line 3); pyforge-knowledge-packs:AD-16 has no way to omit snapshots (E08 line 4).
- N10. `spine:392-394`: the public address of the refresh page, which ships inside messages, is not chosen.
- N11. pyforge-knowledge-packs:AD-18 omits E12 line 2 (90-day mark).
- N12. `spine:108`: the `uv.lock` has no path, so the fact and the Readers trial cannot be repeated from the document.

## Checked and found true

- `pixi.lock`: `version: 7`; 3,197 of 3,233 are `conda` with no `name`/`version` key; 36 `conda_source`; no `pypi`. All conda names split on two hyphens.
- `uv.lock` (kedro-dagster): version 1, the three named keys, 187 packages, only the project has no version. `package-lock.json`: 3, 453 names, 8 at several versions.
- All packages' backend is `hatchling`; python-build 1.6.1, pytest 9.2.0, pixi 0.85.0 in the lock, 0.87.0 installed. Ticket Constraints line and empty capability list match.
- All relative links and anchors resolve; every INV, E and pyforge-knowledge-packs:AD reference exists; all epics are in the map; no capability id, epic ticket or Story minted; no bare FR/NFR.
- Quoted strings match their sources, the two pre-1.4.1 quotes included (git show 3fa7c336). T3 points (reusable workflow, attestations) are reported faithfully.

## Not read or not run

- No web fact behind T1 to T4; of T1 only the validator lines. No test, pixi or uv command; no harness.
- First product's spine: first 60 lines, some headings, two decisions.

## What became of each finding of the first review

"The spine" is version 1.1.0. A decision is written `pyforge-knowledge-packs:AD-n`.

| Finding | Answer |
|---|---|
| B1 | Fixed. pyforge-knowledge-packs:AD-4 finds the repository's root first and by itself: `--root`, else the nearest folder with a `.git` entry, else the working directory. Every path is relative to it, wherever the config sits |
| B2 | Fixed. pyforge-knowledge-packs:AD-7 no longer claims to keep the estate test's way: it says that the test takes the highest version in the lock, that the product does not, and why. *Context* reports the package that stands at two versions, and the Join trial expects `pin-ambiguous` for it |
| B3 | Fixed. A pin that the repository holds and for which the reader returns no sighting cannot be judged (`pin-not-found`), in pyforge-knowledge-packs:AD-6 and pyforge-knowledge-packs:AD-8 |
| B4 | Fixed. pyforge-knowledge-packs:AD-8: `cli` turns every uncaught error into exit 2, exit 1 is reached only through a finding, and a missing config, a missing skills root and an unreadable file each have a code |
| B5 | Fixed. pyforge-knowledge-packs:AD-6 gives the `requirements` reader its rules: continuations, comments, `--hash`, markers, the lines it skips, and "cannot judge" when a lookup finds nothing in a file with skipped lines |
| B6 | Fixed. A sighting has a kind; a key or pattern reader takes it from the pin's `value`, `version` or `requirement`; the first release reads PEP 440 and PEP 508 only, and says "cannot judge" for a conda or an npm range |
| B7 | Fixed. A known gap matches one sighting and excuses that one alone (pyforge-knowledge-packs:AD-8) |
| B8 | Fixed. pyforge-knowledge-packs:AD-7 states the five place keys, how they match, and the rule for one version or several |
| B9 | Fixed. A `template` setting names a repository's own template folder (pyforge-knowledge-packs:AD-4, pyforge-knowledge-packs:AD-10) |
| B10 | Fixed. pyforge-knowledge-packs:AD-9 names the two things the product may write again: its own skill, with the `skill` command, and the entries of the link folders, with the `links` command |
| B11 | Fixed. pyforge-knowledge-packs:AD-5 lists what the standard refuses: `allowed-tools`, any field outside the specification, a `scripts` folder; with three fixtures |
| B12 | Fixed. The same list holds the relative link that leaves the pack, as a finding; prose is not judged. pyforge-knowledge-packs:AD-15 is limited to paths from the config and to pack folders |
| B13 | Fixed. The `pixi-lock` row covers both archive suffixes, explicit keys first, `pypi` entries and the `conda_source` name; *Context* gives the counts |
| S1 | Fixed. pyforge-knowledge-packs:AD-8 states the join in six steps |
| S2 | Fixed. The codes are listed with their levels; the config's keys are listed; each contract's owner is the first epic that needs it (*Contract index*) |
| S3 | Fixed. The table of keys holds the size bound, the template and the keys of later releases; a file over the bound cannot be judged |
| S4 | Fixed. Every run of `check` prints the limits in force (pyforge-knowledge-packs:AD-8, note `limits-in-force`) |
| S5 | Fixed. A known gap has seven fields, `reason` and `since` among them |
| S6 | Fixed. pyforge-knowledge-packs:AD-10: hyphens are collapsed and trimmed, and an empty or over-long name is refused |
| S7 | Fixed. pyforge-knowledge-packs:AD-9 covers a link folder that is itself a link, a failed link, a checkout without links, and the `links` command that repairs |
| S8 | Fixed. pyforge-knowledge-packs:AD-3 calls the import contract the cheap guard and adds a gate that runs the installed commands in a sandbox of the operating system |
| S9 | Fixed. Two exact tag patterns, and a first step that fails when the tag and the version differ (pyforge-knowledge-packs:AD-14) |
| S10 | Fixed. The capability map is made from the Binds lines, and a script compared the two |
| S11 | Fixed. The prefix is marked *reported* at the rule and in the open questions; the pixi lock and the two dependencies are marked *proposed* |
| S12 | Fixed. The sentence is limited to the product's skill, and names the proof's adapters as the other place |
| S13 | Fixed. pyforge-knowledge-packs:AD-16 skips a draft and uses INV-11's narrower words |
| S14 | Fixed. pyforge-knowledge-packs:AD-3 gives the ask to the steps that reach outside, and says that making the scratch copies starts `git` |
| S15 | Fixed. pyforge-knowledge-packs:AD-19 holds both rules |
| S16 | Fixed. The watch's items are notes or `cannot-judge`, so it exits 0 or 2 (pyforge-knowledge-packs:AD-20) |
| S17 | Fixed. `--version` is in pyforge-knowledge-packs:AD-2; a refused contract names the command that prints the page on how to move (pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-12) |
| S18 | Fixed. The table of differences names the wider thin path and why; a reader that fails its trial leaves only on the operator's word |
| N1 | Fixed. The environment is named, and the other versions in the lock are said |
| N2 | Fixed. The stale row is gone |
| N3 | Fixed. Both questions stand in *Open questions* |
| N4 | Fixed. Names are compared by reader, and a package in `pack.toml` has an ecosystem |
| N5 | Fixed. Two blocks of one name cannot be judged; `new` parses the new text whole before it writes |
| N6 | Fixed. How a snapshot is refreshed is in the record alone |
| N7 | Fixed. A float, a date or a table found by a key reader cannot be judged |
| N8 | Fixed. The cap of 400 characters and the ten questions are in the contract |
| N9 | Fixed. `adopt` records the origin; a setting leaves out the snapshot pages |
| N10 | Fixed. A message names the command that prints the page, not an address (pyforge-knowledge-packs:AD-12) |
| N11 | Fixed. The 90-day mark is in pyforge-knowledge-packs:AD-18 |
| N12 | Fixed. *Context* says where the `uv.lock` was; the Readers trial uses one that uv makes for a fixture |

## The second check: version 1.1.0

A second fresh session read version 1.1.0 as committed at `a5847864`, with the first review and the table above. It
was asked which answers do not hold and what the rewrite broke. Its findings follow as it wrote them: 7 of 43 answers
that did not hold, 6 new blockers, 14 new should-fix and 9 notes. Every line number is a line of version 1.1.0 at that
commit. Version 1.2.0 answers them, and the table after the findings says how. No third session has read version
1.2.0.

`spine:N` = arch-spine-pyforge-knowledge-packs-2026-12-25.md, `prd:N` = prd-pyforge-knowledge-packs-2026-12-25.md (1.4.2), line N.
Tags: [blocker], [should-fix], [minor]. Each defect is listed once.

### Answers that do not hold

- **B3** [blocker] A held pin whose places filter leaves no sighting still passes. The rule covers only a reader that returns none.
  - `spine:387` "for which the reader returns no sighting cannot be judged"; `spine:406` "Where a pin gives places, every sighting it speaks for is judged by itself". Zero sightings means nothing judged, exit 0 (INV-7). A misspelt environment does this. So does `platforms=["osx-arm64"]` on this lock, whose keys are `linux-64`, `osx-arm64-min`, `win-64`; so does any place on a reader that sets none (`uv-lock`, `toml-key`); and a marker string is "compared exactly" with no canonical form.
  - True if: a held pin that speaks for no sighting after the places cannot be judged.
- **B5** [should-fix] A skipped line that may name the pinned package is ignored when another line matches.
  - `spine:382` "A lookup that finds nothing in a file with such lines cannot be judged". `pyyaml==6.0.3` beside `-r more.txt` or an address line for another pyyaml is judged on the first line alone.
  - True if: a skipped line that could name a pinned package makes that pin cannot-judge, or the limit is stated.
- **B6** [blocker] The `requirements` reader gives no kind.
  - `spine:358-359` "A lock reader gives `held` sightings. A key or pattern reader gives what the pin's `value` says". `requirements` is neither, and `value` is "For a key or pattern reader" (`spine:289`). One builder calls `pyyaml==6.0.3` held (green under `equal`); one follows `prd:675` (manifest = declared) and exits 2.
  - True if: the reader states the kind for an exact line and for a range line.
- **B7** [blocker] "Matches one sighting" breaks the gap on a lock, and a gap cannot match a `floor` pin at all.
  - `spine:447-448` "A gap for a pin matches one sighting ... that sighting holds its `tree`". `pixi.lock` gives one sighting per environment and platform, many with the same version; one is excused, or all are, as the builder reads it. A gap has no place field. A declared sighting holds a specifier and no version (`spine:355-356`). Whether a gap applies before `pin-ambiguous` is also unsaid.
  - True if: a gap excuses every sighting that holds `tree`, and says what `tree` is for a declared sighting.
- **B10** [should-fix] In `copy` mode no command may refresh the link-folder copies of the product's own skill.
  - `spine:473-475` `skill` may write "the folder of its own skill"; `links` repairs entries "for every pack"; "No other file is ever overwritten". The skill is no pack (`spine:525-526`).
  - True if: one of the two commands is named for the skill's entries.
- **S2** [should-fix] A contract owner is later than a reader in an earlier release, and codes are owned after their first use.
  - `spine:738` "The proof row | E10 | E08": `E08` is Show, `E10` is Prove, and `prd:563` has `E08 --> E10`. `spine:569` makes proof rows an input of `pages`; `prd:764` ("from `E10` on") is not repeated. The codes are `E02`'s (`spine:437`), but `E04` lines 1 to 4 and the join are built first (`prd:657`, thin path).
  - True if: the row is owned by `E08` or `E08` reads none, and the code list belongs to the thin path.
- **N12** [minor] The `uv.lock` still has no path.
  - `spine:121` "A `uv.lock` outside this repository, on the operator's machine". The answer says Context says where it was. The fact cannot be repeated from the document (the Readers trial can).
  - True if: the path or project is named.

### New blockers

- `copy` mode breaks pyforge-knowledge-packs:AD-15 by construction. New in 1.1.0.
  - `spine:554` "An entry of a link folder must resolve into the skills root". `spine:476-477` in `copy` mode "the entry is a copy of the pack's folder", which resolves to itself. 1.0.0 bound only "A link in a link folder". A plain-file entry is also `link-broken` (exit 1) or unresolvable (exit 2).
  - True if: the sentence binds symbolic links only, and names the code for one that points elsewhere.
- The name test contradicts the name rule.
  - `spine:497` "`C++` and a name of 80 characters are refused"; by `spine:493-495` `C++` gives `c-knowledge`, neither empty nor over 64 (sim.py: `('c-knowledge', 'accepted')`).
  - True if: the test drops `C++`, or the rule says why it is refused.
- The `package-lock` name is wrong or ambiguous for scoped packages. New wording.
  - `spine:375` "The last name in an entry's path". By last segment, 14 names in `docs-site/package-lock.json` merge (`@astrojs/mdx`, `@mdx-js/mdx`, `@types/mdx`; `@astrojs/sitemap`, `sitemap`). The count at `spine:124` (453) uses the scoped names.
  - True if: the name is what follows the last `node_modules/`.
- An invalid or unreadable record has no cannot-judge path, and `--only` is not defined by the six steps.
  - `spine:442` `record-invalid` is level `finding`; steps at `spine:429-434` say nothing of a record that does not parse or has an unquoted version; `spine:460-461` `--only currency` "runs one". One builder exits 0 (`prd:359` forbids), one reports `pin-not-in-record`, one compares `3.1`. Which half owns `pack-not-in-registry`, `no-pin`, `too-many-packs`, `gap-closed`, `link-*`, `draft`, `skill-older` is unsaid.
  - True if: each code is assigned to a half, and a record the join cannot read is `cannot-judge`.
- A relative `--config` (or variable) path, and a named file that is absent, are not determined.
  - `spine:264` covers only "Every path in the config, and every path a command prints"; `spine:266-268` gives an order and no failure rule. From a sub-folder one builder resolves against the root, one against the working directory; an absent named file is exit 2 or a silent fall-back to the root's file.
  - True if: the base of each argument is stated, and a named file that is absent is exit 2.
- A pin block with no reader has two exits and no code.
  - `spine:616-617` "A pin block with no reader is a finding"; `spine:288` `reader` is "Required where `held`"; `spine:301-302` does not list a missing required key or a bad value as unreadable; `spine:442-444` has no code for it.
  - True if: one level and one code are named, and missing keys and bad values are placed.

### New should-fix

- Where `init` writes, and which of four places makes "a config exists", is unsaid; by the letter `page` and `--version` need a config.
  - `spine:268` "A command other than `init` that finds none cannot judge"; `spine:298`, `spine:470`; against `spine:230` and `spine:515`. True if: `init`'s target and the config-free commands are named.
- Keys across releases are undetermined.
  - `spine:302` "or a key this release does not know"; `spine:283-284`, `spine:293` list keys of later releases without saying Keep accepts them; `spine:273` never says when `schema` rises. True if: both are stated.
- INV-18 is not kept for the registry.
  - `prd:411` "Every pack and every registry shall name the version of the contract", refused with the page on how to move; the config has only `schema` (`spine:273`), and `spine:302` exits 2 with a line number and no page. True if: an unknown `schema` names the page.
- A key path cannot name a key or a value that holds a dot.
  - `spine:383-384` "a list of keys joined by dots"; `pixi.toml:2351` `"ruamel.yaml"`, `pixi.toml:2518` `"pdfminer.six"`; `[ref=v14.2.0]` splits too. True if: there is a quoting rule.
- `refresh` prints a field that `pack.toml` does not define.
  - `spine:518-519` "the upstream's page of changes where `pack.toml` names one" (`prd:723`); `spine:329-331` lists release list, pin, tag pattern, documents. True if: `[[upstream]]` has the field.
- Described situations with no code; codes are permanent.
  - No code fits: a specifier with no lower bound (`spine:410`), a `floor` side that does not parse (`spine:414`). `lines-skipped` and `pin-not-found` both fit `spine:382`. True if: each has one code.
- A block whose folder has no pack mark, and a card that cannot be parsed in an unlisted folder, fall through.
  - `spine:427-429` steps name only "a block with no folder, and a marked folder with no block"; INV-18 says an unmarked skill "is no pack to any command". The second case is skipped, exit 0. True if: both have a code.
- `links` may destroy a folder it did not make.
  - `spine:474-481` entries are the product's to write again; in `symlink` mode a real folder is `link-broken`. 1.0.0's `new` refused where "its link" existed; `spine:470` dropped that. `copy` again does not say overlay or replace. True if: a foreign folder is refused, never replaced.
- A failure after the first write cannot be finished by any command.
  - `spine:477` `new` writes folder, then block; `spine:470` `new` then refuses the folder. `spine:492` `init <tool>` writes the config, then may refuse the name; `init` then refuses the config. True if: all checks run before the first write.
- pyforge-knowledge-packs:AD-9 forbids what pyforge-knowledge-packs:AD-16 needs, and binds `E08`.
  - `spine:475` "No other file is ever overwritten"; `spine:568` `pages` writes the same files on each run. True if: the sentence is limited to Keep or lists pages and proof rows.
- A lone `==` cannot be judged by `floor`, though `floor` lists `==`; and `prd:675` is contradicted without a row.
  - `spine:360-361` "`==<version>`, gives a `held` sighting"; `spine:408-409` `floor` takes `==` bounds of a declared one. `prd:675` "A reader of a manifest shall call what it finds declared, not held". True if: one rule, and the difference listed.
- Two rows of the difference table are false against PRD 1.4.2.
  - `spine:765` "The PRD follows in its next version": `prd:527` already says "The spine widens the thin path to four trials". `spine:766` says the PRD "is silent on the registry": `prd:449` now states it. True if: rows removed or rewritten.
- The exit of `refresh` is open.
  - `spine:451` any `finding` gives 1; `spine:654-655` "For a command that judges nothing ... 1 is never used"; `spine:517-518` `refresh` prints moved pins. True if: `refresh` is named as one or the other.
- What date `new` writes is open (also in 1.0.0).
  - `spine:661` "No clock ... in anything a command writes, the proof's row excepted"; `spine:335` and `prd:639` need `captured`, a quoted date. True if: `captured` is excepted or a placeholder is named.

### Notes

- `spine:118` `<name>[<digits>]`: 35 of 36 `conda_source` brackets hold hex with letters.
- `spine:119` "most environments": 0.81.0 is in 9 of 34 (24 hold no rattler-build). `spine:671` hatchling 1.33.0 is in 17 of 34; 1.32.4 in `grayskull` is unsaid. True only of environments that hold the package.
- `spine:708-709`: the currency test reads three of the six kinds of source, so half cannot be compared with it (also in 1.0.0).
- `spine:514-516` with `spine:343-345`: `E02` must name the `page` command, which only `E05` and `E06` are bound to build; no epic delivers the move page.
- `spine:588` "90 days before the release"; `prd:857` "90 days ago". Not in the difference table.
- `spine:555-556` "on at most `max-read-bytes` of them" reads as truncation; `spine:390` says cannot-judge.
- Bare `init` makes no skills root, so `check` right after may exit 2 (`skills-root-missing`, `spine:443`).
- `spine:364` integers: YAML reads `010` as 8 and `1:30` as 90, the change the float rule guards against.
- `spine:494`: "comes out empty" is unreachable if tested after `-knowledge` is added (`+++`).

### Checked and found true

- The other 36 answers hold as claimed (B1, B2, B4, B8, B9, B11 to B13; S1, S3 to S18; N1 to N11).
- Pin walk. (i) `rattler-build`, no place: `pin-ambiguous`, exit 2. (ii) `cfe`: 0.81.0 on three platforms, green. (iii) `>=0.85.0` floor, record 0.87.0: declared, green. (iv) `conda-smithy==2026.12.22` equal: held, green against that record. (v) float 3.1: `value-not-text`, exit 2. (vi) commit, `equal`: exact string, determined. (vii) hash lines: name and version determined, kind open (B6). (viii) two paths, two versions: `pin-ambiguous` (name open for scoped, above). (ix) misspelt pin name: `pin-not-in-registry` and `pin-not-in-record`, exit 1; a misspelt environment is B3.
- Lock: 3,197 of 3,233 `conda` with no `name`/`version`; 3,166 `.conda`, 31 `.tar.bz2`, all split; 36 `conda_source`; no `pypi`; 0.76.1 only in `grayskull`.
- Currency test: the five pins are read as `spine:129-132` says. `pyforge-guild` linux-64: Python 3.14.10, PyYAML 6.0.5, packaging 26.4, python-build 1.6.1, pytest 9.2.0.
- `uv.lock`: version 1, 187 packages, one with no version. `package-lock.json`: 3, 453, 8.
- Capability map equals the "Binds" lines in all 13 rows (binds.py). Links and anchors resolve; all pyforge-knowledge-packs:AD, INV and E references exist; no capability id, prefix, epic ticket or Story minted; no bare FR or NFR.
- Quotes match their sources, the two older ones included (3fa7c336).
- The statement that no command of Keep starts a program fits every listed action; the sandbox gate is runnable on Linux.

### Not read or not run

- No web, pixi, uv or test command. pixi 0.87.0 on the workstation and pixi reading `pyproject.toml` were not checked.
- T1 to T5, the first product's spine and PRD lines 1 to 170 were not re-checked.

### What became of each finding of the second check

"The spine" is version 1.2.0.

| Finding | Answer |
|---|---|
| B3 | Fixed. A held pin that speaks for no sighting, after its places too, cannot be judged (pyforge-knowledge-packs:AD-6) |
| B5 | Fixed. The `requirements` reader reads one file and says so; a skipped line that holds the pin's name makes the pin cannot-judge |
| B6 | Fixed. A requirements file is a manifest: its sightings are `declared`. `equal` judges one exact clause, `floor` the lower bounds (pyforge-knowledge-packs:AD-6, pyforge-knowledge-packs:AD-7) |
| B7 | Fixed. A gap excuses every sighting that holds its `tree`, and the decision says what `tree` is for a declared sighting (pyforge-knowledge-packs:AD-8) |
| B10 | Fixed. The `skill` command writes its own entries again (pyforge-knowledge-packs:AD-9) |
| S2 | Fixed. The proof row belongs to `E10`, whose pages show it; the code list and the sighting begin with the thin path |
| N12 | Fixed. *Context* names the project whose `uv.lock` was read |
| `copy` mode and pyforge-knowledge-packs:AD-15 | Fixed. The rule binds symbolic links; a copied entry is judged by pyforge-knowledge-packs:AD-9 |
| The `C++` test | Fixed. The test names what is refused, and `C++` gives `c-knowledge` |
| Scoped package names | Fixed. The name follows the last `node_modules/` |
| Unreadable record; `--only` | Fixed. `record-invalid` cannot be judged; each code belongs to the standard, the join or both (pyforge-knowledge-packs:AD-8) |
| Relative `--config`; an absent file | Fixed. Arguments are read against the working directory; a named file that is absent cannot be judged |
| A pin block with no reader | Fixed. `pin-unmapped`, a finding; other missing keys and bad values are `config-invalid` |
| Where `init` writes; which commands need a config | Fixed in pyforge-knowledge-packs:AD-4 |
| Keys across releases | Fixed. Schema 1 is the whole table; a change to the keys raises the number |
| INV-18 for the registry | Fixed. An unknown `schema` is `contract-unknown` and names the page |
| A dot in a key path | Fixed. Such a key or value is quoted |
| The field `refresh` prints | Fixed. `[[upstream]]` has `changes` |
| Situations with no code | Fixed: `no-lower-bound`, `version-not-compared`, `lines-skipped` |
| A block or card with no mark | Fixed: `pack-not-marked`; a card that cannot be parsed and names the mark cannot be judged |
| `links` and a folder it did not make | Fixed. It never removes what it did not make |
| A failure after the first write | Fixed. Every refusal comes before the first write; `new` removes the folder it made |
| pyforge-knowledge-packs:AD-9 against pyforge-knowledge-packs:AD-16 | Fixed. The later releases' writes are listed |
| A lone `==` under `floor`; PRD `E04`, line 5 | Fixed by the rule of B6 |
| Two rows of the difference table | Fixed. Both are gone |
| The exit of `refresh` | Fixed: 0 or 2 |
| The date `new` writes | Fixed. It is the day of the run, named as an exception to the no-clock rule |
| Notes on counts and wording | Fixed: the `conda_source` form, the environment counts, the three kinds the estate's test reads, the `page` command and the move page in `E02`, the 90 days, the file over the bound, a repository with no pack and no skills root (`no-packs`), and the reading of YAML scalars as text |
