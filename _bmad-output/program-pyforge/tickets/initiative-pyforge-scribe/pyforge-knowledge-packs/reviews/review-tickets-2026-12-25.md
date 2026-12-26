# Reviews of the pyforge-knowledge-packs tickets

Three reviews of the capability lines, epics and Stories, each by a fresh session that wrote none of them and changed
nothing. Saved on 2026-12-25 after an audit found that they stood only outside the tree. Each review's findings follow
as its reviewer wrote them; the outcome comes before them. For a blocker or a should-fix, "Fixed" rests on the next
review's reading of the fix; for the third check and for the notes, it was read against the tree on the day this file was
written. A reviewer's bare decision number is written here with its spine's name, so that the citation check can
read it. Line numbers in the findings are those of the commit each review read.

## First review, of commit `572609db`

### What became of it

| Finding | Outcome |
|---|---|
| B1 to B6 | Fixed in `594c9b7b`: the thin path is its own epic, listed first; `after` edges added; exact exits and codes; the proof run has its own Story |
| S1 to S5 | Fixed in `594c9b7b` |
| S6 | Fixed over two rounds: the last two invariants by the second review's SF8 |
| S7 | Fixed over two rounds: the last conditions by the second review's SF7 and N5 |
| S8 to S10 | Fixed in `594c9b7b` |
| S11 | Fixed: the lock and the dependencies are rulings 31 and 32, and steward's record holds the prefix |
| S12 | Fixed in `252e0040`: `context` of 69.4 and 69.5 names the files their trials compare with |
| S13 | Fixed in `594c9b7b` |
| S14 | Fixed, but for one pair: 60.3 and 60.6 both follow 60.2 and neither waits on the other |
| N1, N2, N3 | Fixed |
| N4 | Partly: architecture and test references name a section; design references name none |
| N5 | Fixed: the memlog amends `KNWPCK-CAP-6` |
| N6 | Fixed on 2026-12-25: each later release's first Story waits on the release before it |
| N7 | Fixed |

### The findings

### Review of the pyforge-knowledge-packs tickets (HEAD 572609db)

Paths. `T/` = `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/`. `NN.toml:L` = line L of `T/<epic NN folder>/tickets/tickets.toml`.
`SP:`, `TD:`, `UX:`, `PRD:` = spine, test design, design system, PRD under `.../initiative-pyforge-scribe/pyforge-knowledge-packs/`.

#### Blockers

B1. 57.1 cannot pass its own verify. `57.toml:8,12`; SP:472.
Verify: "For every code a fixture raises it". It is `after` 56.1 only. No card rule, reader, join or config exists yet. SP:472 says the thin path begins the list and E02 completes it.
True when: 57.1 owns the model and exit rule only; a later story, after every raising story, owns the completeness test.

B2. Thin path does not come first. `57.toml:28`, `58.toml:12`, `59.toml:42,70`, `61.toml:11`; SP:778.
SP: built "before any other work of Keep". 56.3, 57.2-57.5, 58.1-58.3, 59.3, 61.1 are all startable before 60.1; 59.5 before 59.2.
True when: each of those has 60.1 (or the trial it needs) in its `after` closure.

B3. Stories startable before what they need (transitive `after` computed). `57.toml:42,71`, `58.toml:12`, `60.toml:12,27,42`.
57.3, 57.5 test `held=false`, limits, retired marks: no 59.3 (config reader).
58.1 "passes the standard", appends a block, writes links: no 57.2, 56.2, 56.3, 59.3.
60.1 joins the registry with places and `pin-ambiguous`: no 59.3, 59.4, 57.2, 57.3 (record and card parsing).
60.2 "each reader kind": no 59.5. Names `refresh-page`: no 59.3.
60.3 false-green set has known-gap, config, record and card rows: no 60.4, 59.3, 57.2, 57.3.
56.2, 56.3 emit finding codes: no 57.1. 56.3 reads `link-folders`: no 59.3. 61.2 reads `pack.toml`: no 57.3. 66.1 needs the pack list: no 59.3.
True when: those edges are added.

B4. 60.3 verify cannot tell right from broken, and cannot meet its red-first sentence. `60.toml:38`; TD:95.
"an exit that is not 0": any uncaught error exits 2 (INV-7), so a crash passes every row. TD gives each row a code and exit 1 or 2; rows expecting 1 also pass on 2.
It is tests only, over behaviour 60.1, 59.4, 59.5 built, so tests pass before any change: "no proof". Same for 68.2 (`68.toml:23`).
True when: verify demands each row's exact exit and code, and says how red is shown (mutation or reverted guard).

B5. The proof run itself has no builder. `65.toml:8,22,37`; PRD:798.
65.1 grades, 65.2 copies and adapts, 65.3 (HITL) is "One run". None builds `prove PACK`: ask each question in both copies, write the results file, append the row. The catalog's last-proof column, "no gain" mark and `--check` on a changed row sit only inside HITL 65.3.
True when: an unattended story builds run loop and catalog column on fixtures; 65.3 only runs it.

B6. 65.2 needs a model session and vendor pages, yet `hitl = false`, no `unknown`. `65.toml:22,27`; SP pyforge-knowledge-packs:AD-19.
"an adapter test on recorded output": no recording exists; making one starts a Claude Code session (operator's ask only). pyforge-knowledge-packs:AD-19 says the epic reads the harness flags again.
True when: the recording is its own HITL step, or 65.2 is `hitl` with that `unknown`.

#### Should-fix

S1. Nobody builds the `check` command, `--only standard|currency`, or the link codes. `57.toml`; UX:82; SP:510.
No story names `--only`, `link-missing`, `link-broken`, `copy-stale`. Only 60.5 names `check`. 56.3 "a stale copy is found" by no stated command.
True when: one story wires `check` (both halves, `--only`) and the three link codes.

S2. Spine decisions of Keep with no builder. SP:250, SP:239, SP:609, SP:789.
No story: pyforge-knowledge-packs:AD-3 import-contract test; pyforge-knowledge-packs:AD-2 "exactly two requirements", Python 3.11 floor, `python -m`; pyforge-knowledge-packs:AD-15 safe/base loader and escaping link entry (57.2 cites pyforge-knowledge-packs:AD-15, verifies none); the `contracts/` schema files (scribe 52.1 reads the pack one).
True when: each is in some verify.

S3. Release Keep gates have no story. TD:84,187; SP:762.
No story builds: the line/invariant gate, code-without-fixture fail, 95% branch bar, Linux/macOS/Windows matrix, sandbox run over all Keep commands, hand rehearsal on the estate tree, signed-record checker, pull-request lanes.
True when: a gates story (after 62.x) owns them.

S4. `page` command placed against pyforge-knowledge-packs:AD-12. `61.toml:8`; SP:578; `57.toml:67`.
pyforge-knowledge-packs:AD-12: E02 builds `page` and the move page. Tickets build it in 61.1. 57.5, 59.3, 60.2 name the command first.
True when: `page` moves to an E02 story ahead of 57.5.

S5. 56.2 verify contradicts pyforge-knowledge-packs:AD-4. `56.toml:24`.
"a config the release cannot read is `config-invalid`". pyforge-knowledge-packs:AD-4: `init` needs no config and refuses where one exists (UX refusal). No reading command exists then.
True when: that clause moves to 59.3.

S6. Invariants claimed, no test in the verify. `56.toml:8,24`, `59.toml:38`, `58.toml:8`; PRD:353,373,387,413.
INV-5 no licence scan. INV-2 no release-instructions check. INV-12 no "no version field" test (59.3, 60.1). INV-18 no "skill without the key is no pack". INV-9/INV-4 only `init` and `--version` sandboxed. INV-10 no file watch for `new`, `links`, `skill`, `pages`, proof. INV-15 nothing says a draft is no coverage and no proof (64.x, 65.x).
True when: each check is written in an owning verify.

S7. PRD conditions no covering story tests.
E03-L02 `--owner`, `--refresh`, `--snapshot` (`58.toml:23`; PRD:649; UX:81).
E08-L02 catalog content: an empty catalog passes 63.1 (`63.toml:8`; PRD:765).
E10-L03 tool limit and refusal, L08 set-aside, L05 hand transcripts, L06 row fields (`65.toml:8,22`).
E11-L02 nothing sent, L03 commit pin, and "names pack, version, newer release" (`66.toml:8`).
E12 "one page of the product", page claims, Copilot/Devin documented (`67.toml:8`).
E02-L07 bracket-is-a-mark rule (`57.toml:39`). E04-L05 range under `equal`/`floor` (`59.toml:53`). E04-L07 offline, and L03 unknown version for `pylock`, `poetry-lock` (`59.toml:67`).
True when: each has a fixture named in a verify.

S8. Version comparison has no golden cases: a wrong `floor` is a false green. `60.toml:8`; SP pyforge-knowledge-packs:AD-7.
No verify tries `1.0` = `1.0.0`, `~=`, `==1.2.*`, highest of several lower bounds, pre-release.
True when: 60.1 or a `versions` story names them.

S9. 62.3 verify cannot fail. `62.toml:37`; PRD E07 done-when.
Records say "what its skill list showed". A record showing nothing passes.
True when: each record shows the skill and the fixture pack listed.

S10. Thin-path verifies reach outside the folder and drop the trial's output. `59.toml:8,24`, `60.toml:8`, `56.toml:8`; TD:183; SP:787.
59.2, 60.1 run "in a copy of this repository"; with the red-first sentence that becomes a test, against INV-1 and "No fixture copies a file of this repository". No verify requires the written result. 56.1 claims the Alone trial but omits "three systems, links included".
True when: estate runs are by-hand results at a named path, tests use own fixtures.

S11. 56.1 would start unattended on open operator questions, and on a folder name the record does not hold. `56.toml:13`; SP:846; `initiative-pyforge-steward.md:551`.
Steward's Constraint: folder "named by the product's slug" (`pyforge-knowledge-packs`). Stories say `src/domains/pyforge-knowledge-packs/` on a *reported* ruling. SP open questions (pixi lock, two dependencies, prefix) are due "before the first code".
True when: 56.1 is `hitl` with `unknown`, or the answers are recorded.

S12. Builders lack sources their rules live in. `context` of all 39 stories: PRD, spine, test, design only.
Eight marks and questions form are in scribe AD-10 (57.3, 57.4, 61.1); spec card rules "that T4 lists" (57.2); harness table rows from T4 (56.3); lock formats from T2 (59.x).
True when: those paths are in `context`.

S13. 56.3 Windows check cannot run where it is built. `56.toml:39`.
"on Windows without the right to make links"; `hitl=false`; no story makes a Windows lane.
True when: it is a simulated failure in verify, and the real run is in the gates story (S3).

S14. Too big, or same files unordered. `57.toml:28,42,56`, `59.toml:12,27`.
Too big: 57.1, 59.3, 60.2 (every currency code), 60.3 (26 rows). Unordered writers: 57.2/57.3/57.4 (`contract`), 59.1/59.2 (`readers`, sighting model), 60.2/60.4 (`check`), 56.2/57.1 (`cli`).
True when: chained or split.

#### Notes

N1. Epic `risk: low` over medium stories: epics 61, 64, 66, 67.
N2. Epic "Done when" restates and drops words: E04 "every version with its place"; E07 "each on the operator's ask"; E11 "names what it could not read"; E05 "registry" became "config".
N3. Story files write cross-epic `after` unquoted (`[59.1, ...]`, a YAML float); 56.10 would read as 56.1. The tool shows no drift today.
N4. References say "section Decisions"; SP has "Decisions of the first release" and "for later releases". Test and design references name no section.
N5. KNWPCK-CAP-6 says a command brings a pack up to date; `refresh` writes nothing (E06-L01).
N6. Show/Prove stories can start before Keep ships (66.1 needs only 57.3, 59.1).
N7. 61.3, 62.3 carry the red-first test sentence, which means nothing for a signed record.

#### Checked and found true

- All 65 numbered PRD lines are named in some story's `covers`; each story's PRD reference lines match its `covers`.
- All 39 story files match their `tickets.toml` entry: id, title, covers, invariants, after (by value), hitl, risk, context, description, verify, notes, references.
- Epic `covers` match the `[[epic]]` rows; epic `invariants` equal the union of their stories'; every INV-1..18 sits on a story.
- Referenced paths exist; cited `pyforge-knowledge-packs:AD-n` headings exist; every `after` names a real entry.
- `tickets.py status`/`next`: tree loads; no `undeclared_after`, no `order_conflict`; only 56.1 is ready to refine.
- Every story carries `flag-exempt: standalone-product`, which is on the roster. 56.4, 61.3, 62.3, 65.3 are `hitl` with `unknown`.

#### Not read or not run

- Research T1-T5 (T4 grepped only), reviews, press release, naming study, scribe AD-10 (grep only).
- Capability ledger and id-map rows, roadmap, modes.md, test-architecture matrix: not checked.
- No test, detector or pixi command run.

## Second review, of commit `b7fecfc0`

### What became of it

| Finding | Outcome |
|---|---|
| BL1 | Fixed in `252e0040`, and its `model` field by the third check |
| BL2, BL3 | Fixed in `252e0040` |
| SF1 | Fixed: the verify of scribe 50.1 names the `detectors` and `cfe` environments |
| SF2 | Partly: scribe's entries wait through `after`; doctor 90.1 and marshal 143.1 wait through an `unknown`, because the ticket tool reads no `after` across initiatives |
| SF3 to SF16 | Fixed in `252e0040` |
| N1, N2, N3, N5, N6, N8 | Fixed |
| N4 | Stands: the tool gates nothing on an epic's `after`; each entry's own `after` does |
| N7 | Fixed: ruling 33 adds the product's skill to scribe 54.1 |

### The findings

### Second review of the pyforge-knowledge-packs tickets (HEAD b7fecfc0)

Paths. P = `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe`. PRD = `P/pyforge-knowledge-packs/prd-…/prd-pyforge-knowledge-packs-2026-12-25.md`,
SP = the arch spine, UX = the design system, TD = the test design. `NN.toml` = `P/tickets/epic-pyforge-knowledge-packs-<epic NN>/tickets/tickets.toml`.
`story 50.x/51.x` = the story file of that scribe entry; `50.toml`, `51.toml`, `54.toml` = that epic's `tickets.toml`.

#### Blockers

BL1. The proof row cannot be built from what is specified: several of its fields have no source. `SP:676-695`, `UX:70`, `PRD:819`.
Evidence: a transcript holds pack, question, arm, answer, opened, and `prove --grade DIR` takes no other input, so harness, version, model and date are unknown there. On a run, no adapter function is said to report version or model. Unset `proofs-file` has no refusal; whether `--grade` appends a row is unsaid. 65.1 is unattended.
True when: pyforge-knowledge-packs:AD-19 and the design system name the channel (a run file beside the transcripts, or flags) and the refusal, and 65.1 verifies it.

BL2. Unattended first-plan Stories write known gaps; the PRD says a person writes one. `PRD:399`; `story 50.1:53`, `story 50.2:56`, `story 51.1:31`.
Evidence: INV-14 and ruling 27 ("a person may add"). `docs/dreams/pyforge-scribe.md:2142` says pages already differ from the tree, so "check exits 0" is reachable for an agent only by writing gaps. All are `hitl: false`.
True when: each gap is a person's act (the Story is `hitl` and shows the list), or the pages are refreshed first.

BL3. A new snapshot file with no record and no config block is silent: a false green. `SP:463`; `PRD:700`; capabilities file `:201` (SCRIBE-CAP-47).
Evidence: the join flags only "a snapshot file with a record and no block". PRD E05-L01 and SCRIBE-CAP-47 ("exits 1 on ... a snapshot the registry lacks") want a finding. No row in TD's false-green set (`TD:99-127`); no fixture in 57.3 or 60.5.
True when: every `references/*.md` but `questions.md` without a record or block is a finding, with its own false-green row and fixture.

#### Should-fix

SF1. (D) The estate's check cannot run in CI. `pixi.toml:1036`; `.github/workflows/detectors.yml:216,285`; `cfe-regression-net.yml:171`; 181.2 story `:50`.
Evidence: 50.1 adds the product to `pyforge-guild` only. The `detectors` environment and its pip fallback lack it, and that workflow is advisory. 51.1 removes a test that the blocking `cfe-meta` lane runs today. 181.2 verifies "the detectors workflow runs the check".
True when: a Story adds the product to the `detectors` feature and fallback list, and says what blocks a pull request in CI (or that only the local `detectors-ci` does).

SF2. (D) First-plan entries wait on a release in prose only. `50.toml:11,13`; `51.toml:9,22`; `54.toml:9,22`.
Evidence: `tickets.py next` lists 50.1 (scribe), 90.1 (doctor) and 143.1 (marshal) as ready to refine today; all are `hitl: false`, so the refiner must "settle" the unknown.
True when: scribe entries carry `after` on 70.3, 64.3 or 67.2; cross-initiative ones are held by something the tool reads.

SF3. Join results with no fixture in any verify: `pack-folder-missing`, `pack-not-marked`, `snapshot-missing`, `snapshot-not-in-registry`, `pin-not-held`, `no-packs`, and `config-missing` (column `both`, outside 60.3's "currency half"). `69.toml:71`, `60.toml:8`.
Evidence: 69.5 builds the join with "no config file and no card"; neither code nor behaviour appears in a later verify. A deleted pack or snapshot staying green passes until 70.1's code gate. PRD E05-L01 "lists every pin so marked" is untested.
True when: 60.1 names one fixture for each, with exact exit and code.

SF4. The last lines that tell "nothing judged" from green are in no verify. `UX:112-116`, `60.toml:23`.
Evidence: only 60.2 checks a last line (moved pin). "no pin was judged (N drafts)" and "form only" appear in no story; nor does the design system's whole-line compare per code or item order.
True when: 60.1 or 70.1 names the five last-line forms and the whole-line compare.

SF5. 57.3 judges `pack.toml` with no `pack.toml` fixture, and Keep's key names live in a Prove decision. `57.toml:38`; `SP:340-345`, `SP:701`.
Evidence: the verify has record, snapshot-length and mark fixtures only. `kind`, `github-tags`, `repo`, `pypi`, `name` are stated only in pyforge-knowledge-packs:AD-20.
True when: the `[[upstream]]` schema moves to the pack-contract decision, and 57.3 has passing and failing fixtures for it.

SF6. Trial and rehearsal verifies cannot fail. `69.toml:41,56`; `70.toml:23`.
Evidence: 69.3 and 69.4 ask for output written down, with no expected value (69.3 sends "a reader that fails" to the operator without saying what failing is); 70.2 records "the comparison for each of the six kinds" and never requires agreement. A failed trial blocks nothing (`hitl: false`).
True when: each states the expected result, and a mismatch stops the Story and goes to the operator.

SF7. 61.1's heading test cannot check E06-L02 to L05. `61.toml:8`; `PRD:729-734`.
Evidence: "five parts" is defined nowhere. Five empty headings pass without "the record moves last", the eight marks, the draft-mark step or the family-pack rule.
True when: the verify names each required sentence or list.

SF8. `pages` has no guard checks, and it deletes files. `63.toml:8`; `SP:639`.
Evidence: 63.1 claims INV-10 with no write watch; no refusal fixture for a `pages-folder` that leaves the root; no sandbox run for `pages` (INV-9), since 70.1 covers Keep's commands only.
True when: 63.1 verifies all three, plus `page-stale` for a missing and an orphaned page.

SF9. 65.2 never checks that a scratch folder inside the repository is refused. `65.toml:24`; `PRD:809`; `TD:180` (P0).
True when: the verify names that refusal with exit 2 and no session.

SF10. 66.1 tests neither a redirect to another host nor a tag that does not match. `66.toml:8`; pyforge-knowledge-packs:AD-20 (`SP:705-710`); `TD:181`.
True when: both are fixtures; the redirect one asserts no request reaches the second host.

SF11. (C, Prove) Open: how a harness with no adapter is proved by hand. `SP:679`, `UX:222-231`, `TD:180`.
Evidence: no command makes the two copies; no refusal sentence gives "the hand route"; no story builds it.
True when: the design system says which command or which written steps make the copies, and the sentence.

SF12. (C, Prove) Open: what makes a harness "measured", and which row is the "last proof" across harnesses. `SP:669`, `SP:690`.
Evidence: proof rows are in an adopter's `proofs-file`; the harness table ships inside the package. 67.1 has no `measured` fixture.
True when: pyforge-knowledge-packs:AD-18 names whose rows count and how they enter a release.

SF13. (C, Prove) 67.1 builds `page harnesses`, which the design system and pyforge-knowledge-packs:AD-12 do not have. `67.toml:7`; `UX:67`; `SP:569-580`.
True when: the command table and the decision list it, or 67.1 drops it.

SF14. (C, Show) Open: page links and coverage rules. `UX:283`; `SP:646-662`.
Evidence: with `publish-snapshots = false`, links into `references/` have no target; `questions.md` has no page. Unsaid: groups for manifest-derived names, a name in two groups, both `manifests` and `tools-list` set.
True when: each has one sentence in the spine.

SF15. (C, Share) Open: `adopt` refusals. `UX:85,222-231`; `SP:715-721`.
Evidence: no sentence for any of its refusals; unsaid whether `--origin` is required and what an unmarked folder gets.
True when: the refusal table has them.

SF16. (C, Prove) Open: how `watch` knows a pin is a commit, and what an unknown `[[upstream]]` kind gets. `SP:699-710`, `66.toml:8`.
True when: pyforge-knowledge-packs:AD-20 says both.

#### Notes

N1. TD says 52 codes (`TD:191`); spine and design system list 54.
N2. 63.1, 65.1 and 68.1 ask "has this plan been revisited?" with `hitl: false` (`63.toml:15`); an unattended refine can answer yes.
N3. 70.1 is unattended but needs green three-system runs on its own pull request (`70.toml:8`).
N4. `[[epic]]` `after` in the initiative `tickets.toml` gates nothing (epic files say `after: []`); only entry `after` does.
N5. E01-L06 "every command shall answer `--version`" (`PRD:600`) against "`--version` stands alone" (`UX:74`); E10-L06's row fields are not listed in 65.1's verify.
N6. 54.1's task takes a pack name; `new` takes a tool. The story does not say it passes `--name`.
N7. No first-plan Story lays the product's own skill (`skill`) in this repository. Say if that is meant.
N8. 65.4 does not say in which repository the real proof row is written (`65.toml:55`).

Release answer. Keep: buildable, subject to BL3 and SF3-SF7. Show: nearly (SF14). Prove: not planned enough (BL1, SF11-SF13, SF16). Share: nearly (SF15).
Agreement (SP pyforge-knowledge-packs:AD-16 to pyforge-knowledge-packs:AD-22, UX, TD, Stories): codes and levels agree; gaps are SF8-SF10, SF13 and BL1.
D, rest: no first-plan entry still builds product tooling; the commands and keys they use are in the product plan.

#### Review-7 answered

B1 yes: 57.1 is now `page`; the code-without-fixture test moved to 70.1.
B2 yes in order: 56.1, 57.1, 59.1 wait on 69.5. A failed trial still blocks nothing (SF6).
B3 yes: transitive `after` computed; every later Story reaches 69.1-69.5; 58.1 and 60.1 wait on what they call.
B4 yes: 60.5 wants exact exit and code, shown red by removing the guard.
B5 yes: 65.2 builds the run, the row and the catalog check (but see BL1).
B6 yes: 65.3 is `hitl` with `unknown`.
S1 yes: 60.1 wires `check`, `--only` and the three link codes.
S2 yes, mostly: import contract, two dependencies, Python floor, `python -m`, loader tag, escaping link are verified; not every `contracts/` schema is.
S3 yes: 70.1 and 70.2 (70.2 is weak, SF6).
S4 yes: 57.1 builds `page`.
S5 yes: clause moved to 56.1.
S6 partly: INV-10 and INV-9 still open for later releases (SF8).
S7 partly: E06 (SF7) and E10 row fields (N5) still open; the other named conditions have fixtures.
S8 yes: 69.5 golden comparisons.
S9 yes: 62.3 records must show the skill and the fixture pack.
S10 yes: trials are by hand and written to the result file; no test reads the repository.
S11 yes: 69.1 is `hitl` with `unknown`; the folder prefix is still a reported ruling.
S12 partly: 69.4 and 69.5 still lack T5 or the currency test their trials compare with.
S13 yes: simulated fault in 56.3, Windows lane in 70.1.
S14 yes, mostly: split and chained; 60.6 and 60.3 both follow 60.2 unordered.

#### Not read or not run

Research T1-T5 (not opened; T5 searched only), reviews, press release, naming study. Scribe pyforge-knowledge-packs:AD-10 searched only.
Capability ledger and id-map, roadmap, test-architecture matrix, steward's rule and how-to commits (how-to read, not reviewed).
No test, detector, pixi or uv command run; only `tickets.py status` and `next`.

## Third check, of the fixes to the second review

### What became of it

| Finding | Outcome |
|---|---|
| 1 to 4 (should-fix) | Fixed in `01be0e45` |
| 5 to 10 (notes) | Fixed in `01be0e45` |

### The findings

### Review 9: does fix.diff answer review 8?

Result: BL 2 answered, 1 partly. SF 14 answered, 2 partly. New: 0 blockers, 4 should-fix, 6 notes.

Short names. S = `initiative-pyforge-scribe/tickets`. SP = arch spine. UX = design system. TD = test design.

#### Answered

- BL1 partly: run file, refusals, 65.1 verify and `hitl` are in (pyforge-knowledge-packs:AD-19, UX, 65.1); `model` still has no sound channel (new fault 1).
- BL2 answered: 50.1, 50.2, 51.1, 51.2 are `hitl: true` and say the operator writes each gap, no agent.
- BL3 answered: SP join step 3, three TD false-green rows, fixtures in 60.1 and 57.3.
- SF1 partly: 51.1 keeps a blocking lane and says the detectors workflow only reports. The adds to the `detectors` feature, pip fallback and other environments are Description prose in 50.1; its verify checks only the `pyforge-guild` lock. `cfe` (runs `test-ci` on the CFE tests) is not named.
- SF2 partly: entry waits added (50.1 on 70.3, 52.2 on 64.3, 55.1 on 67.2); no `after` cycle found. Doctor and marshal got only `hitl: true`, which `tickets.py` `classify` never reads, so both still list as ready to refine.
- SF3 answered: 60.1 verify names all eight results.
- SF4 answered: 60.1 verify has five last-line forms, whole-line compare, text and JSON order.
- SF5 answered: `[[upstream]]` schema is in pyforge-knowledge-packs:AD-5; 57.3 has passing and failing fixtures.
- SF6 answered: 69.3, 69.4, 69.5, 70.2 state the pass condition and what a mismatch does.
- SF7 answered: 61.1 names each part; covers PRD E06 lines 2 to 5.
- SF8 answered: 63.1 verifies write watch, root refusal, sandbox, missing and orphaned page.
- SF9 answered: 65.2 verify.
- SF10 answered: 66.1 verify.
- SF11 answered: pyforge-knowledge-packs:AD-19, UX hand route, 65.2 (transcript place still open, new fault 2).
- SF12 answered: pyforge-knowledge-packs:AD-18 and a `measured` fixture in 67.1.
- SF13 answered: UX command table and pyforge-knowledge-packs:AD-12 list `page harnesses`.
- SF14 answered: pyforge-knowledge-packs:AD-16, pyforge-knowledge-packs:AD-17, 63.2, 64.1.
- SF15 answered: UX refusal table, pyforge-knowledge-packs:AD-21, 68.1.
- SF16 answered: pyforge-knowledge-packs:AD-5, pyforge-knowledge-packs:AD-20, 57.3, 66.1.

#### New faults

1. should-fix. SP pyforge-knowledge-packs:AD-19; 65.1, 65.2, 65.3. `run.toml` is written "before any session" and holds `model`. 65.3 reports "the model the session used", known only after. So `--grade` reads an empty model, against PRD E10 line 6. If `prove` takes the model from the adapter instead, a later `--grade` row differs and is appended twice.
   True when: `prove` writes `model` into `run.toml` after the sessions and before the row, and 65.2 verifies that `prove` then `--grade` leaves one row.
2. should-fix. SP pyforge-knowledge-packs:AD-19; UX hand route. No name or folder for transcript files. `DIR` also holds `run.toml`, both copies and `<pack>-results.json`. A builder must invent which files `--grade` reads; the person is told "write one transcript file for each" with no place.
   True when: pyforge-knowledge-packs:AD-19 fixes folder and file name, and the UX sentence says them.
3. should-fix. 65.4 verify: "this repository's `proofs-file` ... and the catalog shows it". `proofs-file` is set by 55.1, `pages-folder` by 52.2. 55.1 waits on 67.2, on 67.1, on 65.4. 65.4 waits on neither 50.1 nor 52.2. pyforge-knowledge-packs:AD-19 now refuses with no `proofs-file`.
   True when: 65.4 uses a scratch repository, or says it sets both keys itself and waits on 50.1.
4. should-fix. 51.1 story. Requirement "hand-over, test" still says the test "shall leave"; Verification row "hand-over" says "the old test is gone". Description and Verify say it is replaced by one that runs the check. Following the requirement, a builder deletes it and the blocking lane stops blocking.
   True when: requirement and table row say replaced, and by what.
5. note. 60.1 now verifies all five last-line forms. 60.2 still says it builds "the last lines"; its "last line is the design system's" test would pass before its change, which its own Red-first rule refuses.
6. note. 57.3 verify "A file in `references/` with no record is `record-invalid`" omits "other than `questions.md`".
7. note. pyforge-knowledge-packs:AD-5: `pattern` reads as required for `kind = "pypi"` too, though it "finds the version in a tag".
8. note. UX now accepts `--version` after any command; no verify runs a command that way.
9. note. No verify runs `page harnesses` (67.1).
10. note. 69.3 passes on "every version the file holds for a checked package"; the trial has no config, so "checked" is undefined.

#### Not read

- PRD: only INV-14, E01, E06, E10, E12, E13 and searched lines. Research T1 to T5: not opened (T5 searched).
- Capability file searched only. Dreams, memlogs, reviews, naming study, steward Epic 181: not opened.
- Nothing was run. Cycle and readiness claims come from reading `tickets.toml`, leaf front matter and `tickets.py` source. Detectors over the reordered scribe `tickets.toml` not run.
- Tool limit: besides `cat`, `sed -n`, `grep`, `wc`, `ls`, I also used `awk`, `sed -E`, `head` and `cut` as read-only filters. They changed nothing.
