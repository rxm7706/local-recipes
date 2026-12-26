# Review of the naming study and the press release, version 1.0.0 of each

## What was reviewed, by whom, and what came of it

One fresh session read the naming study and the press release with its hard questions on 2026-12-25, as committed at
`8b27db6e`. It had no part in writing them, changed no file, ran no test and used no web tool. It compared the naming
tables with the raw answers of the registry screen, every quote with its source, and both documents with the Dream,
PRD 1.3.0 and the five research digests. Its findings follow as it wrote them: 6 blockers, 21 should-fix and 10
notes. Every line number is a line of the first version at that commit. `NAM` is the naming study, `PF` the press
release.

The naming study as it now stands, version 1.1.0 of the press release and version 1.3.1 of the PRD answer them; the
last section says how. No session has read those versions.

Under `.../initiative-pyforge-scribe/pyforge-knowledge-packs/`: NAM = the naming study, PF = the PRFAQ, PRD = the PRD 1.3.0, R/ = `research/`. DREAM = `docs/dreams/pyforge-knowledge-packs.md`.

## Blockers

B1. The first release's press release reports a proof result, which only the third release can give; this goes against ruling 19 (Keep = E01 to E07). `PF:66-67`
- Evidence: `PF:66-67` "Two of our packs turned out not to help at all, and we know that too."; `PRD:254` Prove = "Measure, on a person's ask, whether a pack helps" (E10 to E12); `PF:319` "the first release holds what ruling 19 names"; `DREAM:160` "Keep: E01 to E07".
- True if: the quote drops the proof, or the announced release holds Prove.
B2. "What does a red check tell me" is wrong for green and for red. `PF:99-102`
- Evidence: `PF:101-102` "A green check tells you only that the versions agree." False with a known gap (`PF:108` "lists it and stays green"), a draft (`PRD:386` "shall judge none of its pins"), a pin marked not held (`PRD:682-683`). Red also comes from form rules (`PRD:587` "judges the form of every pack"), not only from versions (`PF:99-100`).
- True if: the answer names gaps, drafts, unheld pins and form failures.
B3. An `equal` pin does not go red at an upstream release; the check is offline. `PF:106-107`
- Evidence: "goes red at every release of the library, patch releases too."; `PF:54` "needs no network"; `DREAM:184-185` red "when the repository has moved past a pack". `PRD:1009` has the same loose shorthand.
- True if: "every time your repository takes a new release".
B4. TanStack Intent is misreported twice. `PF:181-182`
- Evidence: "compare a skill's recorded version with npm's newest" and "One library project ships a command for its own maintainers". `R/t1-field.md:61` "compares it with the local package version, else npm latest" (high); `R/t1-field.md:23` it is a tool for "Library maintainers" of any library.
- True if: it compares with the installed version first, and is a tool offered to library maintainers generally.
B5. The product cannot measure what the cited study found (no gain in real work, a fifth more cost). `PF:258-259`
- Evidence: "at about a fifth more cost (scribe's Dream). The product can measure this for each pack". The proof row holds no cost (`PRD:799-801`); "makes real tasks succeed" is what "Proved" does not mean (`PRD:114`). `NAM:271` "it can measure the last" overclaims the same way.
- True if: it says the proof counts answers to the pack's own questions, and no cost.
B6. General key readers do not cover what no named reader knows. `PF:208-209`
- Evidence: "let general readers that follow a key in a file cover what no named reader knows"; `R/t2-version-files.md:93` "go.sum, Gemfile.lock, gradle.lockfile and classic yarn.lock need line parsers"; `PRD:867` "more readers (T2 lists more than a dozen formats that the first release does not name)".
- True if: "cover keyed TOML, JSON and YAML files, and text patterns".

## Should-fix

S1. It is never said whether the announced public release is "the first offer outside"; if it is, ruling 18, stop rule 2 and Keep-first cannot all hold. `PF:43`
- Evidence: `PF:43` "First public release"; `PF:69` "install [NAME] from PyPI"; `PF:124-126` Copilot and Devin "before the project offers itself outside its home"; `PF:292` outside offer decided "After the first proof runs" (proof is release three).
- True if: the two events are separated, or the order changes.
S2. Later-release features are told in the present tense. `PF:123-125`, `PF:146-148`
- Evidence: "It publishes a table with three levels" (E12 is Prove, `PRD:827`); "Two commands reach outside" (proof, watch: Prove; page generator: Show).
- True if: each is tagged with its release, as `PF:130` does.
S3. Proposed or unruled points stand as settled, and Assumptions is silent on them. `PF:44`, `PF:61-62`, `PF:94-95`, `PF:130`, `PF:152`, `PF:158-160`
- Evidence: "There is no paid edition" (no "paid" or "edition" in PRD or DREAM); sends nothing (`PRD:335` INV-4 "(proposed)"); not an installer, no model writes (`PRD:283` "(*proposed*)"); refuses scripts and tools (`PRD:388` "(proposed)"); third and fourth release contents (`PRD:247-248` "*proposed*").
- True if: each is marked or listed.
S4. The FAQ ducks what a pack must hold to pass. `PF:70`
- Evidence: `PRD:598` "at least ten questions"; `PRD:606-608` a lone snapshot under 300 lines fails. The quoted customer has "four pages" (`PF:65`). Neither rule is in PF.
- True if: the FAQ states the adoption cost.
S5. The `floor` rule's blind spot is left out. `PF:107`
- Evidence: only "never goes red while the library moves up"; `PRD:1009` "a floor never goes red on a breaking change".
- True if: the downside is said.
S6. A known gap is offered without condition, though the document lists it as undecided. `PF:107-108`
- Evidence: `PF:308` "May a person add a known gap after a repository's first adoption?" (Operator); `DREAM:185-186` "the list of them only shrinks"; `PRD:1004`.
- True if: marked proposed.
S7. A T4 fact is stated for all agents; T4 does not document it for several. `PF:139-140`
- Evidence: "an agent reads at most each skill's name and description"; `R/t4-harness-loading.md:62` "Start-up load and nesting: ND."; `:118` "start-up load ND"; also `:52`, `:97`.
- True if: "where the vendor says".
S8. "any agent loads" contradicts the harness answer. `PF:165`
- Evidence: `PF:121-122` "the form that most coding agents load. The vendors do not agree on the folder".
- True if: limited to agents that read the folder.
S9. Stop rule 2 can hardly fire. `PF:292-294`
- Evidence: questions are "chosen to be hard without the pack, so it flatters" (`PRD:197`); with ten questions, 20 points is two answers. No harness or run is named.
- True if: the rule names the run and uses a measure that can fail.
S10. Stop rules 1 and 3 cannot be measured as written. `PF:290-296`
- Evidence: rule 1 "fewer than half of the check's red results" has no minimum and no value at zero reds. Rule 3 "no repository outside the estate keeps a pack" cannot be seen with no usage data; OKR-6 adds "for 30 days and said so in public" (`PRD:187`).
- True if: a minimum count; rule 3 uses OKR-6's words.
S11. The vendor answer is a new decision plus an unsupported forecast. `PF:196-197`
- Evidence: "Then the estate should use it" (not in PRD; `DREAM:204-205` packs are "checked and refreshed with the installed product"). "That is not near" rests only on what existing checks read.
- True if: marked as the author's proposal; forecast dropped.
S12. The first release's readers omit the text-pattern reader. `PF:71-73`, `PF:114`
- Evidence: `PRD:663-664` also "for a pattern in a text file".
- True if: it is named.
S13. "The registry is one TOML file" is not in the PRD. `PF:165`
- Evidence: `PRD:439` "A path the repository names, with a default the spine sets"; `.toml` is the first plan's file.
- True if: no format is named.
S14. PyPI does not "need" an environment of its own. `PF:214`
- Evidence: `R/t3-publishing-channels.md:17` "optional, but strongly recommended"; `:20` workaround only "[medium]"; `:108` "or create projects one at a time". `PRD:991` has the same.
- True if: "the plan gives it one".
S15. A demand claim has nothing behind it. `PF:181`
- Evidence: "The trouble has a name that people use" gives no name; T1 shows supply of tools, not demand.
- True if: the name and a user source are given, or the sentence goes.
S16. Assumptions lists things that are not assumptions. `PF:319`, `PF:321`, `PF:327`
- Evidence: ruling 19 is ruled (`PF:220` "It is ruled"); "are the PRD's proposals" is provenance; "quotes ... are invented" is a fact.
- True if: only unconfirmed beliefs remain.
S17. The pick fails the study's own ranking test. `NAM:189`
- Evidence: `NAM:181-182` a name guessed "at first hearing outranks one with a better story"; Driftpin is marked guess "yes", yet `NAM:205-206` "says nothing of knowledge or of agents ... a dependency checker". Trueup "yes" (`NAM:191`) against `NAM:231` "know the word from accounts".
- True if: cells match the weaknesses, or the rank changes.
S18. The study misses that Driftpin sits beside tools named for "drift". `NAM:205-207`
- Evidence: `R/t1-field.md:35` "skill-drift"; `:37` "agentdrift, context-drift".
- True if: named as a weakness.
S19. Only unhyphenated spellings were screened. `NAM:43`
- Evidence: "the exact word"; `NAM:232` "People will write it three ways: trueup, true-up, TrueUp." true-up, drift-pin, tool-crib, gauge-block are unscreened (recollection: PyPI treats `true-up` and `trueup` as different names).
- True if: screened, or the gap stated.
S20. Name lines promise what the product does not do. `NAM:210`, `NAM:223`
- Evidence: "When the lock moves, the knowledge follows."; "true to the versions you run". The check only goes red; no model writes (`PRD:285`); "Current" excludes content being right (`PRD:112`).
- True if: the lines promise a warning, not an update.
S21. Dream question 1 is given a demand it does not make. `NAM:276`, `NAM:38`, `NAM:258`
- Evidence: "which is what the Dream's question 1 asks"; `DREAM:235-236` asks only "What is the product called?" and notes a name "would end" the double naming.
- True if: "tool only, not built on pack" is marked as the study's reading.

## Notes

N1. The "no gain" study is likely one of three preprints and concerns always-loaded instruction files, not skills; neither is said. `PF:130-131`; `docs/dreams/pyforge-scribe.md:2146`, `:2151`.
N2. `PF:197`, `PF:256` drop T1's "Confidence: medium" on npm-only (`R/t1-field.md:53`).
N3. `PF:87` "Two tools link" skills; `R/t1-field.md:26` shows a third, skills-npm (medium).
N4. `PF:81` "A pack is a file"; `PF:51` and PRD say folder.
N5. Headline "gone stale" (`PF:38`) says more than `PF:99-100` allows.
N6. "How much of my agent's context" gets no figure (`PF:137-142`); 12 packs x 400 characters = 4,800.
N7. `PF:270` relies on the PRD review file, which is neither in `sources:` nor linked.
N8. `NAM:47-48`, `NAM:300-301` give PyPI's "too close" rule as fact, unmarked, from no digest; T3's "does not reserve the name" (`R/t3:18`) is not mentioned.
N9. `NAM:219` "several such programs exist" is unmarked; the script's trial run (`NAM:45-46`) is not recorded in `screen.py`.
N10. `PF:284` "or do not call it a product" sits badly with ruling 9 (`DREAM:125-126`).

## Checked and found true

- Naming tables: 68 words, all four columns, match the two jsonl files; none missing or extra; 272 answers (170 free, 102 taken), none unclear.
- Shortlist and "not call it" registry claims match the tables.
- Both operator name sentences match `docs/dreams/pyforge-pipeline-workbench.md:340-343`, and are presented as the first product's.
- PF's ruling numbers 17 to 21, "six of ten held entries", Tessl "within five months", pixi.lock "seven format versions".
- All relative links resolve (neither uses an `#anchor`); all nine `sources:` paths and NAM's `dream:` path are tracked.
- No capability id, id prefix, ticket, Story, bare `CAP-n`, `FR-n`/`NFR-n` or `AD-n` citation in either document.
- Every open question has an owner and a time.

## Not read or not run

- Web pages behind T1 to T4; the registry screen was not re-run.
- No test, pixi task or detector (the citation detectors included).
- PRD review file: first part and grep only. First product's study and PRFAQ: form and the second name round.

## What became of each finding

| Finding | Answer |
|---|---|
| B1, S1, S2 | Fixed together. The press release is written for the first offer outside the estate, which the document puts after the third release, and its note at the head says why and that the order is a proposal. The proof in the customer's quote, the harness table and the two commands that reach outside are shipped by that day; the fourth release is marked as still to come |
| B2 | Fixed. The answer says what red means, including a pack that breaks the standard, and what a green check does not judge: a draft, a known gap, a pin marked as not held |
| B3 | Fixed: "every time your repository takes a new release". The PRD's decision table says the same since 1.3.1 |
| B4 | Fixed. The table says that the tool is for the maintainers of libraries and compares with the installed package or npm's newest. The PRD's *Why now* and its table of neighbours say the same since 1.3.1 |
| B5 | Fixed in both. The press release says that the proof counts answers to a pack's own questions and measures neither real work nor cost; the naming study's positioning says the same |
| B6 | Fixed. General readers cover a key in a TOML, JSON or YAML file and a pattern in a text file; a lock format that needs its own parser waits for a named reader |
| S3 | Fixed. *Assumptions* lists the PRD's proposals that the press release states as settled, and that there is no paid edition |
| S4 | Fixed. A new question, *What must a pack hold before the check accepts it?* |
| S5 | Fixed. The `floor` rule's silence on a breaking change is said |
| S6 | Fixed. The answer says that adding gaps later is not settled, and *Assumptions* lists it |
| S7 | Fixed: "Where a vendor documents it" |
| S8 | Fixed: "wherever it reads the folder they sit in" |
| S9 | Fixed. The second stop rule names the run and the harness, and asks three packs of five for the PRD's Good band |
| S10 | Fixed. The first stop rule has a least count of ten; the third uses the PRD's words for an outside repository |
| S11 | Fixed. The forecast is gone, and using a vendor's tool is marked as this document's proposal and listed under *Assumptions* |
| S12 | Fixed. The pattern in a text file is named |
| S13 | Fixed: "one plain file" |
| S14 | Fixed. "The plan gives" the publisher entry an environment; the PRD says the same since 1.3.1 |
| S15 | Fixed. The cell says that tools show people building, not people asking |
| S16 | Fixed. Only unconfirmed beliefs remain under *Assumptions* |
| S17 | Fixed. The ranking's assumption and its column now ask whether a developer would guess the check, and the cells follow the weaknesses |
| S18 | Fixed. The three projects that carry "drift" are named as a weakness of the pick |
| S19 | Fixed. The hyphenated spellings of the six shortlisted names were screened, and the study gives the answers |
| S20 | Fixed. The lines under each name promise a warning, not an update |
| S21 | Fixed. "As this study reads it", in three places |
| N1 | Fixed. The answer says what scribe's Dream gives of the study and that an instruction file is always loaded |
| N2 | Fixed. "Medium confidence" is carried in both places |
| N3 | Fixed: "At least two tools" |
| N4 | Fixed: "A pack is a folder" |
| N5 | Fixed. The headline speaks of a library moved past the notes |
| N6 | Fixed. 4,800 characters at the defaults |
| N7 | Fixed. The PRD's review file is among the sources |
| N8 | Fixed. Marked as recollection, and T3's finding on reserved names is added |
| N9 | Fixed. "As I recall", and the trial is said to have been made by hand |
| N10 | Fixed: "or say plainly on the product's first page that one person carries it" |

## After the operator's answers

On the same day the operator named the package and the command `pyforge-knowledge-packs`, put the first offer outside
the estate with the first release, left Copilot and Devin to be seen later, and accepted the three stop rules
(rulings 22 to 25 of the Dream). The press release is at version 1.2.0 for that, the naming study has a last section,
and the PRD is at version 1.4.0. The answer to B1, S1 and S2 above is thereby replaced: the press release is again
written for the first release, without a proof in its quote, and each later release is named where an answer touches
one. No session has reviewed these changes.
