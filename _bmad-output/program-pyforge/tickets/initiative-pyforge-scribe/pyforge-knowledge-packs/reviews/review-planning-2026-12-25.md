# Review of the planning set

One fresh session read the planning documents and the changed Stories on 2026-12-25, against the tree as staged for this
round. It wrote none of them and changed nothing. The tree changed while it read, so it read the changed verify lines,
gates and open questions again. Its findings follow as it wrote them; what became of each comes first.

The operator's rulings 34 and 35 set the order: release Keep first, and a finding that touches only a later release
waits for that release's revisit.

## What became of each

| Finding | Release | Outcome |
|---|---|---|
| 1 (blocker) | Keep | Fixed: the gate reads files of the folder under `gates/`, judges the risks of the release alone, and takes R-13's evidence from Story 62.3's records |
| 2 | Keep | Fixed: before Story 60.1 the tests call the library; the `--help` clause moved to 60.1; 69.5 keeps its script |
| 3 | Keep | Fixed: 57.2 waits on 56.3 |
| 4 | Keep | Fixed for Keep's Stories. The 65.1 clause waits for release Prove's revisit |
| 5 | Keep | Fixed: 70.3 and 70.1 carry their questions; 70.1's verify holds the budget until the operator says no |
| 6 | Keep | Fixed: 70.2 names each reader, file, lookup and rule |
| 7, 8, 9, 11, 12 | Prove, Share | Deferred to that release's revisit |
| 10 | Keep | Fixed: the design system lists the seven names; `init` refuses another |
| 13 to 17 | Keep | Fixed |
| 18 | All | Fixed: the test design and the spine name the later rehearsals |
| 19, 20 | Prove | Deferred to release Prove's revisit |
| 21 | Keep | Fixed: the folder's `README.md` holds the workflow step |

"Fixed" rests on the next review's reading.

## Findings

Short paths used below:

- `K` = `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs`
- `T` = `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets`
- `PRD`, `spine`, `design`, `test design` = the four documents under `K`
- A Story is named by its number; its file is given in full the first time.

Each finding says which release it touches. Under ruling 35, one that touches only Show, Prove or Share can wait for
that release's revisit.

### Blockers

1. **Story 70.1's gate cannot exit 0 as written (Keep).**
   Where: `T/epic-pyforge-knowledge-packs-release-keep-passes-its-gates/tickets/story-release-keep-s-gates-run-on-the-folder.md:24`;
   `K/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md:58`, `:70-73`, `:228-231`.
   What is wrong: the gate fails "on an open risk of score 9 and on a risk of score 6 with neither its passing test nor
   the operator's unexpired waiver", with no limit to the release. R-14, R-15 and R-16 are score 6, and their tests
   belong to `E10` and `E11`, which do not exist at Keep. R-13 is score 6 and names no test, only a dated table and a
   watched session. R-01 is score 9, and the register has no column that says whether a risk is open. The gate also
   needs the numbered PRD lines, the invariants in scope, the register, the waivers and the signed records. The folder
   builds alone and its tests read no file of this repository (INV-1), and no Story puts the line list, the register or
   the waivers in that folder. Of the signed records, only those of Story 62.3 go there, as evidence files.
   Case: at Keep, `pixi run gate` meets R-14, R-15 and R-16 with no test and exits non-zero. 70.1 is `hitl: false` with
   no `Unknown:`, so nobody is asked for a waiver. 70.2 and 70.3 wait on it.
   Change: in 70.1, name the files in the product's folder that hold the line list, the register (with a release and a
   state for each risk), the waivers and the index of signed records. Apply the risk clause to the release's epics only.
   Say that the Story 62.3 records are R-13's evidence, or add an `Unknown:` that asks the operator for the waiver. Say
   the same in the test design.

### Should-fix

2. **Stories before 60.1 ask for exit codes and commands that do not exist yet (Keep).**
   Where (all line 24 of the Story file): 69.2
   (`T/epic-pyforge-knowledge-packs-prove-the-thin-path/tickets/story-one-model-of-a-finding-one-way-to-an-exit-code-in-text-and-i.md`),
   69.4 (`.../story-thin-path-key-readers-read-the-estate-s-five-sources-that-ar.md`), 69.5
   (`.../story-thin-path-the-join-gives-the-estate-s-answer-on-its-five-pin.md`); 57.2, 57.3, 57.4, 57.5 under
   `T/epic-pyforge-knowledge-packs-hold-every-pack-to-one-standard/tickets/`; 59.1
   (`T/epic-pyforge-knowledge-packs-say-where-the-repository-holds-each-version/tickets/story-a-pin-speaks-for-the-places-it-names.md`).
   What is wrong: they say "exit 1 with `<code>`" or "exit 2". `check` is first built in 60.1, which none of them
   reaches. pyforge-knowledge-packs:AD-8 (spine, line 506) computes the exit in `cli` alone. 69.5 asks for "each command and its
   output" where the product has no command for a join. 69.2 asks that `--help` hold as the design system says when
   there is no command to list.
   Case: the builder of 57.2 has a failing card and nothing to run. One builder adds a hidden command, another builds
   `check` early, a third asserts on a library call.
   Change: say that until 60.1 these Stories assert the returned items and the exit that the one exit function in `cli`
   gives for them. Let 69.5's result file hold the script it ran. Move the `--help` clause of 69.2 to 60.1.

3. **57.2 can start before 56.3, whose card reader it is said to use (Keep).**
   Where: `T/epic-pyforge-knowledge-packs-hold-every-pack-to-one-standard/tickets/story-a-card-is-refused-for-what-the-specification-refuses-and-for.md:9`;
   `T/epic-pyforge-knowledge-packs-install-and-prepare-a-repository/tickets/story-a-harness-s-link-folder-is-proposed-from-a-dated-table-and-a.md:20`.
   What is wrong: 56.3 says it writes a reader of the pack mark "which the card rules of Story 57.2 then use". 57.2 has
   `after: [1]`, whose closure is 57.1 and Epic 69. The ticket tool lists 57.2 as waiting on 57.1 only.
   Change: give 57.2 `after: [1, "56.3"]`.

4. **Verify clauses that a crash, or a program that does nothing, passes (Keep; the last one Prove).**
   All at line 24 of the Story file.
   - 69.2: "a run with both cannot-judge items and findings exits 2". A crash exits 2. Ask for both item lines and the
     last line.
   - 69.4: "a `!!python/object` tag in a fixture is not constructed". A crash passes. Name the result (the code and exit,
     or the text read).
   - 56.3: a link outside the root is "reported and not followed", a folder of the repository's own is "left and
     reported". No code and no exit. Name `link-broken` and exit 2.
   - 57.3: "a bracket that is no mark ... is not counted as one". Say that the fixture exits 0 with no `retired-mark`.
   - 58.2: "a forced failure after the folder leaves no folder". A crash before the folder is made also passes. Assert
     first that the folder was made.
   - 61.2: "a draft prints none". Say exit 0 and no line.
   - 60.4: "No code path writes a gap row". Not observable. Say that the config's bytes are equal before and after each
     command.
   - 70.1: the sandbox gate "fails on any attempt to reach the network or to start a process". A command that crashes
     before it tries passes. Add the words of 56.2: each command ends as it does outside.
   - 65.1: "two harnesses are never averaged". Name the output that shows it.

5. **Questions that block 70.1 and 70.3 are not on those Stories (Keep).**
   Where: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md:192-195`; 70.1
   line 24; 70.3 (`T/epic-pyforge-knowledge-packs-release-keep-passes-its-gates/tickets/story-release-keep-is-published.md:36`).
   What is wrong: the ticket says that the `E12` lines, the second maintainer and the five teams block 70.3, and that
   the time budget blocks 70.1. 70.3's `Unknown:` asks only about PyPI and the name. 70.1 has no `Unknown:` and no
   budget test, although the test design (lines 47-50) proposes one and the PRD (line 1049) says a missed budget holds
   Keep.
   Case: once PyPI is registered, a dispatch of 70.3 publishes with three questions unanswered.
   Change: add an `Unknown:` line for each to 70.3 and 70.1, and put the budget test in 70.1 or say there is none.

6. **70.2 does not say which source and rule each of its six packs uses (Keep).**
   Where: `T/epic-pyforge-knowledge-packs-release-keep-passes-its-gates/tickets/story-the-wheel-is-rehearsed-by-hand-on-a-copy-of-this-repository.md:24`.
   What is wrong: `lock`, `pixi-toml`, `skills-lock` and the other three are not reader names of the product. No
   document in the Story's `context` lists them; `K/research/t5-estate-prior-art.md:34-35` does. "`pin-moved` for each of
   the six" also depends on a choice the Story leaves open.
   Case: for `pixi-toml` the person takes `requires-pixi = ">=0.85.0"` (`pixi.toml:10`). Under `equal`, `check` answers
   `rule-not-for-kind`, exit 2. Under `floor` it prints `floor-passed`, and only if the record is set below 0.85.0; a
   record set wrong upward stays green. Of the two `pixi.toml` values that the estate's currency test reads, only
   `conda-smithy==2026.12.22` (`pixi.toml:1124`) gives `pin-moved`.
   Change: give a table in the Story, one row per kind: reader, file, lookup, rule and the wrong version. Add the
   research file to `context`.

7. **The Prove rehearsal can pass its watch step having read nothing, and does not say what its repository holds
   (Prove).**
   Where: 67.3
   (`T/epic-pyforge-knowledge-packs-say-on-which-harnesses-a-pack-was-seen/tickets/story-release-prove-is-rehearsed-by-hand-on-a-scratch-repository.md:24`).
   What is wrong: with no pack that has an `[[upstream]]` source, `watch` names no release, so "each release it names
   stands on the upstream's own release page" holds with nothing in it. `prove --grade` needs a config with
   `proofs-file` and the pack, with its questions, that the fixture run folder names (pyforge-knowledge-packs:AD-19). The Story
   states neither.
   Change: say that the scratch repository holds a config with `proofs-file`, the fixture run's pack, and a pack that is
   no draft with an upstream whose record is old. Require at least one list read and one `release-newer`.

8. **The Share rehearsal fails if the first repository's pack is a draft (Share).**
   Where: 68.4
   (`T/epic-pyforge-knowledge-packs-take-a-pack-from-another-repository/tickets/story-release-share-is-rehearsed-by-hand-between-two-scratch-repos.md:24`).
   What is wrong: `new` lays a draft, and no pin of a draft is judged (spine, line 465). The Story does not say the pack
   is finished. It also names neither the copy into the second repository nor `init` there.
   Case: the pack is as `new` left it; `adopt` succeeds; `check` exits 0 where the Story wants 1 with `pin-unmapped`.
   Change: say that the pack is no draft and has a held pin, that the person copies it under the second skills root and
   runs `init`, and that both locks hold the same version.

9. **Nothing says what `watch` does with no config (Prove).**
   Where: spine, lines 270-271 (pyforge-knowledge-packs:AD-4); 66.1
   (`T/epic-pyforge-knowledge-packs-name-each-upstream-release-no-pack-has-read/tickets/story-the-watch-reads-public-release-lists-on-a-person-s-ask.md:24`).
   What is wrong: pyforge-knowledge-packs:AD-4 lists the commands that need a config and those that need none; `watch` is in
   neither, and no refusal row covers it (`prove`, `pages` and `adopt` each have one that does).
   Case: `watch --ask x` in a folder with no config could print "0 upstream lists read" and exit 0.
   Change: add `watch` to the commands that exit 2 with `config-missing`, with a clause in 66.1.

10. **`init --harness NAME` has no list of names and no answer for an unknown one (Keep).**
    Where: `K/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md:81` and the refusal table at `:221-246`;
    56.3 line 24.
    What is wrong: the design system and the spine give only `claude-code` and `cursor` as values; no document lists the
    identifiers of the seven harnesses.
    The one refusal for an unlisted harness is `prove`'s.
    Case: `init --harness copilot-cli`. Two builders choose different names and different answers.
    Change: list the seven names in the design system and add the `init` refusal row.

11. **`prove` on a draft has no exit code and no sentence (Prove).**
    Where: 65.2
    (`T/epic-pyforge-knowledge-packs-show-that-a-pack-helps-or-not/tickets/story-prove-asks-each-question-in-both-copies-and-writes-a-row.md:24`);
    design, refusal table.
    What is wrong: "a draft has no proof" names no result, and a crash passes it.
    Change: add a refusal row (exit 2, sentence, no copy, no session) and name it in 65.2.

12. **67.1's claim test cannot be written (Prove).**
    Where: 67.1
    (`T/epic-pyforge-knowledge-packs-say-on-which-harnesses-a-pack-was-seen/tickets/story-the-harness-table-grows-levels-and-evidence.md:24`).
    What is wrong: "a test fails when a page of the product claims a level above the table's". No document names the
    pages, or what text counts as a claim.
    Change: name the files and one fixed form of a claim that the test reads.

### Notes

13. The test design (line 251) gives the code list's completeness test to `E02`; 69.2 (line 37) and 70.1 give it to
    Epic 70. Change the test design.
14. `K/prfaq-pyforge-knowledge-packs-2026-12-25/prfaq-pyforge-knowledge-packs.md:112-115` lists what a pack needs to stop being a draft
    and leaves out that the repository must hold at least one of its pins. A pack that meets the three listed rules gets
    `no-held-pin`. Add the fourth.
15. The same file, lines 312-318 and 357-358: "before the spine", and two open questions for "Architect, the spine".
    pyforge-knowledge-packs:AD-19 and pyforge-knowledge-packs:AD-6 answer both. Line 356 ("Not set") names no release; say it blocks
    none.
16. `K/naming-pyforge-knowledge-packs-2026-12-25/naming-pyforge-knowledge-packs.md:314` still asks whether the two products share a
    family rule; the prefix ruling settled it. Lines 354-355 say the PRD carries the import name to the architect;
    pyforge-knowledge-packs:AD-2 has fixed it.
17. PRD lines 1055-1056 still list the supported Python versions and systems, and the first release's readers, as
    decisions to take. The spine fixes both.
18. Rehearsals for Show, Prove and Share exist as Stories (64.4, 67.3, 68.4), but the test design (lines 89, 235) and the
    spine's gates (from line 850) ask for a rehearsal before Keep only.
19. The design system gives no layout for `page harnesses` (command table, line 67): no words for a level or for a row
    marked old. Its Pages section (from line 286) covers Show's pages only. Prove is missed.
20. The research has no digest of the public release lists that `watch` reads (answer shapes, limits, redirects), which
    pyforge-knowledge-packs:AD-20 and 66.1 rest on. Prove is missed.
21. PRD line 713 (`E05`, line 5) says "the product's pages" show how to run the check on a pull request. The spine ships
    no such page (pyforge-knowledge-packs:AD-12), and 60.6 says "the documented workflow step" without saying where. Name the
    file, for example the folder's `README.md`.

### Not read or not checked

- The saved reviews of the PRD, the spine, the design and test documents, and the naming study and press release: not
  read through; only searched in part. The two ticket and Dream reviews were read.
- Research digests t1, t2 and t3: headings and searches only.
- The PRD was read in full before the edits of about 21:52; after them only the changed and cited parts.
- The requirement lines of the epic files against every Story, and the epics' and initiative's memlogs.
- Nothing was built or tested. The one tool run was `_bmad/method/scripts/tickets.py next`, which only reads.
- No network: no claim about a harness, a registry, PyPI or an upstream was checked.
