# Reviews of prd-pyforge-knowledge-packs-2026-12-25, versions 1.0.0 and 1.1.0

## The first review: what was reviewed, by whom, and what came of it

One fresh session read version 1.0.0 of the PRD and the five research digests on 2026-12-25, as committed at
`62118331`. It had no part in writing them, changed no file, ran no test and used no web tool. It was asked for false
statements of fact, quotes that differ from their source, requirements that nobody ruled, gaps against the brief, and
faults of internal consistency. Its findings follow as it wrote them: 8 blockers, 33 should-fix and 13 notes. Every
line number is a line of version 1.0.0 at that commit, not of the document as it stands now. Where the reviewer wrote a
capability or requirement id without its prefix, the prefix is added here, because the repository's citation check
asks for it; nothing else of the findings is changed.

The author checked against the tree the findings that rest on a fact of the tree (B1, B2, B4, B5, B8, S13, S15, S16,
S17 and N9), and each held. The others are contradictions inside the document and were read there. Version 1.1.0 of
the PRD, and the corrected digest `t5-estate-prior-art.md`, answer them; the last section of this file says how,
finding by finding. One finding is answered in part and carried to the operator (S10). A second session then checked
those answers; its findings and their answers are the second half of this file.

Path aliases (all relative to the worktree root):

- `PRD` = `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md`
- `R/` = `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/`
- `DREAM` = `docs/dreams/pyforge-knowledge-packs.md`
- `T/` = `_bmad-output/program-pyforge/tickets/`
- `SPINE` = `T/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md`
- `S50.1`, `S50.2` = the two story files under `T/initiative-pyforge-scribe/tickets/epic-a-knowledge-base-is-a-pack-every-harness-loads/tickets/`
- `S51.1` = the registry story under `T/initiative-pyforge-scribe/tickets/epic-one-check-keeps-every-knowledge-pack-current/tickets/`
- `S54.1`, `S55.1`, `S52.1` = the scaffold, proof and recall stories under `T/initiative-pyforge-scribe/tickets/`
- `S181.2` = `T/initiative-pyforge-steward/tickets/epic-the-estate-knows-the-pyforge-knowledge-packs/tickets/story-the-estate-refresh-names-the-check-and-the-live-probe-asks-f.md`
- `REFDEPS` = `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/referenced_deps.py`

The Blockers list holds only the four kinds the brief names. The contradictions that would stop a build are S1 to S8.

## Blockers

**B1. "Six of them have no record of the versions they were verified against" is false.**
- Where: `PRD:82-83`, cited as T5.
- Evidence: `.claude/docs/bmad-v7-knowledge-base.md:5` "Verified against: BMAD-METHOD `v7.2.0` (2026-12-04), the newest release on 2026-12-05."; `.claude/docs/kedro-viz-knowledge-base.md:17` "Verified with `kedro-viz` 12.6.0 beside `kedro` 1.9.0, ..."; `R/t5-estate-prior-art.md:21` says only "The other six have no frontmatter, so nothing a machine can read says what they were verified against."; `docs/dreams/pyforge-scribe.md:2141` "The other six carry no record a program can read".
- True if: it says "no record a program can read".

**B2. "Only Claude Code is installed on the operator's machine" is false.**
- Where: `PRD:441`.
- Evidence: `docs/how-to/configure-your-coding-agent.md:160-161` "| Cursor | installed (`cursor-agent`) |", "| Antigravity | installed (`agy`) |". Both binaries are in `~/.local/bin` today (agy dated 2026-12-08, cursor-agent 2026-12-05). The likely source, `R/t5-estate-prior-art.md:76`, says something else: "Only Claude Code has been seen loading the estate's instruction surfaces."
- True if: it says what T5 says, and the E10 risk and the question 10 recommendation (`PRD:841`) take Cursor and Antigravity into account.

**B3. "Five of the estate's six sources are in no lock at all" is false.**
- Where: `PRD:815`, cited as T2 and T5.
- Evidence: `R/t5-estate-prior-art.md:57` "`skills-lock.json` | JSON, `version: 2`, written by the Skills CLI" (a lock); `R/t5-estate-prior-art.md:62` "Only the first is a package lock."; `R/t2-version-files.md:123` "are not a package lock".
- True if: "are in no package lock".

**B4. "None retires, because each still covers a requirement line that stays" is false for marshal, and MARSHL-REQ-271 is left out.**
- Where: `PRD:765`, `PRD:776`.
- Evidence: `T/initiative-pyforge-marshal/initiative-pyforge-marshal.md:310` "MARSHL-REQ-271 (FR-271): `marshal seed` shall lay the knowledge-pack pattern: a registry and template pack it seeds, a check and runbook it keeps current ← MARSHL-CAP-315". The requirement has the words of the capability that the PRD says must change. The PRD never names it.
- True if: MARSHL-REQ-271 is listed as changing with MARSHL-CAP-315.

**B5. "What does not change. Scribe 50.2 ..." is false. 50.2 is proved by the meta-test that the PRD says will not be written.**
- Where: `PRD:793-794`, against the 50.1 row at `PRD:782`.
- Evidence: `S50.2:22` "each passing the pack standard."; `S50.2:58` "`skill-lock-check` exits 0; the pack-standard test passes on all five | the check, and scribe's `tests/meta`"; `S50.2:60` and `:62` also use "the pack-standard test".
- True if: 50.2 is listed as changing, with its proof moved to the product's check.

**B6. A sentence the Dream does not hold is printed under "From the Dream's non-goals", and another is reworded.**
- Where: `PRD:234-239`.
- Evidence: `DREAM:205-208` has no "No command of the product writes a pack's content with a model." (`PRD:237`). The Dream says "stay where the estate keeps them"; `PRD:239` says "stay where the team keeps them."
- True if: the added sentence moves under "Added by this document (proposed)" and the changed word is marked.

**B7. "INV-16: a pack can run nothing" is not supported, and the PRD's own digest points the other way.**
- Where: `PRD:863`; the invariant is at `PRD:330-331`.
- Evidence: INV-16 bans only a `scripts/` folder and a tool request. `R/t4-harness-loading.md:38` lists `hooks` and `shell` among Claude Code card fields. That `hooks` runs commands, and that a card body can carry inline commands, is my knowledge of Claude Code and was not checked here (no web).
- True if: the standard refuses `hooks`, `shell` and inline command syntax, or the risk row claims less.

**B8. T5 states a false fact about the tree: "pandas was 2.3.3 in most and 3.0.6 in the atlas environments".**
- Where: `R/t5-estate-prior-art.md:55`.
- Evidence: parse of `pixi.lock` at HEAD: conda pandas 2.3.3 is in 2 environments (`platform-dev`, `python-agent-platform`), 3.0.6 in 5 (`dbgpt-sidecar`, `pyforge-atlas`, `pyforge-container`, `pyforge-foundry-full`, `pyforge-foundry-full-stack`), 3.1.2 in `local-recipes`.
- True if: the counts are restated. The PRD does not repeat this one.

## Should-fix

### High: contradictions that stop a build

**S1. OKR-4 cannot happen: a draft has no pin judged, so it can never exit 1.**
- Where: `PRD:167` "a check that exits 0 on a draft pack and 1 after a version in a fixture moves"; E01's "Done when" (`PRD:486-487`) rests on it.
- Evidence: `PRD:328-329` (INV-15) "shall have none of its pins judged"; `SPINE:141` "A draft pack is listed, and no pin of it is judged." The counter-metric at `PRD:197` also forbids any step beyond install, `init`, `new`, `check`, while a judged pin needs a record, a registry pin and the draft mark removed.
- True if: the timed path fills and un-drafts the pack and counts those steps, or OKR-4 ends at exit 0.

**S2. INV-12 forbids versions in the registry, and the contract keeps known-gap rows that hold two.**
- Where: `PRD:319-323` against `PRD:366` "`[[known-gap]]` rows | Unchanged".
- Evidence: `SPINE:140` "`[[known-gap]]` has `pack`, `snapshot`, `pin` or `statement`, `recorded`, `tree`, `reason` and `since`."
- True if: INV-12 excepts gap rows, or the gap row changes and the contract says why.

**S3. INV-10 forbids writes that `init` and the proof must make.**
- Where: `PRD:311-313` against `PRD:491` ("`init` shall write the registry and the settings"), `PRD:673` ("writes one row"), `PRD:680` ("scratch copies outside the repository").
- Evidence: INV-10 names only the skills root, link folders, pages folder and registry. The proof also writes answers outside the tree (`PRD:687-689`; `SPINE:149`), which INV-1 (`PRD:282-283`, "read nothing outside the repository ... and its own installed files") does not allow it to read back.
- True if: INV-10 and INV-1 name the settings, the proof rows, the results file and the scratch copies.

**S4. INV-11 cannot hold: the catalog depends on more than the registry and packs.**
- Where: `PRD:314-315` "the same bytes from the same registry and packs".
- Evidence: `PRD:643-644` (catalog shows "current, behind" and "its last proof"); `PRD:656` (every direct dependency of the manifest). E08's "Done when" (`PRD:638`) reds only "after the registry or a pack changes"; a lock refresh alone would also change the pages.
- True if: every input is named and `--check` is stated to red on a lock move, or state leaves the pages.

**S5. INV-17 refuses the card the contract requires, and the estate's own packs.**
- Where: `PRD:332-333` "A pack's folder shall name no path outside itself."
- Evidence: `PRD:341` the card says "where each version is read"; `S50.1:23` requires the same; `S50.1:25` keeps snapshot bodies unchanged, and those name repository paths (`.claude/docs/kedro-knowledge-base.md:35` "`src/shared/packages/pyforge-atlas/`").
- True if: INV-17 is limited to file links the pack needs in order to work.

**S6. The proof can read its own answer key, so OKR-7 and "Proved" measure nothing.**
- Where: `PRD:680-682` removes the pack only from the second copy; `PRD:99` claims the result shows "the pack carries the answers".
- Evidence: `SPINE:137` "`references/questions.md` holds the pack's questions."; `SPINE:149` "on a scratch copy that holds the pack". That file holds `Answer:` and `Expect:`.
- True if: the with-pack copy also lacks the questions file. AD-10 has the same hole.

**S7. The epic order contradicts itself, and several "Done when" lines need later epics.**
- Where and evidence: `PRD:437` "Take up `E04` and `E05` first ... before the rest of Keep", while `PRD:576` says E05 needs E02 and `PRD:550` says E04 needs E01. `PRD:486-487` E01 is done only with `new` and `check` (E03, E05) and readers (E04). `PRD:509-510` E02 is done only with "the scaffold's own output" (E03, which needs E02). `PRD:552` E04 is done only when "the check" (E05, which needs E04) answers. `PRD:496` E01 line 4 reads `E12`'s table (release Prove). `PRD:841` has Keep reach "seen", a level that E12 defines.
- True if: the "Needs" lines, the diagram and the "Done when" lines agree.

**S8. Nothing says how a pack is told apart from any other skill.**
- Where: `PRD:584-585` requires a finding for a pack the registry lacks; `PRD:358` drops both AD-10 markers (suffix and estate group).
- Evidence: `SPINE:137` identifies a pack by "ends in `-knowledge`" and the `knowledge` group; the estate's skills root holds 118 skills (`R/t5-estate-prior-art.md:70`).
- True if: the contract names the marker (for example the contract-version key in `metadata`).

### Rulings, Dream and pattern weakened or left out

**S9. The Dream's one command is not delivered.**
- Where: `PRD:491-492` "`init` shall write the registry and the settings and nothing else".
- Evidence: `DREAM:35-36` "One command later the repository holds a place for knowledge, a first pack in draft, and a check."; `DREAM:181` "runs one command, and has the same parts." Also `DREAM:160` "The checks say what is still missing until it is filled." is in the Dana journey (`PRD:400`) and in no numbered line.
- True if: E01 delivers it, or the difference is carried to the operator.

**S10. INV-14 weakens "the list of them only shrinks", and overstates what the check can do.**
- Where: `PRD:325-327`.
- Evidence: `DREAM:164-165` "the list of them / only shrinks."; `SPINE:140` "A gap that names a `statement` is listed and never judged against the tree." "Tools remove gaps" is also false: no command removes one.
- True if: it speaks of pin gaps only and says plainly whether people may lengthen the list.

**S11. "Answered in the Dream" drops the condition on open question 14.**
- Where: `PRD:822-823`.
- Evidence: `DREAM:232-233` "Answered for now by ruling 11 ... Due again before the root of record moves."; `docs/dreams/pyforge-steward.md:13439` "The question is due again before the cutover flips."
- True if: it is in the decision table with "before the cutover".

**S12. Carried questions have no options, and the PRD says they do.**
- Where: `PRD:827` "The options and their costs are in the next table"; rows `PRD:840-845`.
- Evidence: each row holds one recommendation and its cost. The brief asked for a question with options (4, 10, 12, 16, 17).
- True if: each row lists the choices.

### "What the first plan becomes"

**S13. The seed's verified-only class cannot see the product on the recommended channel.**
- Where: `PRD:776`, `PRD:791`; channel `PRD:840`; tool install `PRD:494-495`.
- Evidence: `REFDEPS:25-29` "every other referenced id -- treat ``id`` as the conda package name and read .pixi/envs/*/conda-meta/...". A PyPI or tool install reports "not installed" for ever.
- True if: the entry names a new probe, or conda-forge is a condition of 143.1.

**S14. 50.1 rewritten needs the registry and pins that 51.1 delivers two entries later.**
- Where: `PRD:782` "laid and checked with the installed product"; `PRD:783`.
- Evidence: 51.1 is `after: ['50.2']`, and 50.2 after 50.1. `PRD:584-585` makes a record pin with no registry pin a finding, so 50.1's gate reds without the registry.
- True if: the order changes, or 50.1 writes its rows and 51.1 shrinks.

**S15. Two estate outcomes are no longer met as written.**
- Where: `PRD:772-773`.
- Evidence: SCRIBE-CAP-49 and 54.1: `S54.1:24` requires the pack's "name in the estate list's knowledge group"; the product's scaffold adds only row and links (`PRD:372`), and the script "is not written", so `skill-lock-check` reds after the one command. SCRIBE-CAP-47 and SCRIBE-REQ-31 say "one runbook"; the PRD makes two pages, and INV-8's message names the product's page while `S51.1:30` and `:71` require the estate runbook's path.
- True if: the PRD says who writes the group name, and which single page the message names (or SCRIBE-REQ-31 changes).

**S16. The statement about steward 181.2 does not match the entry.**
- Where: `PRD:795-796` "untouched ... except that the lane of steward 181.2 calls the installed check."
- Evidence: `S181.2:22` requires the how-to to name `knowledge-currency-check`; `S181.2:29` "lanes" is the trigger-map test; `S181.2:37` rests on "The job that runs scribe's meta tests", which no longer holds the pack standard. No clause has a lane that calls a check. The PRD does not say whether the task name survives.
- True if: the task name, the detector wrapper and STEWRD-CAP-216's lane clause are stated.

### Pack contract and requirements

**S17. Changes to AD-10 that the contract table does not state or justify.**
- Where and evidence: `PRD:559-560` an open pin "is judged against every one" (`SPINE:140` "a lock pin speaks only for the pairs it names"); `PRD:682-683` allows a harness with unrestricted tools (`SPINE:149` "a session has the tools that read and search files and no other"; `S55.1:30`); `PRD:521` applies 300 lines to "a pack's only snapshot" (`SPINE:146` "A snapshot under 300 lines joins a family pack."); `PRD:524` drops the addendum half of the marks rule (`SPINE:143`); `PRD:360` drops the `compatibility` rule (`SPINE:137`). The new `draft: "true"` also breaks the unheld `S52.1:36` "`draft: true`", which `PRD:794` leaves as is.
- True if: each has a row with its reason.

**S18. A pack that verifies nothing passes for ever.**
- Where: E02 lines `PRD:515-525`; "Current" at `PRD:97`.
- Evidence: no line asks a non-draft pack for one pin. An empty `verified-against` with no registry pin joins cleanly and exits 0. No counter-metric counts removed pins (`PRD:196` counts loosened rules only).
- True if: a non-draft pack needs at least one pin.

**S19. Three numbered lines cannot be checked.**
- Where and evidence: `PRD:524` "a fixture with a ninth" mark: the PRD never defines a mark, and under `SPINE:143` an unlisted bracket "is no mark". `PRD:543-544` a command cannot know whether a string "holds no name of a tool or family". `PRD:521-522` "shall report" gives no exit code under INV-7, and the scaffold's one short snapshot would trigger it.
- True if: each has a decidable rule.

**S20. A pack loses parts of its contract when it moves.**
- Where: `PRD:353-354`, `PRD:736-748`.
- Evidence: `SPINE:140` keeps `[[pack.upstream]]` and, at `SPINE:148`, `packages`/`tools` in the registry, so E13's `adopt` gets none of them. "records that the pin does not apply here" (`PRD:744-745`) has no field, and the join rule makes it a finding. A digest (`PRD:746-747`) mismatches after every refresh, and no command accepts it.
- True if: those rows travel or are asked for, and both records have a home.

**S21. OKR-3 cannot fail.**
- Where: `PRD:160`.
- Evidence: a red can be cleared by changing the pack or writing a gap, and both count as "right". It therefore does not "measure the need" for a third rule (`PRD:587`).
- True if: a record-only move with no content change counts apart.

**S22. OKR-2's "Passable" equals today's value.**
- Where: `PRD:159` "Today 1 ... Passable 1".
- Evidence: doing nothing passes.
- True if: Passable is 0.

**S23. The counter-metric relies on a cap that nothing holds.**
- Where: `PRD:201` "the standard sets the cap".
- Evidence: no invariant and no E02 line sets a character cap. It also sits beside OKR-5 (version files), which it does not measure.
- True if: a line sets the cap and the row names the right OKR.

### Research reported more strongly than it reads

**S24. TanStack Intent and `skills-check` claims are firmer than T1.**
- Where: `PRD:107-108`, `PRD:259`.
- Evidence: `R/t1-field.md:64` "the conclusion is my reading"; `:100` "The docs do not settle it."; `:102` "which exit code `check` itself returns for a stale skill was not confirmed." (line 68 reports exit 1 for "findings at or above threshold"); `:67` "The README does not say it reads a lockfile."
- True if: the confidence is carried.

**S25. "Every version check found was for npm" drops the word that made it true.**
- Where: `PRD:111-112`.
- Evidence: `R/t1-field.md:53` "Every version-staleness check found uses npm package versions."; `:91` agentdrift "compares Node, Python or Go versions".
- True if: "version-staleness check".

**S26. "A hook served from this repository is not possible" is wrong by T3.**
- Where: `PRD:592-593`.
- Evidence: `R/t3-publishing-channels.md:114` "A pre-commit hook needs a manifest at the repository root, a mirror, or a local hook."
- True if: it says a root manifest would be needed and is not wanted.

**S27. A sentence is attributed to T5 that T5 does not hold.**
- Where: `PRD:609-610` "the record moves last ... never alone. The estate's one currency test says the same today (T5)."
- Evidence: `R/t5-estate-prior-art.md:19-20` says the message names "the pin, both versions and the next step", no more. The words are in the test itself: `.agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py:38` "Do not move the record alone."
- True if: it cites the test.

### Unruled text not marked, and other consistency

**S28. Unruled requirements are not marked proposed.**
- Where: `PRD:518` "at least ten questions"; `PRD:360` "At most 150 lines"; new numbered lines with no source, for example `PRD:493`, `PRD:559-560`, `PRD:690` (E10 line 7), `PRD:744-745`.
- Evidence: `S50.1:73` "Assumption: ... Both numbers are the lead's." `PRD:75` defines only marked statements as unruled, and `PRD:882` assumes only marked lines.
- True if: they are marked, or `PRD:75` says every numbered line is proposed.

**S29. Two rules are hung on rulings that did not make them.**
- Where: `PRD:743` "The command shall download nothing (ruling 5; [Never](#never))."; the "Serve knowledge at run time" row of Alternatives, "Ruled (4)".
- Evidence: `DREAM:116-118`, rulings 4 and 5, choose a form of pack ("Agent Skills (Recommended)") and a route for the first plan ("Skills CLI plus marshal seed (Recommended)"). Neither forbids a run-time service or a download.
- True if: both are marked as the author's.

**S30. "Release Keep is the first because it is what the estate's held entries wait for" is true of six of ten.**
- Where: `PRD:222`.
- Evidence: the table below it puts 52.2 and 52.3 in Show, 55.1 and doctor 90.1 in Prove.
- True if: "most of".

**S31. "Proved" has two meanings.**
- Where: `PRD:99` (more answers with the pack than without) and `PRD:718` "**Proved:** a proof row exists."
- Evidence: a pack with no gain is "Proved" by the second and not by the first.
- True if: one definition.

**S32. Imre's journey goes red for a package it never pinned, on a pack still marked draft.**
- Where: `PRD:392-395`.
- Evidence: the registry names "`pixi.lock` holds `kedro`"; the refresh "moves `kedro-datasets`". The journey never removes the draft mark, so under INV-15 nothing is judged.
- True if: it pins `kedro-datasets` and removes the mark.

**S33. Outside figures rest on a record that is not in the repository.**
- Where: `PRD:80`, `PRD:132`, `PRD:747-748` ("the planning session's record, section 2").
- Evidence: it is not in `sources` and not tracked. `docs/dreams/pyforge-scribe.md:2151` holds "48 of 118" and does not say "six-week".
- True if: a tracked source is cited.

## Notes

**N1.** INV-1 is said to restate the pattern but rewords it. `PRD:282-283` against `docs/dreams/pyforge-steward.md:13431` "reads nothing outside itself".

**N2.** Three pattern lines are not carried, though none is contradicted: own manifest, lock, tests and licence (`pyforge-steward.md:13431`), `flag-exempt: standalone-product` (`:13446`), ledger mode paragraph (`:13447`). The second matters to whoever slices.

**N3.** INV-8 is listed as a restatement (`PRD:277`) but adds snapshot, pin and "where it holds it" to `DREAM:44-45`.

**N4.** `PRD:877-878` says INV-4 and INV-15 to INV-18 are drawn from the Dream and AD-10. Neither bans a `scripts/` folder or usage data as written.

**N5.** "The seven harnesses" (`PRD:176`, E07 line 1) are never listed in the PRD.

**N6.** `PRD:840` "cannot register two new projects": `R/t3-publishing-channels.md:19` speaks of pending publishers, and `:108` offers "create projects one at a time".

**N7.** `PRD:813` "three tools do it (T1)": I found no such count in T1.

**N8.** "Nobody was found" (`PRD:104-112`) omits T1's one unchecked counter-example, `R/t1-field.md:97` (context-drift).

**N9.** A "general reader that follows a key" (`PRD:364`) has no stated way to pick one row of an array, such as `[[source]]` in the module set or `[[package]]` in `Cargo.lock`. The plugin commit, whose file T5 did not open, is at `.claude/settings.json:52`.

**N10.** `PRD:374` gives hand-captured transcripts as a change; `SPINE:149` and `S55.1:31` already have it.

**N11.** E09 line 1 (`PRD:661-662`): the estate's library catalog is a Markdown page parsed by estate code. The list file's format and who writes it are unstated, and 52.3's grouping "by section" is lost.

**N12.** `PRD:519-520` "never by a higher limit" sits beside `PRD:844` "A repository may set its own". The line names question 17, but the two pull apart.

**N13.** INV-3's check (`PRD:289-290`) says `prove` without the ask exits 2; E10 line 5 and AD-10 let grading run with no session. Say whether grading needs the ask.

## Checked and found true

- Every double-quoted operator ruling and Dream string in the PRD matches its source character for character; the repository quotes in T1, T3 and T5 that I could match do too.
- All 40 relative links and anchors in the PRD resolve, the contents list included.
- Each epic's "Moves" agrees with the OKR tables' "Epics" column and with the Capabilities Matrix; each "Needs" line matches the diagram's arrows (the fault is in S7, not in the drawing).
- No capability id, id prefix, epic ticket or Story is minted; no bare `FR-n` or `NFR-n`; no `pyforge-knowledge-packs:AD-n`.
- All ten held entries are in the table and match the `tickets.toml` questions; all five capabilities have a row; all eight open questions are answered or carried.
- Counts: 7 knowledge bases, 9,233 lines; 118 skill folders (117 in `.devin/`); `AGENTS.md` 16,251 bytes; `pixi.lock` version 7, 34 environments, 3 platforms, 78,672 lines; currency test 167 lines, five pins; seed manifest 31 entries, 8 referenced; no PyPI publish step in any workflow.
- No ruling among the sixteen is directly reversed.

## Not read or not run

- No web fact in T1 to T4 was checked.
- The planning session's record is not in the repository. I searched `~/.cache/pyforge-recon/kb-reach-2026-12-25/` for its figures only.
- The pyforge-pipeline-workbench PRD: first 135 lines and headings only. Scribe's spine: AD-10 only.
- Stories 181.1, mason 53.1, scribe 53.1 to 53.3, the two bug entries and the spike were not opened.
- No test, detector, `pixi` or `uv` command was run.
- Departure from the working rules: several read-only Python checks (lock parse, TOML entry dump, manifest count) ran inline by heredoc instead of from a saved script. I also listed `~/.local/bin` and ran `command -v` to check which harnesses are installed, and used `git diff` to read.

## What became of each finding of the first review

"PRD" is version 1.1.0. A section is named by its heading, an epic line as `E02`, line 4.

| Finding | Answer |
|---|---|
| B1 | Fixed. *Problem and users* now says that the other six carry no record a program can read |
| B2 | Fixed. The PRD says which three harnesses had a binary on 2026-12-19, from the how-to's table, in *OKRs* and question 10, and since version 1.2.0 in *Epic map*. T5 is corrected the same way |
| B3 | Fixed: "in no package lock", in the contract's table and in *Alternatives considered* |
| B4 | Fixed. *What the first plan becomes* names each capability with its requirement line, MARSHL-REQ-271 among them, and its rule no longer says that every line stays |
| B5 | Fixed. Scribe 50.2 stands under *Entries that are not held and that this touches*, with its proof moved to the product's check |
| B6 | Fixed. *Never* gives the Dream's four non-goals in the Dream's words, and the two sentences of the author's stand under *Added by this document* |
| B7 | Fixed. INV-16 refuses every card field that the specification does not define, and `allowed-tools`, and says what it cannot promise. The risk row claims no more |
| B8 | Fixed in T5: the three versions of `pandas` and the count of environments at each, from a parse of the lock |
| S1 | Fixed. OKR-4 ends at a check that exits 0 and names the first pack as a draft. The check both ways is OKR-5's |
| S2 | Fixed. INV-12 names the known-gap row as the one exception and says why |
| S3 | Fixed. INV-10 names the settings file, the file of proof rows and what the proof writes outside the repository. INV-1 is the pattern's rule on the product's folder, not a rule on what a command reads |
| S4 | Fixed. INV-11 names every input, and a page no longer says whether a pack is behind (`E08`, line 2) |
| S5 | Fixed. INV-17 binds links and file references that a reader must follow; prose may name any path. The card names its pins and leaves where they are held to the registry |
| S6 | Fixed. Neither scratch copy of the proof holds the questions file (`E10`, line 2), and the contract's table gives the reason |
| S7 | Fixed. The thin path is named as such; each epic's "Done when" needs nothing of a later epic; `E01` ships its own table of documented folders, which `E12` grows |
| S8 | Fixed. A key in the card's `metadata` marks a pack (INV-18; the contract's table) |
| S9 | Fixed. `init` with a tool's name lays the first draft (`E01`; `E03`, line 4), and the standard lists what a draft lacks (`E02`, line 9) |
| S10 | In part. INV-14 speaks of gaps for a pin, keeps AD-10's rule for a statement, and no longer says that tools remove gaps. Whether a person may add a gap after the first adoption is carried to the operator in *Decisions someone must take* |
| S11 | Fixed. Question 14 has a row in both tables, due before the cutover |
| S12 | Fixed. *Questions carried to the operator* lists the options of each of the five |
| S13 | Fixed. The rewrite of marshal 143.1 adds the product's command to the commands the seed probes on the path, so no conda package is needed |
| S14 | Fixed. *The order changes*: the registry arrives with the first pack |
| S15 | Fixed. The rows for SCRIBE-CAP-49 and SCRIBE-CAP-47 say who writes the name into the estate's list and which single page the check's message names |
| S16 | Fixed. Steward 181.2 is described from its own requirement lines, under the entries this touches |
| S17 | Fixed. Each change has a row with its reason: a pin and its places, the proof's tools, the 300 lines, the marks, `compatibility`. Scribe 52.1's `draft: true` is named |
| S18 | Fixed. A pack that is no draft names at least one pin in each record (`E02`, line 4), and a counter-metric counts pins taken out |
| S19 | Fixed. A retired mark is one the repository lists; the scaffold forms the name and the standard has no rule on it; the 300-line rule fails, with the exit of INV-7, and a draft is exempt |
| S20 | Fixed. Upstream sources and covered tools travel in the pack; a registry row may say that a pin is not held here; the digest is gone, and the Skills CLI's lock pins the bytes |
| S21 | Fixed. OKR-3 counts only reds after which a snapshot's text changed |
| S22 | Fixed. OKR-2 counts the held entries that are rewritten and built; the old measure is a counter-metric with the target 0 |
| S23 | Fixed. `E02`, line 8 sets the cap, and the counter-metric stands beside OKR-9 |
| S24 | Fixed. *Why now* and *Beside what already exists* carry T1's limits on what is known of the two tools |
| S25 | Fixed: "version-staleness check", as T1 has it |
| S26 | Fixed. `E05`, line 5 says that a hook cannot be served from the product's folder, and names the two ways T3 found |
| S27 | Fixed. `E06`, line 2 quotes the test and names its file |
| S28 | Fixed. *What is ruled and what is proposed* says how to tell; lines that follow AD-10 or a ruling name it |
| S29 | Fixed. Both are marked as the author's reading |
| S30 | Fixed: "six of the estate's ten held entries" |
| S31 | Fixed. The harness table's third level is "Measured"; "Proved" keeps one meaning |
| S32 | Fixed. Imre's journey pins the package that moves and removes the draft mark |
| S33 | Fixed. The two outside figures are cited from scribe's Dream, a tracked file; the third left with the digest |
| N1 | Fixed with S3 |
| N2 | Fixed. *What the pattern fixes* carries the three lines |
| N3 | Fixed. INV-8 says that it makes the Dream's paragraph exact |
| N4 | Fixed in *Assumptions* |
| N5 | Fixed. OKR-8 lists the seven |
| N6 | Fixed. Question 4's row speaks of a pending publisher |
| N7 | Fixed: "several tools", two of them named |
| N8 | Fixed. *Why now* mentions the one project that could not be opened; T1 holds its name |
| N9 | Fixed. A general reader can choose one row of a list (`E04`, line 6); T5 names the file that holds the plugin's commit |
| N10 | Fixed. The contract's table gives grading of recorded transcripts as AD-10's |
| N11 | Fixed. `E09`, line 1 gives the list file's form, and the row for scribe 52.3 says who writes it and how sections become groups |
| N12 | Answered in question 17's row: the message is the same whatever the number |
| N13 | Fixed. INV-3 says that grading needs no ask |

## The second check: version 1.1.0

A second fresh session read version 1.1.0 as committed at `bba2ab2e`, with the first review and the table above. It
was asked which answers do not hold and what the revision broke. Its findings follow as it wrote them, with the same
change of id prefixes: 12 answers that did not hold, 4 new blockers, 8 new should-fix and 10 notes. Every line number
is a line of version 1.1.0 at that commit. Version 1.2.0 answers them, and the table after the findings says how. No
third session has read version 1.2.0.

Aliases. `PRD` = the PRD. `T` = `_bmad-output/program-pyforge/tickets`. `SPINE` = scribe's architecture spine under
`T/initiative-pyforge-scribe/`. `CAPS` = `T/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md`.
`DCAPS` = the same file for doctor. `S50.1`, `S50.2`, `S181.2` = the story files. `DREAM` = `docs/dreams/pyforge-knowledge-packs.md`.
`T1` to `T4` = the research digests.

### Answers that do not hold

12 of 54. The other 42 are in place (S6 subject to blocker 4, S16 to note 1, S28 to should-fix 7).

- **B2** (minor). The answer says the Epic map names the three harnesses. It names none. `PRD:500`: "No harness has a
  live run on record in the estate". True if the answer drops "Epic map" or the line names them.
- **B4.** The answer says the section "names each capability with its requirement line". SCRIBE-CAP-46 and SCRIBE-CAP-48 (and
  SCRIBE-REQ-30, 32, 36) are nowhere in the PRD, though 50.1, 50.2, 52.2 and 52.3 cover them. `PRD:849-855`. See
  should-fix 1.
- **B5.** Two of 50.2's proofs have no home in the product's check. `PRD:877-878`. `S50.2:60`: "its `compatibility`
  field names Claude Code and the EGM plugin | the pack-standard test"; `S50.2:62`: "none names a harness as its only
  reader; `egm-knowledge` alone carries `compatibility` | the pack-standard test". E02 holds neither rule. True if the
  PRD says both stay an estate test.
- **B7.** `PRD:379-380`: "one harness documents card fields that run commands (T4)". `T4:38` lists `hooks` and `shell`
  as field names only; T4 nowhere says a card field runs a command. True if a source that says so is cited, or the claim
  is cut to the field names.
- **S7.** E08 still needs a later epic. `PRD:714`: "1 after the registry, a pack or the proof rows change". The proof
  row is defined by E10, line 6 (`PRD:767`). True if that clause moves to E10.
- **S18.** A pack that is no draft can still verify nothing. `PRD:656-657`: "A registry row may say that the repository
  does not hold a pin; the join then asks nothing of it." Mark every pin so and the check is green for ever. E02, line 4
  reads records only; the counter-metric (`PRD:211`) counts pins taken out of records only. True if at least one pin
  must be held, or marked pins are counted.
- **S20.** `PRD:964`: "A taken pack is pinned by the Skills CLI's lock." E13 also takes a pack brought "by a copy"
  (`PRD:816`) and the product keeps no digest (`PRD:826-827`). A copied pack is pinned by nothing. True if the claim is
  limited to the CLI route.
- **S23.** The target does not follow from the cap. `PRD:218` counts "pack names and descriptions" against "The cap of
  `E02`, line 8, times the number of packs". `PRD:590` caps the `description` only; a name may hold 64 (`T4:19`). True
  if the row counts descriptions, or the cap covers both.
- **S24.** `PRD:119`: "Two tools were found that fail a build when a skill's recorded version is behind, TanStack Intent
  and `skills-check`." `T1:102`: "skills-check: which exit code `check` itself returns for a stale skill was not
  confirmed." True if the claim carries that limit.
- **S26.** `PRD:665`: "a mirror repository or a local hook are the ways T3 found." `T3:114`: "A pre-commit hook needs a
  manifest at the repository root, a mirror, or a local hook." T3 found three. The mirror is a "second repository"
  (`T3:88`), which ruling 10 refuses for the product. True if all three are named and the refused ones marked.
- **N4.** INV-15 still gives AD-10 more than it says (`PRD:373-374`), and only "the last clause" is marked. See blocker 3.
- **N8** (minor). The answer says *Why now* "names the one project that could not be opened". `PRD:125-126` gives no
  name. True if it does, or the answer says "mentions".

### New blockers

1. **The card row is false about AD-10, drops a Dream outcome without saying so, and cites INV-17 for what INV-17
   allows.** `PRD:417`, column "AD-10, for the estate": "it says where each version is read". `SPINE:137` (Layout) says
   no such thing of the card; `SPINE:140` says it of the registry. The rule is the Dream's (`DREAM:154-155`: "A short
   card says when to open the pack, how its sources rank and where each version is read."), SCRIBE-CAP-46's
   (`CAPS:199`) and `S50.1:23`'s. The reason given, "A card that names one repository's files does not travel (INV-17)",
   meets `PRD:382`: "Prose may name any path." True if the rule is attributed to the Dream and SCRIBE-CAP-46, the departure is
   stated, and the reason stands on its own.
2. **Two more cells give AD-10 what it does not hold.** `PRD:425`: "its message names the estate's runbook"; `SPINE:142`
   (Check) says nothing of the message (that is SCRIBE-CAP-47, `CAPS:203`). `PRD:433`: "a task name"; `SPINE:150` lists
   a doctor source, four artifacts, two flags and the runbook's path, no task name. True if each cell names its source.
3. **False "(AD-10)" on the draft rule, added in 1.1.0.** `PRD:722`: "A draft shall have a row in the catalog and no
   page (AD-10)." `SPINE:147`: "the compile and the page generator skip it"; `CAPS:211`: "neither the compile nor the
   page generator reads it". INV-15 (`PRD:373-374`), "named as one in every output", carries the same tag. True if both
   are marked as the author's change, get a contract row, and SCRIBE-CAP-49's clause is listed as changing.
4. **`prove` cannot keep INV-10 as E10, line 3 describes it.** `PRD:347-350`: "A command shall write only what the
   repository's settings name", the proof adding "its scratch copies and its results file". `PRD:761-762` lets a session
   run with tools that cannot be limited ("Where it does not, the row shall say so"). Such a session can write anywhere,
   and can read the original repository's questions file by absolute path, which reopens S6. True if such a harness is
   refused or boxed from outside, or INV-10 and the meaning of its gain figure say otherwise.

### New should-fix

1. **The capability side of the first plan is incomplete** (`PRD:842-855`, `PRD:919`). SCRIBE-CAP-46 and SCRIBE-CAP-48 have no row.
   Their companions name what the PRD drops: `CAPS:199` "scribe's meta-test of the pack standard passes" (`PRD:861`);
   `CAPS:207` "`scripts/docs_knowledge_pages.py` writes" (`PRD:864`). Lines marked "Stay" have companion clauses the
   product breaks: SCRIBE-CAP-47 puts "the upstream sources of its tool" in the registry (`CAPS:203`), as does DOCTOR-CAP-116
   (`DCAPS:479`), against `PRD:421`; SCRIBE-CAP-49 refuses a name without `-knowledge` (`CAPS:211`), against `PRD:416`; SCRIBE-CAP-50
   gives a session read and search tools "and no other" (`CAPS:215`), against `PRD:432`. True if each clause that
   changes is listed.
2. **Moving `packages` into the pack gives an adopter a finding it cannot clear** (`PRD:421`). `PRD:741`: "A pack's
   `packages` that names a package no such source holds shall be a finding." A Kedro family pack taken by a team without
   `kedro-viz` fails on it; only a pin can be marked not held (`PRD:656`). True if a package can be marked too, or the
   rule spares taken packs.
3. **The new pack file has no owner.** `PRD:421`: "They are in the pack, in a file the spine names". E02 judges the card,
   snapshots, records, questions, marks and limits (`PRD:568-569`); E03 lays card, snapshot, questions, registry row and
   links (`PRD:600-601`). E09 and E11 read a file that nothing lays or judges. True if E03 lays it and E02 judges it.
4. **E02, line 9 is unqualified.** `PRD:592`: "For a draft, the standard shall list each part that is still missing, and
   shall exit 0." A draft with a `scripts/` folder (line 10), an invalid card (line 1) or an unreadable record (INV-7,
   "never exit 0 for something it could not read") then passes. True if exit 0 is for missing parts only.
5. **50.2 as written turns the gate red.** It is not held and writes no registry row. `PRD:873` gives it "the other four
   packs' rows", but `PRD:875-878` says "none needs a hold" and its content move does not change. 50.1's rewrite puts the
   product's check on the gate (`PRD:861`), and a record pin with no row is a finding (`PRD:655`). True if 50.2 is
   listed as changing for the rows and cannot build before that.
6. **The change list is incomplete.** `PRD:409-410`: "and six things besides". The rows hold more than six (description
   cap, draft string, card drops the version places, one pin per record, two rows of facts move to the pack, pin with no
   place, 300-line reading, no questions file in either copy, unlimited tools). INV-16's refusals and INV-14's fail on a
   closed gap have no row, while `PRD:980` defines the changes as the rows. True if the count goes and the rows are added.
7. **An author's reading reads as ruled.** `PRD:82`: "A sentence is ruled where it names a ruling". E02, line 6
   (`PRD:583-585`) names ruling 8 and states the reading that a lone short snapshot fails (`PRD:429`: "The 300 lines are
   read as"). Ruling 8 gives only the numbers. True if the line says *proposed*.
8. **INV-17 meets the estate's own card.** `PRD:381-382` binds "Every link and file reference that a reader must follow".
   `docs/reference/cfe-upstream-agent-card.md:15`: "Read `.agents/skills/conda-forge-expert/SKILL.md` before any conda
   work." That card becomes a pack's `SKILL.md` (`S50.2:23`). The check (`PRD:382-383`) tests links only, so it passes
   what the rule forbids. True if the rule says whether a path in code counts, and the check matches.

### Notes

1. `PRD:881-883` gives half of what 181.2's lane clause rests on. `S181.2:37` also names "the detectors workflow runs
   every repo-scope detector", the half that now carries the check.
2. `PRD:552` cites INV-10 for printing each path written; INV-10 says nothing of printing.
3. E09 lists "every direct dependency of its manifest"; no reader of E04, line 6 lists declared names. Not new in 1.1.0.
4. OKR-2's Epics (`PRD:173`) omit E01 and E04, which its Passable entries (50.1, 51.1, 143.1) need.
5. `PRD:82` counts all of "the pattern" as ruled; steward's entry puts its folder and package lines under "Agreed by the
   two sessions ... raised no objection" (`docs/dreams/pyforge-steward.md:13429`).
6. `PRD:418` "body unchanged" omits AD-10's "but for the lines that name a sibling snapshot's file" (`SPINE:137`).
7. `PRD:855` has the seed tell "an adopter the product's first command"; 143.1's rewrite (`PRD:870`) has no such step.
8. 54.2's row (`PRD:867`) does not say who now holds its "runbook says when a tool gets its own pack"; no E06 line does.
9. E03, line 2 forms `<tool>-knowledge` with no normalising; a capital, dot or underscore breaks the name rule (`T4:19`).
10. E12, line 1 (`PRD:804`) wants evidence in "a file of the product's folder"; a "Measured" row names proof rows, which
    live in the repository's file.

### Checked and found true

- Every double-quoted source string in the PRD and T5 matches its source, wraps aside. No altered quote.
- All 45 relative links and anchors resolve. Every `INV-n`, `OKR-n`, `E0n`/`E1n` reference exists.
- Every "Moves" agrees with the OKR tables and the matrix; every "Needs" agrees with the diagram's arrows.
- No capability id, prefix, epic ticket or Story is minted; no bare `FR-n`/`NFR-n`; no `pyforge-knowledge-packs:AD-n`.
- All ten held entries are in the table. Each OKR's "Passable" differs from "Today".
- T5: `pandas` 2.3.3, 3.0.6, 3.1.2 in 2, 5, 1 of 34 environments; 118, 118, 117 skill entries; four probed tools.
- The test's message ends as quoted. Snapshots run 798 to 1,614 lines and hold no relative link.

### Not read or not run

- No web fact behind T1 to T4; no `pixi`, `uv` or test command.
- Not opened: the pyforge-pipeline-workbench PRD, mason 53.1, scribe 53.x, the bug entries, the spike. Stories 51.x, 52.2, 54.x,
  55.1, 90.1 and 143.1 were read as `tickets.toml` entries (52.3 also by search).
- The working tree holds an uncommitted change to the review file (id prefixes and one sentence), written at 15:37 by
  someone else. The PRD is as committed.
- Departure: one inline Python heredoc printed lines of `.claude/settings.json`.

### What became of each finding of the second check

"PRD" is version 1.2.0.

| Finding | Answer |
|---|---|
| B2 | Fixed. *Epic map*, under "Least certain", names the three harnesses |
| B4, and should-fix 1 | Fixed. *What the first plan becomes* has a second table for SCRIBE-CAP-46 and SCRIBE-CAP-48 with their requirement lines, and each row that says "Stay" names the clauses of its companion that change |
| B5 | Fixed. The two clauses on `compatibility` stay a test of the estate's, and the bullet for scribe 50.2 says so. The contract's row for the card leaves the question of which packs carry the field to the repository |
| B7 | Fixed. INV-16 names the two fields and says that what they do was not read |
| S7 | Fixed. `E08` reds on the registry or a pack; the proof rows join the catalog and its `--check` in `E10` |
| S18 | Fixed. A pack that is no draft needs one pin that the repository holds (`E02`, line 4); the check lists every pin marked as not held (`E05`, line 1); the counter-metric counts them |
| S20 | Fixed. The risk row limits the claim to a pack that the Skills CLI brought |
| S23 | Fixed. The counter-metric counts descriptions only |
| S24 | Fixed. *Why now* gives Intent's exit code and says that the other tool's was not confirmed |
| S26 | Fixed. `E05`, line 5 names the three ways and says why two are not open |
| N4, and blocker 3 | Fixed. INV-15 and `E08`, line 3 follow AD-10: the check lists a draft and the page generator skips it |
| N8 | Fixed in the first table above: "mentions" |
| Blocker 1 | Fixed. The card still says where each version is read, as the Dream and SCRIBE-CAP-46 have it, and may do so by pointing at the registry. The cell names its source, and the reason no longer leans on INV-17 |
| Blocker 2 | Fixed. The middle column is "the first plan", and the two cells name the companion they come from |
| Blocker 4 | Fixed. The product starts no session whose tools it cannot limit (`E10`, line 3; INV-10); a person may run such a harness by hand, and the row says so. A read outside the scratch copy sets the question aside (`E10`, line 8) |
| Should-fix 2 | Fixed. A package that a pack names and the repository does not use is listed and is no finding (`E09`, line 2) |
| Should-fix 3 | Answered by leaving the choice to the spine: the PRD asks that these facts arrive with a taken pack and no longer names a file |
| Should-fix 4 | Fixed. A draft is exempt from three numbered rules and from no other (`E02`, line 9) |
| Should-fix 5 | Fixed. The bullet for scribe 50.2 names its registry rows, and the paragraph above it says that 50.2 cannot be built before its text changes |
| Should-fix 6 | Fixed. The count is gone, and the table gains rows for what a pack may hold and for a gap that has closed |
| Should-fix 7 | Fixed. `E02`, line 6 marks the reading as proposed, and *What is ruled and what is proposed* says that a ruling reaches only as far as its own words |
| Should-fix 8 | Fixed. INV-17 judges relative Markdown links and says that a path in prose or code is not judged |
| Note 1 | Fixed in the bullet for steward 181.2 |
| Note 2 | Fixed. The citation of INV-10 stands on the writes |
| Note 3 | Fixed. `E09`, line 4 adds readers of manifests |
| Note 4 | Fixed. OKR-2 names `E01` and `E04` |
| Note 5 | Fixed in *What is ruled and what is proposed* |
| Note 6 | Fixed in the row for snapshots |
| Note 7 | Fixed in the row for marshal 143.1 |
| Note 8 | Fixed. `E06`, line 5, and the row for scribe 54.2 |
| Note 9 | Fixed. `E03`, line 2 |
| Note 10 | Fixed. `E12`, line 1 |

## Version 1.3.0

Version 1.3.0 of the PRD adds the operator's five answers of 2026-12-25 (rulings 17 to 21 of the Dream) and changes
nothing that a finding above spoke of. No session has reviewed it.

## Version 1.3.1

Version 1.3.1 corrects three sentences that the review of the naming study and the press release found loose in the
PRD too: when an exact pin goes red, what PyPI needs of a publisher entry, and what TanStack Intent compares with.
The findings are B3, B4 and S14 of `review-naming-prfaq-2026-12-25.md`.
